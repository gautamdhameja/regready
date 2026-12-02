"""Blind sheet building, tested on small inputs."""

from regready.sheet import build, labelled, provision


def test_cites_are_named_as_provisions():
    assert provision("ai_act:article:6::3:") == "AI Act Article 6(3)"
    assert provision("ai_act:annex:III::4:a") == "AI Act Annex III, point 4(a)"


def test_source_numbers_become_provisions_and_bad_numbers_are_flagged():
    context = ["gdpr:article:33::1:", "nis2:article:23::4:b"]
    assert labelled("Report it [1]. See [1; 2] and [3].", context) == (
        "Report it [GDPR Article 33(1)]. See [GDPR Article 33(1); NIS2 Article 23(4)(b)] and [invalid citation 3].")


def test_the_same_seed_gives_the_same_order_and_the_key_matches_the_sheet():
    question = {"id": "q001", "type": "lookup", "question": "Q?", "short_answer": "S", "full_answer": "F",
                "gold": [{"act": "gdpr", "unit": "article", "number": "33", "paragraph": "1"}]}
    runs = [{"questions": [{"id": "q001", "short_answer": f"run {n}", "answer": "x", "context": []}]} for n in (1, 2)]
    sheet, key = build(runs, [question], seed=3)
    assert (sheet, key) == build(runs, [question], seed=3)
    first = "1" if sheet.index("Short: run 1") < sheet.index("Short: run 2") else "2"
    assert f"q001: A = run {first}" in key
    assert "Gold citations: GDPR Article 33(1)" in sheet
