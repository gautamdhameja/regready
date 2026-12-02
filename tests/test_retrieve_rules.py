"""Retrieval rules, tested on small hand-made inputs."""

import json

from regready.chunk import build
from regready.parse import make_cite
from regready.retrieve import Units, bm25_index, expand, rrf, search, tokenize


def test_tokenize_splits_identifiers():
    assert tokenize(["Article 6(1), point (a), of Regulation (EU) 2016/679"]) == [
        ["article", "6", "1", "point", "a", "of", "regulation", "eu", "2016", "679"]]


def test_rare_terms_outrank_common_ones():
    index = bm25_index(["data breach notification", "data processing", "data subject"])
    assert search(index, "data breach", 3)[0] == 0


def test_documents_without_query_terms_are_left_out():
    assert search(bm25_index(["data breach", "processing"]), "breach", 10) == [0]


def block(seq, text, paragraph=None, point=None, kind="text"):
    return {"seq": seq, "act": "ai_act", "unit": "article", "number": "5", "part": None,
            "paragraph": paragraph, "point": point, "kind": kind, "text": text,
            "title": "Prohibited AI practices", "chapter": "II", "section": None,
            "version_date": "2026-07-27", "cite": make_cite("ai_act", "article", "5", None, paragraph, point)}


BLOCKS = [block(0, "Prohibited AI practices", kind="title"),
          block(1, "The following shall be prohibited:", "1"),
          block(2, "emotion recognition;", "1", "f"),
          block(3, "real-time remote biometric identification.", "1", "h"),
          block(4, "Member States may decide.", "2")]
UNITS = Units(BLOCKS)
CHUNKS = {c["blocks"][0]: c for c in build(BLOCKS)}


def test_point_piece_carries_its_lead_in():
    [piece] = expand([CHUNKS[2]], "point", UNITS)
    assert piece["text"] == ("AI Act, Article 5(1)(f), Prohibited AI practices\n"
                             "The following shall be prohibited:\nemotion recognition;")


def test_chunks_of_one_paragraph_become_one_piece():
    pieces = expand([CHUNKS[2], CHUNKS[3], CHUNKS[4]], "paragraph", UNITS)
    assert [p["blocks"] for p in pieces] == [[1, 2, 3], [4]]
    assert pieces[0]["text"].split("\n")[0] == "AI Act, Article 5(1), Prohibited AI practices"


def test_blocks_already_in_context_are_left_out():
    # The point comes first, then the lead-in block, which expands to the
    # whole paragraph at point level. Only the blocks not yet seen are added.
    pieces = expand([CHUNKS[2], CHUNKS[1]], "point", UNITS)
    assert [p["blocks"] for p in pieces] == [[2], [1, 3]]


def test_article_level_takes_the_whole_article():
    [piece] = expand([CHUNKS[4], CHUNKS[2]], "article", UNITS)
    assert piece["blocks"] == [1, 2, 3, 4]
    assert piece["words"] == len(piece["text"].split())


def test_rrf_rewards_documents_ranked_high_in_both_lists():
    # Document 2 is second in both lists; 1 and 3 are first in one list and
    # missing from the other. 2/(60+2) beats 1/(60+1).
    assert rrf([[1, 2], [3, 2]], depth=3)[0] == 2


def test_rrf_cuts_to_depth():
    assert len(rrf([[1, 2, 3], [4, 5, 6]], depth=2)) == 2


def test_rrf_keeps_first_seen_order_for_ties():
    # 1 and 3 tie, as do 2 and 4. Ties keep the order documents were first seen.
    assert rrf([[1, 2], [3, 4]], depth=4) == [1, 3, 2, 4]


def test_markers_below_the_piece_level_are_put_back_once():
    from regready.retrieve import marked
    blocks = [{"paragraph": "1", "point": None, "text": "Lead-in:"},
              {"paragraph": "1", "point": "a", "text": "first;"},
              {"paragraph": "1", "point": "a", "text": "more of the first;"},
              {"paragraph": "2", "point": None, "text": "Second paragraph."}]
    article = {"paragraph": None, "point": None}
    assert marked(blocks, article) == ["1. Lead-in:", "(a) first;", "more of the first;", "2. Second paragraph."]
    assert marked(blocks[:3], {"paragraph": "1", "point": None}) == ["Lead-in:", "(a) first;", "more of the first;"]


def test_links_join_citing_and_cited_chunks_both_ways():
    from regready.retrieve import Links
    blocks = [{"act": "ai_act", "seq": seq, "unit": unit, "number": number, "part": None, "paragraph": paragraph,
               "point": point, "kind": "text"}
              for seq, unit, number, paragraph, point in [(1, "article", "6", "2", None), (2, "annex", "III", "4", "a"),
                                                          (3, "annex", "III", "4", "b"), (4, "article", "7", "1", None)]]
    chunks = [{"act": "ai_act", "blocks": [seq]} for seq in (1, 2, 3, 4)]
    blocks.append({"act": "gdpr", "seq": 1, "unit": "article", "number": "22", "part": None, "paragraph": "1",
                   "point": None, "kind": "text"})
    chunks.append({"act": "gdpr", "blocks": [1]})
    refs = [{"source": "ai_act:article:6::2:", "seq": 1, "status": "resolved",
             "targets": [{"act": "ai_act", "unit": "annex", "number": "III"}]},
            {"source": "ai_act:article:7::1:", "seq": 4, "status": "resolved",
             "targets": [{"act": "gdpr", "unit": "article", "number": "22"}]},
            {"source": "ai_act:article:7::1:", "seq": 4, "status": "unresolved", "targets": []}]
    links = Links(chunks, blocks, refs)
    assert links.linked(0) == [1, 2]
    assert links.linked(1) == [0]
    assert links.linked(3) == [4]


def target(paragraph=None, point=None):
    return {"act": "ai_act", "unit": "article", "number": "5", "part": None, "paragraph": paragraph, "point": point}


def test_cited_pieces_follow_references_at_their_own_level():
    from regready.retrieve import cited_pieces
    chunks = [CHUNKS[seq] for seq in (1, 2, 3, 4)]
    refs = [{"source": "ai_act:article:5::2:", "seq": 4, "status": "resolved", "targets": [target("1", "f")]},
            {"source": "ai_act:article:5::2:", "seq": 4, "status": "resolved", "targets": [target("1", "f")]},
            {"source": "ai_act:article:5::2:", "seq": 4, "status": "unresolved", "targets": [target("1", "h")]}]
    cited = cited_pieces(chunks, UNITS, refs)
    assert [p["cite"] for p in cited[3]] == ["ai_act:article:5::1:f"]  # once, and only resolved references
    assert cited[3][0]["text"].endswith("The following shall be prohibited:\nemotion recognition;")


def test_cited_pieces_skip_the_chunks_own_text_and_long_targets(monkeypatch):
    from regready import retrieve
    chunks = [CHUNKS[seq] for seq in (1, 2, 3, 4)]
    own = [{"source": "ai_act:article:5::1:f", "seq": 2, "status": "resolved", "targets": [target("1")]}]
    assert retrieve.cited_pieces(chunks, UNITS, own) == {}  # paragraph 1 holds the chunk itself
    monkeypatch.setattr(retrieve, "CITED_WORDS", 5)
    long = [{"source": "ai_act:article:5::2:", "seq": 4, "status": "resolved", "targets": [target("1")]}]
    assert retrieve.cited_pieces(chunks, UNITS, long) == {}


def test_cited_pieces_skip_a_point_of_a_paragraph_already_taken():
    from regready.retrieve import cited_pieces
    chunks = [CHUNKS[seq] for seq in (1, 2, 3, 4)]
    refs = [{"source": "ai_act:article:5::2:", "seq": 4, "status": "resolved",
             "targets": [target("1"), target("1", "f")]}]
    assert [p["cite"] for p in cited_pieces(chunks, UNITS, refs)[3]] == ["ai_act:article:5::1:"]


class StubReranker:
    """Scores texts by the words they contain, in place of the reranker server."""
    model = {"file": "stub"}

    def score_ids(self, query, ids, texts):
        return {i: 0.9 if "Member States" in texts[i] else 0.5 if "prohibited" in texts[i] else 0.1 for i in ids}


def test_search_reranks_keeps_cited_chunks_with_their_chunk_and_appends_the_rest(tmp_path, monkeypatch):
    from regready import retrieve
    from regready.corpus import ACTS
    for act in ACTS:
        (tmp_path / f"{act.key}.jsonl").write_text("")
    # Paragraph 2 cites point (h) of paragraph 1.
    ref = {"source": "ai_act:article:5::2:", "seq": 4, "status": "resolved", "targets": [target("1", "h")]}
    (tmp_path / "ai_act.jsonl").write_text(json.dumps(ref) + "\n")
    monkeypatch.setattr(retrieve, "REFS_DIR", tmp_path)
    monkeypatch.setattr(retrieve, "load_units", lambda acts: BLOCKS)
    monkeypatch.setattr(retrieve, "Reranker", StubReranker)
    chunks = [CHUNKS[seq] for seq in (1, 2, 3, 4)]  # lead-in, (f), (h), paragraph 2

    find, details, name = retrieve.build("bm25", 2, chunks, groups=True)
    assert name == "bm25+rerank2+groups"
    # BM25 ranks (f) first. The reranker sees the top 2, (f) and paragraph 2.
    first_stage = retrieve.search(retrieve.bm25_index([c["text"] for c in chunks]), QUERY, retrieve.DEPTH)
    assert first_stage == [1, 3, 0, 2]
    # The reranker puts paragraph 2 first, and the point it cites, (h),
    # comes right after it. Then (f). Last the lead-in, which was found but
    # not reranked. (h) appears once.
    assert find(QUERY) == [3, 2, 1, 0]


QUERY = "emotion recognition following Member"
