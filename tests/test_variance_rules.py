"""Run-to-run comparison, tested on small inputs."""

from regready.variance import compare, overlap


def run(recall, cited, abstain=False, invalid=()):
    return {"summary": {"answerable": {"citation_recall": recall, "citation_precision": 0.5, "abstained": 0.0},
                        "unanswerable": {"abstained": 1.0}},
            "questions": [{"id": "q001", "type": "lookup", "cited": cited, "abstain": abstain,
                           "invalid_markers": list(invalid), "scores": {"citation_recall": recall}},
                          {"id": "q020", "type": "unanswerable", "cited": [], "abstain": True,
                           "invalid_markers": [], "scores": {"abstained": 1.0}}]}


def test_overlap_is_mean_pairwise_jaccard():
    assert overlap([["a", "b"], ["a", "b"]]) == 1.0
    assert overlap([["a", "b"], ["a"], ["a", "b"]]) == 0.67  # 0.5, 1 and 0.5
    assert overlap([[], []]) == 1.0


def test_compare_reports_spread_and_only_changing_questions():
    result = compare([run(1.0, ["a"]), run(0.5, ["b"], invalid=[24])])
    assert result["metrics"]["citation_recall"] == {"mean": 0.75, "low": 0.5, "high": 1.0}
    assert result["metrics"]["invalid_markers"] == {"mean": 0.5, "low": 0, "high": 1}
    assert [q["id"] for q in result["unstable"]] == ["q001"]
    assert result["unstable"][0]["recall"] == [1.0, 0.5]
