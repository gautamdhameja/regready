"""Catalog and routing rules, tested without the model servers."""

from regready.catalog import chapter_titles, provisions, windows
from regready.route import catalog_text, clean, names_an_act


def block(seq, words, unit="article", number="4", paragraph=None, kind="text"):
    return {"seq": seq, "act": "gdpr", "unit": unit, "number": number, "paragraph": paragraph,
            "kind": kind, "text": " ".join(["word"] * words), "title": "Definitions", "chapter": "I"}


def test_long_provisions_are_split_into_windows_at_block_boundaries():
    blocks = [block(1, 300), block(2, 250), block(3, 100), block(4, 700), block(5, 10)]
    assert [[b["seq"] for b in group] for group in windows(blocks, size=600)] == [[1, 2], [3], [4], [5]]


def test_a_short_provision_is_one_window():
    assert len(windows([block(1, 50), block(2, 50)], size=600)) == 1


def test_provisions_lists_articles_and_annexes_once_and_skips_recitals():
    blocks = [block(0, 1, kind="title"), block(1, 5), block(2, 5, unit="recital", number="1"),
              block(3, 5, unit="annex", number="I")]
    assert [(p["cite"], p["chapter"]) for p in provisions(blocks)] == [("gdpr:article:4:::", "I"),
                                                                       ("gdpr:annex:I:::", None)]


def test_chapter_titles_follow_the_chapter_line():
    lines = [{"text": "CHAPTER I"}, {"text": "GENERAL PROVISIONS"}, {"text": "Article 1"},
             {"text": "CHAPTER II"}, {"text": "Principles"}, {"text": "CHAPTER XII PENALTIES"}, {"text": "Article 99"}]
    assert chapter_titles(lines) == {"I": "General provisions", "II": "Principles", "XII": "Penalties"}


def test_catalog_text_has_each_acts_scope_and_chapters():
    notes = [{"act": "gdpr", "unit": "article", "number": "1", "about": "Protects personal data."},
             {"act": "gdpr", "unit": "article", "number": "1", "about": "Second window."},
             {"act": "gdpr", "unit": "article", "number": "5", "about": "Principles."}]
    chapters = {key: {} for key in ("ai_act", "dora", "nis2", "data_act")} | {"gdpr": {"I": "General provisions"}}
    text = catalog_text(notes, chapters)
    assert "gdpr: GDPR (2016/679). Protects personal data.\n  Chapters: I General provisions" in text
    assert "Principles." not in text and "Second window." not in text


def test_topics_naming_an_article_the_question_does_not_are_dropped():
    topics = [{"topic": "a", "legal": "a", "acts": ["gdpr", "gdpr"], "query": 'GDPR Article 21 "direct marketing"'},
              {"topic": "b", "legal": "b", "acts": ["gdpr"], "query": "right to object direct marketing"}]
    assert clean(topics, "Can I send cold emails?") == [
        {"topic": "b", "legal": "b", "acts": ["gdpr"], "query": "right to object direct marketing"}]
    assert clean(topics[:1], "What does GDPR Article 21 say?")[0] == {
        "topic": "a", "legal": "a", "acts": ["gdpr"], "query": "GDPR Article 21 direct marketing"}



def test_outside_entries_that_name_a_corpus_act_are_found():
    assert names_an_act("nis2") and names_an_act("national law implementing NIS2") and names_an_act("Regulation 2016/679")
    assert not names_an_act("national rules on unsolicited marketing messages")


def test_trace_steps_are_recorded_only_with_a_trace():
    import time

    from regready import trace as tr
    tr.add(None, "rerank", "Reranking", time.perf_counter(), "nothing")
    trace: dict = {}
    chunks = [{"text": "GDPR, Article 21(2), Right to object\nWhere personal data are processed for direct marketing."}]
    tr.add(trace, "rerank", "Reranking", time.perf_counter(), "1 candidate",
           [{"title": "Best", "rows": tr.chunk_rows(chunks, [0], {0: 0.91234})}])
    [step] = trace["steps"]
    assert step["sections"][0]["rows"] == [{"label": "GDPR, Article 21(2), Right to object",
                                            "text": "Where personal data are processed for direct marketing.",
                                            "score": 0.9123}]
