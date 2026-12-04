"""Search chunks, turn ranked chunks into context pieces, and score the runs.

Retrievers:

  bm25    keyword search
  dense   cosine similarity of embeddings from a local model (see embed.py).
          The embedding server must be running.
  hybrid  dense, merged with bm25 by reciprocal rank fusion (see rrf) when
          the question names a legal identifier, such as "Article 21" or
          "Annex III". Without one, dense alone. BM25 helps only on exact
          identifiers; on plain-language questions it buries good dense
          results (see eval/experiments.md).

BM25 comes from the bm25s library, with Lucene's formula and defaults
(k1 = 1.2, b = 0.75). Text is lowercased and split into words and numbers.
No stopwords are removed and no stemming is done: those are experiments to
judge on the eval set.

Expansion levels:

  chunk       each chunk as it is: one block with its header and lead-in
  point       the chunk's point, or its paragraph if it is not in a point
  paragraph   the chunk's paragraph, or its article if it has no number
  article     the whole article, recital or annex

A piece holds the header of its unit, then the text of its blocks. A point
also gets the lead-in it completes. Blocks already in an earlier piece are
left out, and a piece with no new blocks is skipped. So two chunks from the
same paragraph become one piece, and the word budget is not spent twice.

Reranking (--rerank N) reorders the top N chunks with a cross-encoder (see
rerank.py). The reranker server must be running.

Query rewriting (--rewrite, with --rerank) asks the local LLM for up to 3
search queries in legal terms (see rewrite.py). Each query adds its top
REWRITE_DEPTH chunks to the candidates, and the reranker orders them all
against the original question. The LLM server must be running.

Reference links (--links N, with --rerank) follow the cross-references of
the top N reranked chunks, in both directions: the provisions they cite and
the provisions that cite them (see refs.py). The linked chunks are scored by
the reranker and merged in by score. A question about "the rules for
high-risk systems" retrieves Article 6(2), which cites Annex III, where the
answer is.

Parent reranking (--parent, with --rerank) gives the reranker each chunk's
paragraph instead of the chunk, if the paragraph has at most PARENT_WORDS
words. Longer paragraphs, such as the definitions articles, would dilute
the chunk's match, so those chunks are reranked as they are.

Groups (--groups, with --rerank) rerank each chunk together with the
provisions it cites, up to CITED_WORDS words of cited text (see
cited_pieces). Many provisions mean little alone: DORA Article 1(2) says
DORA is a sector-specific act "for the purposes of Article 4 of Directive
(EU) 2022/2555". Scored with NIS2 Article 4 appended, it matches a question
about which act a bank reports under. The cited chunks follow their chunk
in the ranking, so the context keeps the group together.

Routing (--route, with --rerank and --rewrite) first asks the local LLM
which topics the question asks about and which acts may cover each (see
route.py). Each topic with an act gets its own ranking: the top
TOPIC_DEPTH chunks of its query from its acts, plus the paragraphs of its
top NOTE_HITS catalog notes, reranked against the topic's query. The top
TOPIC_TOP chunks of each topic go right after the question's top chunk,
then the question's ranking follows. "I work in AI consulting. What about
cold emails?" routes to the GDPR's direct marketing rules, which the
question's own ranking puts 42nd behind AI Act provisions. Scores from
different queries are never compared, only ranks. Routing adds chunks near
the top, so it needs a larger word budget (see eval/experiments.md).

Named lookup (--lookup) puts the chunks of any article, annex or recital
the question names first, in document order. It works only when the
question names exactly one act, such as "Article 21 of NIS2" or "GDPR
Article 22". Retrieved chunks follow.

Run: uv run python -m regready.retrieve bm25
     uv run python -m regready.retrieve dense
     uv run python -m regready.retrieve hybrid
     uv run python -m regready.retrieve hybrid --rerank 50
     uv run python -m regready.retrieve hybrid --rerank 20 --rewrite --lookup --links 5 --parent --groups --route
Each run scores every expansion level and writes one run record per level
to eval/runs/ (see score.py).
"""

import argparse
import json
import re
import time
from collections import defaultdict
from collections.abc import Callable, Iterator
from typing import Protocol, cast
from pathlib import Path

import bm25s

from regready.chunk import label, lead_ins, parents
from regready.corpus import ACTS, KEY_BY_NUMBER, NAME_BY_KEY
from regready.embed import VECTORS_DIR, DenseIndex, server_model
from regready.parse import LOCATION, make_cite
from regready.refs import ACT_MENTION, OUT_DIR as REFS_DIR, REFERENCE, read_chain, split_ident
from regready.rerank import Reranker, by_score
from regready.rewrite import MAX_QUERIES, PROMPT, Rewriter
from regready.route import MAX_TOPICS, NotesIndex, Router
from regready import trace as tr
from regready.score import gold_blocks, load_questions, load_units, report, score, write_run

CHUNKS = Path("data/chunks/blocks.jsonl")
LEVELS = ("chunk", "point", "paragraph", "article")
DEPTH = 100  # chunks retrieved per question
RRF_K = 60  # Cormack, Clarke and Buettcher, SIGIR 2009
REWRITE_DEPTH = 10  # candidates each rewritten query adds
TOPIC_DEPTH = 10  # candidates each routed topic's query adds
NOTE_HITS = 3  # catalog notes each routed topic adds
TOPIC_TOP = 3  # best chunks of each routed topic placed after the top chunk
PARENT_WORDS = 400  # longest paragraph reranked in place of its chunk
CITED_WORDS = 400  # most cited text reranked together with a chunk
ACT_NAME = re.compile(r"\b(" + "|".join(re.escape(name) for name in NAME_BY_KEY.values()) + r")\b")
KEY_BY_NAME = {name: key for key, name in NAME_BY_KEY.items()}
K1, B = 1.2, 0.75
# bm25s's default pattern drops one-character tokens, such as the "1" in
# "Article 6(1)" or the "a" in "point (a)".
TOKEN_PATTERN = r"(?u)\b\w+\b"


def tokenize(texts: list[str]) -> list[list[str]]:
    # stopwords=[] keeps every word. With return_ids=False, bm25s returns
    # lists of tokens, though its annotation also allows Tokenized.
    tokens = bm25s.tokenize(texts, token_pattern=TOKEN_PATTERN, stopwords=[],
                            return_ids=False, show_progress=False)
    return cast(list[list[str]], tokens)


def bm25_index(texts: list[str]) -> bm25s.BM25:
    index = bm25s.BM25(k1=K1, b=B, method="lucene")
    index.index(tokenize(texts), show_progress=False)
    return index


def search(index: bm25s.BM25, query: str, depth: int) -> list[int]:
    """Indexes of the top documents, best first. Documents that match no
    query term are left out.

    Each query word counts once. bm25s counts repeats, which doubles the
    weight of words like "that" in "a tool that reads ... Is that allowed?"
    and scored worse on the eval set (MRR 0.21 against 0.25).
    """
    terms = list(dict.fromkeys(tokenize([query])[0]))
    ids, scores = index.retrieve([terms], k=min(depth, cast(int, index.scores["num_docs"])), show_progress=False)
    return [int(i) for i, score in zip(ids[0], scores[0]) if score > 0]


def rrf(rankings: list[list[int]], depth: int, k: int = RRF_K) -> list[int]:
    """Merge rankings with reciprocal rank fusion.

    Each document scores 1 / (k + rank) in every ranking it appears in,
    summed. Only ranks count, so BM25 scores and cosine similarities, which
    are on different scales, never need to be compared. A larger k flattens
    the difference between top and lower ranks.
    """
    scores: defaultdict[int, float] = defaultdict(float)
    for ranking in rankings:
        for rank, doc in enumerate(ranking, start=1):
            scores[doc] += 1 / (k + rank)
    return sorted(scores, key=scores.__getitem__, reverse=True)[:depth]


def marked(blocks: list[dict], location: dict) -> list[str]:
    """Block texts, with the paragraph and point markers below the piece's
    own level put back, such as "2." or "(f)". Parsing removes markers from
    the text, and without them a model must count list items to name a
    point."""
    lines, seen = [], set()
    for b in blocks:
        marks = []
        if b["paragraph"] and not location["paragraph"] and b["paragraph"] not in seen:
            marks.append(f"{b['paragraph']}.")
            seen.add(b["paragraph"])
        if b["point"] and not location["point"] and (b["paragraph"], b["point"]) not in seen:
            marks.append(f"({b['point']})")
            seen.add((b["paragraph"], b["point"]))
        lines.append(" ".join([*marks, b["text"]]))
    return lines


class Units:
    """Blocks of every unit at every level, and the lead-in of each point."""

    def __init__(self, blocks: list[dict]):
        self.blocks: dict[str, list[dict]] = defaultdict(list)  # cite -> blocks in order
        self.leads: dict[tuple[str, int], list[str]] = {}
        for act in ACTS:
            act_blocks = [b for b in blocks if b["act"] == act.key]
            for seq, texts in lead_ins(act_blocks).items():
                self.leads[act.key, seq] = texts
            for b in act_blocks:
                if b["kind"] != "title":
                    for cite in set(parents(b).values()):
                        self.blocks[cite].append(b)

    def piece(self, cite: str, level: str, skip: set[tuple[str, int]]) -> dict | None:
        """The unit named by cite as a context piece, without the blocks in
        skip. None if no block is left."""
        blocks = [b for b in self.blocks[cite] if (b["act"], b["seq"]) not in skip]
        if not blocks:
            return None
        first = blocks[0]
        location = dict(zip(LOCATION, (value or None for value in cite.split(":"))))
        header = ", ".join(p for p in (NAME_BY_KEY[first["act"]], label(location), first["title"]) if p)
        lead = self.leads.get((first["act"], first["seq"]), [])[:1] if level == "point" and location["point"] else []
        text = "\n".join([header, *lead, *marked(blocks, location)])
        return {"act": first["act"], "cite": cite, "blocks": [b["seq"] for b in blocks],
                "text": text, "words": len(text.split())}


def expand(chunks: list[dict], level: str, units: Units) -> list[dict]:
    """Ranked chunks as ranked context pieces at the given level."""
    if level == "chunk":
        return chunks
    pieces, seen = [], set()
    for chunk in chunks:
        piece = units.piece(chunk["parents"][level], level, seen)
        if piece:
            pieces.append(piece)
            seen |= {(piece["act"], seq) for seq in piece["blocks"]}
    return pieces


def chunk_index(chunks: list[dict]) -> dict[tuple[str, int], int]:
    """The chunk that holds each block, by (act, seq)."""
    return {(c["act"], seq): i for i, c in enumerate(chunks) for seq in c["blocks"]}


def unit_targets(refs: list[dict], chunk_of: dict[tuple[str, int], int]) -> Iterator[tuple[int, dict]]:
    """(source chunk, target) for each resolved reference to an article,
    annex or recital. References to chapters are left out."""
    for ref in refs:
        source = chunk_of.get((ref["source"].split(":")[0], ref["seq"]))
        if ref["status"] == "resolved" and source is not None:
            yield from ((source, target) for target in ref["targets"] if "unit" in target)


def cited_pieces(chunks: list[dict], units: Units, refs: list[dict]) -> dict[int, list[dict]]:
    """The provisions each chunk cites, as pieces, in order of reference.

    A piece is the cited point, paragraph or whole unit. A piece is left out
    if it shares a block with the chunk or with a piece already taken, such
    as a point of a paragraph already taken. Each piece is added if the
    words taken so far still fit in CITED_WORDS, so a reference to a long
    annex adds nothing.
    """
    cited: dict[int, list[dict]] = {}
    for source, target in unit_targets(refs, chunk_index(chunks)):
        level = "point" if target["point"] else "paragraph" if target["paragraph"] else "article"
        piece = units.piece(make_cite(*(target[k] for k in LOCATION)), level, set())
        if not piece:
            continue
        taken = cited.get(source, [])
        used = {(chunks[source]["act"], seq) for seq in chunks[source]["blocks"]}
        used |= {(p["act"], seq) for p in taken for seq in p["blocks"]}
        if not used & {(piece["act"], seq) for seq in piece["blocks"]} and \
                sum(p["words"] for p in taken) + piece["words"] <= CITED_WORDS:
            cited[source] = [*taken, piece]
    return cited


class Links:
    """Chunks linked by resolved cross-references, in both directions."""

    def __init__(self, chunks: list[dict], blocks: list[dict], refs: list[dict]):
        chunk_of = chunk_index(chunks)
        targets: dict[str, list[int]] = {}  # target as JSON -> chunks it covers
        self.links: dict[int, set[int]] = defaultdict(set)
        for source, target in unit_targets(refs, chunk_of):
            key = json.dumps(target, sort_keys=True)
            if key not in targets:
                targets[key] = sorted({chunk_of[b] for b in gold_blocks(target, blocks) if b in chunk_of})
            for i in targets[key]:
                if i != source:
                    self.links[source].add(i)
                    self.links[i].add(source)

    def linked(self, i: int) -> list[int]:
        return sorted(self.links[i])


class Find(Protocol):
    def __call__(self, query: str, trace: dict | None = None) -> list[int]: ...


def named_units(question: str) -> list[str]:
    """Unit cites, such as "nis2:article:21:::", of the articles, annexes
    and recitals the question names, if it names exactly one act."""
    acts = {KEY_BY_NAME[name] for name in ACT_NAME.findall(question)}
    acts |= {KEY_BY_NUMBER[m.group("number")] for m in ACT_MENTION.finditer(question)
             if m.group("number") in KEY_BY_NUMBER}
    if len(acts) != 1:
        return []
    act = acts.pop()
    cites = [f"{act}:{kind}:{split_ident(item[1])[0]}:::"
             for m in REFERENCE.finditer(question) for group in read_chain(m.group("chain"))
             for kind in ("article", "annex", "recital") for item in group[kind] if item[0] == "one"]
    return list(dict.fromkeys(cites))


def build(retriever: str, rerank: int, chunks: list[dict], rewrite: bool = False,
          lookup: bool = False, links: int = 0, parent: bool = False,
          groups: bool = False, route: bool = False) -> tuple[Find, dict, str]:
    """A search function for the retriever, the settings that describe it,
    and a short name for run records, such as "hybrid+rerank20".

    The search function takes a question and returns chunk indexes, best
    first. Given a trace dict, it records what the router found. With rerank > 0, the top rerank chunks are reordered by the
    reranker. rewrite adds candidates from rewritten queries before
    reranking. links adds the chunks linked to the top links reranked
    chunks. parent reranks each chunk as its paragraph. groups reranks each
    chunk together with the provisions it cites and puts those right after
    it. route places the best chunks of each topic the router finds right
    after the top chunk. lookup puts the chunks of named units first.
    """
    if (rewrite or links or parent or groups) and not rerank:
        raise ValueError("rewrite, links, parent and groups need rerank")
    if route and not rewrite:
        raise ValueError("route needs rewrite")
    details = {}
    if retriever in ("bm25", "hybrid"):
        index = bm25_index([c["text"] for c in chunks])
        details["bm25"] = {"library": f"bm25s {bm25s.__version__}", "method": "lucene", "k1": K1, "b": B,
                           "token_pattern": TOKEN_PATTERN, "stopwords": None, "stemmer": None}
    if retriever in ("dense", "hybrid"):
        dense = DenseIndex(VECTORS_DIR / Path(server_model()["file"]).stem)
        details["dense"] = {key: dense.meta[key] for key in ("model", "query_prompt", "dims", "created_at")}
    if retriever == "hybrid":
        details["fusion"] = {"method": "rrf", "k": RRF_K, "when": "question names a legal identifier (refs.REFERENCE)"}

    def find(query: str, trace: dict | None = None) -> list[int]:
        if retriever == "bm25":
            return search(index, query, DEPTH)
        if retriever == "dense":
            return dense.search(query, DEPTH)
        if REFERENCE.search(query):
            return rrf([search(index, query, DEPTH), dense.search(query, DEPTH)], DEPTH)
        return dense.search(query, DEPTH)

    name = retriever
    if rerank:
        reranker = Reranker()
        details["rerank"] = {"model": reranker.model, "candidates": rerank}
        name += f"+rerank{rerank}"
        first_stage = find
        blocks = load_units([act.key for act in ACTS])
        refs = [json.loads(line) for act in ACTS for line in open(REFS_DIR / f"{act.key}.jsonl")]
        units = Units(blocks)
        texts = [c["text"] for c in chunks]
        if parent:
            for i, c in enumerate(chunks):
                piece = units.piece(c["parents"]["paragraph"], "paragraph", set())
                if piece and piece["words"] <= PARENT_WORDS:
                    texts[i] = piece["text"]
            details["parent"] = {"level": "paragraph", "max_words": PARENT_WORDS}
            name += "+parent"
        cited_chunks: dict[int, list[int]] = {}
        if groups:
            chunk_of = chunk_index(chunks)
            for i, pieces in cited_pieces(chunks, units, refs).items():
                texts[i] += "\n\nCited:\n" + "\n\n".join(p["text"] for p in pieces)
                cited_chunks[i] = list(dict.fromkeys(chunk_of[p["act"], seq] for p in pieces
                                                     for seq in p["blocks"] if (p["act"], seq) in chunk_of))
            details["groups"] = {"direction": "cited", "max_cited_words": CITED_WORDS}
            name += "+groups"

        rewriter = Rewriter() if rewrite else None
        if rewriter:
            details["rewrite"] = {"model": rewriter.model, "prompt": PROMPT, "max_queries": MAX_QUERIES,
                                  "depth": REWRITE_DEPTH, "temperature": 0}
            name += "+rewrite"
        graph = Links(chunks, blocks, refs) if links else None
        if graph:
            details["links"] = {"top": links, "directions": "cited and citing", "source": "data/refs"}
            name += f"+links{links}"
        router = Router() if route else None
        if router:
            notes = NotesIndex()
            details["route"] = {"model": router.model, "prompt": router.prompt, "max_topics": MAX_TOPICS,
                                "depth": TOPIC_DEPTH, "note_hits": NOTE_HITS, "top": TOPIC_TOP, "notes_model": notes.meta["model"],
                                "temperature": 0}
            name += "+route"
            by_paragraph = defaultdict(list)
            for i, c in enumerate(chunks):
                by_paragraph[c["parents"]["paragraph"]].append(i)

            def topic_order(topic: dict, trace: dict | None = None) -> list[int]:
                started = time.perf_counter()
                acts = set(topic["acts"])
                pool = [i for i in first_stage(topic["query"]) if chunks[i]["act"] in acts][:TOPIC_DEPTH]
                hits = notes.search(topic["query"], NOTE_HITS, acts)
                pool += [i for note in hits for cover in note["covers"] for i in by_paragraph[cover]]
                scores = reranker.score_ids(topic["query"], list(dict.fromkeys(pool)), texts)
                order = by_score(scores)
                tr.add(trace, "topic", f"Topic: {topic['topic']}", started,
                       f"{tr.plural(len(scores), 'candidate')}, top {TOPIC_TOP} placed after the top chunk",
                       [{"title": "Query", "fields": {"query": topic["query"], "legal concept": topic["legal"],
                                                      "acts": ", ".join(NAME_BY_KEY[a] for a in topic["acts"])}},
                        {"title": "Catalog notes found", "rows": [
                            {"label": f"{NAME_BY_KEY[n['act']]} {n['unit'].capitalize()} {n['number']}, {n['title']}",
                             "note": n["about"], "text": "\n".join(n["situations"])} for n in hits]},
                        {"title": "Reranked against the topic's query", "rows": tr.chunk_rows(chunks, order, scores)}])
                return order

        def find(query: str, trace: dict | None = None) -> list[int]:
            routed = None
            if router:
                started = time.perf_counter()
                routed = router(query)
                if trace is not None:
                    trace["route"] = routed
                tr.add(trace, "route", "Router", started,
                       f"{tr.plural(len(routed['topics']), 'topic')}"
                       + (f", {len(routed['outside'])} outside the corpus" if routed["outside"] else ""),
                       [{"title": "Topics", "rows": [
                           {"label": t["topic"], "note": f"{t['legal']} ({', '.join(NAME_BY_KEY[a] for a in t['acts'])})",
                            "text": f"Query: {t['query']}"} for t in routed["topics"]]},
                        {"title": "Outside the corpus", "rows": [{"label": o} for o in routed["outside"]]}])
            started = time.perf_counter()
            candidates = first_stage(query)
            tr.add(trace, "search", "First-stage search", started,
                   f"{tr.plural(len(candidates), 'candidate')}, top {rerank} go to the reranker",
                   [{"title": "Method", "fields": {"method": "dense + BM25, reciprocal rank fusion"
                                                   if retriever == "hybrid" and REFERENCE.search(query) else
                                                   "dense" if retriever != "bm25" else "BM25"}},
                    {"title": "Top candidates", "rows": tr.chunk_rows(chunks, candidates, limit=rerank)}])
            pool = candidates[:rerank]
            if rewriter:
                started = time.perf_counter()
                rewrites = rewriter(query)
                rows = []
                for q in rewrites:
                    found = first_stage(q)[:REWRITE_DEPTH]
                    pool += found
                    rows.append({"title": f"Query: {q}", "rows": tr.chunk_rows(chunks, found)})
                tr.add(trace, "rewrite", "Query rewriting", started,
                       f"{len(rewrites)} {'query' if len(rewrites) == 1 else 'queries'}, {REWRITE_DEPTH} candidates each", rows)
            started = time.perf_counter()
            scores = reranker.score_ids(query, list(dict.fromkeys(pool)), texts)
            tr.add(trace, "rerank", "Reranking", started,
                   f"{tr.plural(len(scores), 'candidate')} scored against the question",
                   [{"title": "Best scores", "rows": tr.chunk_rows(chunks, by_score(scores), scores)}])
            if graph:
                started = time.perf_counter()
                linked = [j for i in by_score(scores)[:links] for j in graph.linked(i) if j not in scores]
                linked_scores = reranker.score_ids(query, list(dict.fromkeys(linked)), texts)
                scores |= linked_scores
                tr.add(trace, "links", "Reference links", started,
                       f"{tr.plural(len(linked_scores), 'provision')} linked to the top {links}",
                       [{"title": "Linked and scored", "rows": tr.chunk_rows(chunks, by_score(linked_scores),
                                                                             linked_scores)}])
            order = by_score(scores)
            if routed:
                # Each topic's best chunks go right after the top chunk. A
                # topic the question's own ranking already found adds little.
                top = [i for t in routed["topics"] for i in topic_order(t, trace)[:TOPIC_TOP]]
                order = list(dict.fromkeys([*order[:1], *top, *order]))
            ranked = [j for i in order for j in [i, *cited_chunks.get(i, [])]]
            ranked = list(dict.fromkeys(ranked))
            seen = set(ranked)
            return ranked + [i for i in candidates if i not in seen]

    if lookup:
        by_unit = defaultdict(list)
        for i, chunk in enumerate(chunks):
            by_unit[chunk["parents"]["article"]].append(i)
        details["lookup"] = "chunks of articles, annexes and recitals the question names come first"
        name += "+lookup"
        retrieved = find

        def find(query: str, trace: dict | None = None) -> list[int]:
            named = named_units(query)
            first = [i for cite in named for i in by_unit[cite]]
            seen = set(first)
            found = [i for i in retrieved(query, trace) if i not in seen]
            if named:
                tr.add(trace, "lookup", "Named lookup", time.perf_counter(),
                       f"{tr.plural(len(named), 'unit')} the question names placed first",
                       [{"title": "Named units", "rows": tr.chunk_rows(chunks, first)}])
            return first + found

    return find, details, name


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("retriever", choices=["bm25", "dense", "hybrid"])
    parser.add_argument("--rerank", type=int, default=0, metavar="N",
                        help="rerank the top N chunks with the reranker server")
    parser.add_argument("--rewrite", action="store_true", help="add candidates from queries the LLM rewrites")
    parser.add_argument("--lookup", action="store_true", help="put the units the question names first")
    parser.add_argument("--route", action="store_true", help="place the best chunks of each routed topic near the top")
    parser.add_argument("--links", type=int, default=0, metavar="N",
                        help="add chunks linked by cross-references to the top N reranked chunks")
    parser.add_argument("--parent", action="store_true", help="rerank each chunk as its paragraph")
    parser.add_argument("--groups", action="store_true",
                        help="rerank each chunk with the provisions it cites, and keep them together")
    args = parser.parse_args()
    retriever = args.retriever

    chunks = [json.loads(line) for line in open(CHUNKS)]
    find, details, name = build(retriever, args.rerank, chunks, args.rewrite, args.lookup, args.links,
                                args.parent, args.groups, args.route)

    units = Units(load_units([act.key for act in ACTS]))
    questions = load_questions()
    ranked = {q["id"]: [chunks[i] for i in find(q["question"])] for q in questions}
    for level in LEVELS:
        rankings = {qid: expand(found, level, units) for qid, found in ranked.items()}
        results = score(rankings, questions)
        settings = {"chunking": "small chunks (chunk.py)", "expansion": level, "retrieval": retriever,
                    **details, "depth": DEPTH}
        path = write_run(f"{name}_{level}", settings, results)
        print(f"\n== {name} {level} ({path})\n{report(results)}")


if __name__ == "__main__":
    main()
