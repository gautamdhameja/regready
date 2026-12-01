"""Rerank ordering, tested with a stand-in for the reranker server."""

from regready.rerank import Reranker


def fake_reranker(scores_by_text):
    reranker = Reranker.__new__(Reranker)  # skip __init__, which asks the server for its model
    reranker.scores = lambda query, texts: [scores_by_text[t] for t in texts]
    return reranker


def test_top_candidates_are_reordered_by_score():
    texts = ["a", "b", "c"]
    reranker = fake_reranker({"a": 0.1, "b": 0.9, "c": 0.5})
    assert reranker.rerank("q", [0, 1, 2], texts, depth=3) == [1, 2, 0]


def test_candidates_past_depth_keep_their_order():
    texts = ["a", "b", "c", "d"]
    reranker = fake_reranker({"a": 0.1, "b": 0.9})
    assert reranker.rerank("q", [0, 1, 2, 3], texts, depth=2) == [1, 0, 2, 3]
