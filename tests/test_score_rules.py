"""Scoring rules, tested on small hand-made units and rankings."""

import pytest

from regready.score import gold_blocks, score_question, within_budget


def unit(seq, paragraph=None, point=None, number="5", kind="text"):
    return {"seq": seq, "act": "ai_act", "unit": "article", "number": number, "part": None,
            "paragraph": paragraph, "point": point, "kind": kind}


# Article 5: title, 5(1) lead-in, 5(1)(a), 5(2). Article 113: point (c) in
# an unnumbered paragraph.
UNITS = [unit(0, kind="title"), unit(1, "1"), unit(2, "1", "a"), unit(3, "2"),
         unit(10, number="113", point="c")]


def gold(number="5", paragraph=None, point=None):
    g = {"act": "ai_act", "unit": "article", "number": number}
    if paragraph:
        g["paragraph"] = paragraph
    if point:
        g["point"] = point
    return g


def piece(*blocks, words=100):
    return {"act": "ai_act", "blocks": list(blocks), "words": words}


def question(*golds):
    return {"id": "q", "type": "lookup", "gold": list(golds)}


def test_paragraph_covers_its_points():
    assert gold_blocks(gold(paragraph="1"), UNITS) == {("ai_act", 1), ("ai_act", 2)}


def test_point_without_paragraph_matches_any_paragraph():
    assert gold_blocks(gold("113", point="c"), UNITS) == {("ai_act", 10)}


def test_title_blocks_do_not_count():
    assert ("ai_act", 0) not in gold_blocks(gold(), UNITS)


def test_budget_stops_at_the_first_piece_that_does_not_fit():
    ranking = [piece(1, words=500), piece(2, words=300), piece(3, words=10)]
    assert within_budget(ranking, 750) == ranking[:1]


def test_first_piece_is_always_included():
    ranking = [piece(1, words=900)]
    assert within_budget(ranking, 750) == ranking


def test_one_block_of_a_unit_is_enough():
    result = score_question(question(gold(paragraph="1")), [piece(2)], UNITS)
    assert result["recall@750"] == 1.0


def test_recall_full_recall_and_missed():
    result = score_question(question(gold(paragraph="1"), gold(paragraph="2")), [piece(1)], UNITS)
    assert result["recall@750"] == 0.5
    assert result["full_recall@750"] == 0.0
    assert result["missed@750"] == ["ai_act:article:5::2:"]


def test_budget_limits_what_is_found():
    ranking = [piece(1, words=700), piece(3, words=700)]
    result = score_question(question(gold(paragraph="1"), gold(paragraph="2")), ranking, UNITS)
    assert result["recall@750"] == 0.5
    assert result["recall@1500"] == 1.0


def test_mrr_uses_the_first_piece_with_a_gold_block():
    result = score_question(question(gold(paragraph="2")), [piece(1), piece(2), piece(3)], UNITS)
    assert result["mrr"] == pytest.approx(1 / 3)


def test_ndcg_counts_a_citation_once():
    # Two pieces of 5(1) at the top, then 5(2). Only the first 5(1) piece
    # is relevant.
    ranking = [piece(1), piece(2), piece(3)]
    result = score_question(question(gold(paragraph="1"), gold(paragraph="2")), ranking, UNITS)
    ideal = 1 + 1 / 1.584962500721156
    assert result["ndcg@10"] == pytest.approx((1 + 1 / 2) / ideal)


def test_gold_that_matches_no_block_is_an_error():
    with pytest.raises(ValueError):
        score_question(question(gold("99")), [piece(1)], UNITS)
