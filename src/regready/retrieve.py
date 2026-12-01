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

Run: uv run python -m regready.retrieve bm25
     uv run python -m regready.retrieve dense
     uv run python -m regready.retrieve hybrid
     uv run python -m regready.retrieve hybrid --rerank 50
Each run scores every expansion level and writes one run record per level
to eval/runs/ (see score.py).
"""

import argparse
import json
from collections import Counter, defaultdict
from collections.abc import Callable
from pathlib import Path

import bm25s

from regready.chunk import label, lead_ins, parents
from regready.corpus import ACTS, NAME_BY_KEY
from regready.embed import VECTORS_DIR, DenseIndex, server_model
from regready.parse import LOCATION
from regready.refs import REFERENCE
from regready.rerank import Reranker
from regready.score import load_questions, load_units, report, score, write_run

CHUNKS = Path("data/chunks/blocks.jsonl")
LEVELS = ("chunk", "point", "paragraph", "article")
DEPTH = 100  # chunks retrieved per question
RRF_K = 60  # Cormack, Clarke and Buettcher, SIGIR 2009
K1, B = 1.2, 0.75
# bm25s's default pattern drops one-character tokens, such as the "1" in
# "Article 6(1)" or the "a" in "point (a)".
TOKEN_PATTERN = r"(?u)\b\w+\b"


def tokenize(texts: list[str]) -> list[list[str]]:
    return bm25s.tokenize(texts, token_pattern=TOKEN_PATTERN, stopwords=None,
                          return_ids=False, show_progress=False)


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
    ids, scores = index.retrieve([terms], k=min(depth, index.scores["num_docs"]), show_progress=False)
    return [int(i) for i, score in zip(ids[0], scores[0]) if score > 0]


def rrf(rankings: list[list[int]], depth: int, k: int = RRF_K) -> list[int]:
    """Merge rankings with reciprocal rank fusion.

    Each document scores 1 / (k + rank) in every ranking it appears in,
    summed. Only ranks count, so BM25 scores and cosine similarities, which
    are on different scales, never need to be compared. A larger k flattens
    the difference between top and lower ranks.
    """
    scores: Counter[int] = Counter()
    for ranking in rankings:
        for rank, doc in enumerate(ranking, start=1):
            scores[doc] += 1 / (k + rank)
    return [doc for doc, _ in scores.most_common(depth)]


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
        text = "\n".join([header, *lead, *(b["text"] for b in blocks)])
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


def build(retriever: str, rerank: int, chunks: list[dict]) -> tuple[Callable[[str], list[int]], dict, str]:
    """A search function for the retriever, the settings that describe it,
    and a short name for run records, such as "hybrid+rerank20".

    The search function takes a question and returns chunk indexes, best
    first. With rerank > 0, the top rerank chunks are reordered by the
    reranker.
    """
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

    def find(query: str) -> list[int]:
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
        texts = [c["text"] for c in chunks]

        def find(query: str) -> list[int]:
            return reranker.rerank(query, first_stage(query), texts, rerank)

    return find, details, name


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("retriever", choices=["bm25", "dense", "hybrid"])
    parser.add_argument("--rerank", type=int, default=0, metavar="N",
                        help="rerank the top N chunks with the reranker server")
    args = parser.parse_args()
    retriever = args.retriever

    chunks = [json.loads(line) for line in open(CHUNKS)]
    find, details, name = build(retriever, args.rerank, chunks)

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
