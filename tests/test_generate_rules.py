"""Citation and answer-score rules, tested without an LLM server."""

from regready.generate import cited, prompt
from regready.score import score_answer


def piece(cite, *blocks):
    return {"act": "gdpr", "cite": cite, "blocks": list(blocks), "text": f"GDPR, {cite}\nText."}


PIECES = [piece("gdpr:article:33::1:", 1), piece("gdpr:article:34::1:", 2), piece("gdpr:article:4::1:", 3)]
UNITS = [{"act": "gdpr", "seq": seq, "unit": "article", "number": number, "part": None, "paragraph": "1",
          "point": None, "kind": "text"} for seq, number in ((1, "33"), (2, "34"), (3, "4"))]
QUESTION = {"gold": [{"act": "gdpr", "unit": "article", "number": "33", "paragraph": "1"}]}


def reply(answer, short_answer="Yes."):
    return {"short_answer": short_answer, "answer": answer}


def test_prompt_numbers_the_provisions_from_one():
    text = prompt("How fast?", PIECES[:2])
    assert "[1] GDPR, gdpr:article:33::1:" in text and "[2] GDPR, gdpr:article:34::1:" in text
    assert text.endswith("Question: How fast?")


def test_citations_are_read_in_order_of_first_use():
    sources, invalid = cited(reply("Within 72 hours [1]. Tell the people too [2][1]."), PIECES)
    assert [p["cite"] for p in sources] == ["gdpr:article:33::1:", "gdpr:article:34::1:"]
    assert invalid == []


def test_numbers_without_a_provision_are_reported():
    _, invalid = cited(reply("See [4] and [0]."), PIECES)
    assert invalid == [4, 0]


def test_citation_recall_and_precision():
    scores = score_answer(QUESTION, False, PIECES[:2], UNITS)
    assert scores == {"citation_recall": 1.0, "citation_precision": 0.5, "abstained": 0.0}


def test_no_citations_scores_zero():
    assert score_answer(QUESTION, True, [], UNITS) == {"citation_recall": 0.0, "citation_precision": 0.0,
                                                       "abstained": 1.0}


def test_unanswerable_scores_only_abstention():
    assert score_answer({"gold": []}, True, [], UNITS) == {"abstained": 1.0}


def test_markers_that_name_a_point_count_as_citations():
    sources, _ = cited(reply("From 2 December 2027 [2(c)(i)], see also [1]."), PIECES)
    assert [p["cite"] for p in sources] == ["gdpr:article:34::1:", "gdpr:article:33::1:"]


def test_one_marker_can_cite_several_provisions():
    sources, _ = cited(reply("Report it [2(e); 3] and keep records [1, 2]."), PIECES)
    assert [p["cite"] for p in sources] == ["gdpr:article:34::1:", "gdpr:article:4::1:", "gdpr:article:33::1:"]


def test_a_point_range_cites_one_provision():
    sources, _ = cited(reply("All of [2(h)(i)-(iii)]."), PIECES)
    assert [p["cite"] for p in sources] == ["gdpr:article:34::1:"]


def test_citations_in_the_short_answer_count():
    sources, _ = cited(reply("Within 72 hours [1].", short_answer="Yes, within 72 hours [3]."), PIECES)
    assert [p["cite"] for p in sources] == ["gdpr:article:4::1:", "gdpr:article:33::1:"]


def test_the_fetch_rule_goes_before_the_abstain_rule():
    from regready.generate import FETCH_RULE, MISSING_RULE, SYSTEM, system_prompt
    assert MISSING_RULE in SYSTEM
    assert system_prompt() == SYSTEM
    assert f"{FETCH_RULE}\n{MISSING_RULE}" in system_prompt(fetch=True)


def test_fetch_returns_a_new_numbered_piece_or_says_why_not(monkeypatch):
    from regready import generate
    from regready.retrieve import Units
    blocks = [{"seq": seq, "act": "ai_act", "unit": "article", "number": "5", "part": None, "paragraph": "1",
               "point": point, "kind": "text", "text": text, "title": "Prohibited AI practices",
               "cite": f"ai_act:article:5::1:{point or ''}"}
              for seq, point, text in [(1, None, "The following shall be prohibited:"),
                                       (2, "f", "emotion recognition;")]]
    units = Units(blocks)
    have = [{"cite": "ai_act:article:5::1:"}]
    piece, text = generate.fetch_piece({"act": "ai_act", "unit": "article", "number": "5", "paragraph": "1",
                                        "point": "f"}, have, units)
    assert piece and piece["cite"] == "ai_act:article:5::1:f" and text.startswith("[2] AI Act, Article 5(1)(f)")
    assert generate.fetch_piece({"act": "ai_act", "unit": "article", "number": "5", "paragraph": "1"},
                                have, units) == (None, "You already have this provision as [1].")
    assert generate.fetch_piece({"act": "ai_act", "unit": "article", "number": "9"}, have, units)[0] is None
    assert generate.fetch_piece({"act": "eprivacy", "unit": "article", "number": "5"}, have, units)[0] is None
    monkeypatch.setattr(generate, "FETCH_WORDS", 3)
    assert "Fetch one paragraph" in generate.fetch_piece({"act": "ai_act", "unit": "article", "number": "5"},
                                                         have, units)[1]


def test_search_returns_only_new_short_pieces_numbered_after_the_context():
    from regready import generate
    from regready.retrieve import Units
    found = [{"cite": "a", "words": 5, "text": "A"}, {"cite": "b", "words": 900, "text": "B"},
             {"cite": "c", "words": 5, "text": "C"}]
    tools = generate.Tools(units=Units([]), search=lambda query: found)
    new, text = generate.search_pieces({"query": "x"}, [{"cite": "a"}], tools)
    assert [p["cite"] for p in new] == ["c"] and text == "[2] C"
    assert generate.search_pieces({"query": " "}, [], tools) == ([], "Give a query.")
