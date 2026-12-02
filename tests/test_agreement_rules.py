"""Agreement between hand labels and the scorer, tested on small inputs."""

from regready.agreement import compare, scorer_scores

REPORT = """# Scores

## Scorer report, as returned

## Scores
| id | type | A fact | A cond | A cite | B fact | B cond | B cite |
|---|---|---|---|---|---|---|---|
| q001 | lookup | 2 | 1 | 2 | 2 | 2 | 2 |
| q020 | unanswerable | A scope 2, A use 1 | | | B scope 0, B use 2 | | |
"""


def test_scorer_table_is_read_for_both_question_kinds(tmp_path):
    path = tmp_path / "scores.md"
    path.write_text(REPORT)
    assert scorer_scores(path) == {"q001": {"a": {"fact": 2, "cond": 1, "cite": 2}, "b": {"fact": 2, "cond": 2, "cite": 2}},
                                   "q020": {"a": {"scope": 2, "use": 1}, "b": {"scope": 0, "use": 2}}}


def test_agreement_skips_unlabelled_answers_and_lists_differences(tmp_path):
    path = tmp_path / "scores.md"
    path.write_text(REPORT)
    labels = [{"id": "q001", "a": {"fact": 2, "cond": 0, "cite": 2}, "b": {"fact": 2, "cond": 2, "cite": 2}},
              {"id": "q020", "a": {"scope": 2, "use": 1}, "b": {"scope": -1, "use": -1}}]
    result = compare(labels, scorer_scores(path))
    assert result["criteria"]["cond"] == {"answers": 2, "exact": 0.5, "within 1": 1.0, "bias": -0.5}
    assert result["criteria"]["scope"] == {"answers": 1, "exact": 1.0, "within 1": 1.0, "bias": 0.0}
    assert result["same preference"] == "1 of 1"  # both prefer B on q001; q020 is half labelled
    assert result["differences"] == ["q001 A cond: label 0, scorer 1"]
