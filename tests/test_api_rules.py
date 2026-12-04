"""The chat API's response and input rules, tested without the data or model
servers."""

import pytest
from pydantic import ValidationError

from regready.api import Question, reply
from regready.corpus import eurlex_url

PIECES = [{"act": "gdpr", "cite": "gdpr:article:33::1:", "blocks": [1], "words": 9,
           "text": "GDPR, Article 33(1), Notification\nThe controller shall notify."},
          {"act": "nis2", "cite": "nis2:annex:I:::", "blocks": [2], "words": 4, "text": "NIS2, Annex I\nSectors."}]


def test_links_point_to_the_unit_anchor_in_the_indexed_text():
    assert eurlex_url("gdpr", "article", "33").endswith("CELEX:02016R0679-20160504#art_33")
    assert eurlex_url("ai_act", "annex", "III").endswith("CELEX:02024R1689-20260727#anx_III")
    assert eurlex_url("data_act", "recital", "99").endswith("CELEX:32023R2854#rct_99")


def test_reply_numbers_sources_and_marks_the_cited_ones():
    result = {"abstain": False, "short_answer": "Yes [2].", "answer": "Within 72 hours."}
    body = reply(result, PIECES, 12.34)
    assert [(s["n"], s["label"], s["text"], s["cited"]) for s in body["sources"]] == [
        (1, "GDPR, Article 33(1), Notification", "The controller shall notify.", False),
        (2, "NIS2, Annex I", "Sectors.", True)]
    assert body["sources"][1]["url"] == eurlex_url("nis2", "annex", "I")
    assert body["seconds"] == 12.3
    assert body["mode"] == "classic" and not any(s["looked_up"] for s in body["sources"])


def test_sources_after_the_retrieved_ones_are_marked_as_looked_up():
    result = {"abstain": False, "short_answer": "Yes [2].", "answer": "Within 72 hours [1]."}
    body = reply(result, PIECES, 30.0, retrieved=1, mode="hybrid")
    assert [s["looked_up"] for s in body["sources"]] == [False, True]
    assert body["mode"] == "hybrid"


def test_questions_are_trimmed_and_must_not_be_empty_or_too_long():
    assert Question(question="  Who reports?  ").question == "Who reports?"
    for bad in ("", "   ", "x" * 2001):
        with pytest.raises(ValidationError):
            Question(question=bad)


def test_mode_is_classic_by_default_and_must_be_known():
    assert Question(question="Who reports?").mode == "classic"
    assert Question(question="Who reports?", mode="hybrid").mode == "hybrid"
    with pytest.raises(ValidationError):
        Question.model_validate({"question": "Who reports?", "mode": "agentic"})


def test_each_question_writes_a_trace(monkeypatch):
    import logging

    from regready import api
    lines = []

    class Collect(logging.Handler):
        def emit(self, record):
            lines.append(record.getMessage())

    handler = Collect()
    api.log.addHandler(handler)
    monkeypatch.setattr(api, "state", {"find": None, "chunks": None, "units": None, "client": None, "tools": "tools"})
    def context(*args, trace):
        trace["route"] = {"topics": [{"query": "breach notification", "acts": ["gdpr", "nis2"]}],
                          "outside": ["national rules on reporting"]}
        return list(PIECES[:1])

    monkeypatch.setattr(api, "context", context)

    def answer(client, question, pieces, thinking, tools, trace):
        trace.setdefault("steps", []).append({"name": "answer"})
        pieces.append(PIECES[1])
        return {"abstain": False, "short_answer": "Yes [1].", "answer": "See [2] and [7].", "fetched": [PIECES[1]["cite"]],
                "seconds": 2.0, "prompt_tokens": 100, "completion_tokens": 20}

    monkeypatch.setattr(api, "answer", answer)
    try:
        body = api.ask(api.Question(question="Who   reports\na breach?", mode="hybrid"))
    finally:
        api.log.removeHandler(handler)
    assert lines[0] == "Question (hybrid): Who reports a breach?"
    assert lines[1:3] == ["  Topics: breach notification (GDPR, NIS2)", "  Outside the corpus: national rules on reporting"]
    lines = lines[2:]
    assert lines[1].startswith("  Retrieved 1 provision, 9 words, in ")
    assert lines[2:5] == ["  Looked up: NIS2 Annex I",
                          "  Answered in 2.0 s. Cites: GDPR Article 33(1); NIS2 Annex I",
                          "  Citation numbers that match no provision: 7"]
    assert lines[5].startswith("  Tokens: 100 in, 20 out. Total ")
    assert [s["looked_up"] for s in body["sources"]] == [False, True]
    assert [step["name"] for step in body["trace"]] == ["answer", "citations"]
    assert body["trace"][1]["summary"] == "2 provisions cited"


def test_long_questions_are_cut_in_the_trace():
    from regready.api import short
    assert short("x" * 100) == "x" * 79 + "…"
