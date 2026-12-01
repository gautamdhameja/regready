"""Rerank scoring and ordering, tested with a stand-in for the reranker server."""

from regready.rerank import Reranker, by_score


def fake_reranker(scores_by_text):
    reranker = Reranker.__new__(Reranker)  # skip __init__, which asks the server for its model
    reranker.scores = lambda query, texts: [scores_by_text[t] for t in texts]
    return reranker


def test_scores_are_keyed_by_candidate_index():
    reranker = fake_reranker({"a": 0.1, "b": 0.9, "c": 0.5})
    assert reranker.score_ids("q", [2, 0], ["a", "b", "c"]) == {2: 0.5, 0: 0.1}
    assert reranker.score_ids("q", [], ["a"]) == {}


def test_candidates_are_ordered_by_score_and_ties_keep_their_order():
    assert by_score({3: 0.2, 1: 0.9, 2: 0.2}) == [1, 3, 2]
