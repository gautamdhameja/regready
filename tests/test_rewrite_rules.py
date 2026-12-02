"""Query rewriting and named lookup rules, tested without the LLM server."""

from regready.retrieve import named_units
from regready.rewrite import keep


def test_queries_naming_an_identifier_the_question_does_not_are_dropped():
    queries = ["Data Act Article 12 portability", "Data Act switching charges", "Article 29 switching"]
    assert keep(queries, "Can our provider charge us under Article 29?") == ["Data Act switching charges",
                                                                              "Article 29 switching"]


def test_quotes_are_removed():
    assert keep(['"related service" connected product'], "What is a related service?") == [
        "related service connected product"]


def test_named_units_need_exactly_one_act():
    assert named_units("What does Article 21 of NIS2 require?") == ["nis2:article:21:::"]
    assert named_units("What does Annex III of the AI Act cover?") == ["ai_act:annex:III:::"]
    assert named_units("Article 5 of Regulation (EU) 2016/679") == ["gdpr:article:5:::"]
    assert named_units("Does GDPR Article 15 apply under the Data Act?") == []
    assert named_units("What does Article 22 say?") == []


def test_units_are_compared_by_kind_and_number():
    assert keep(["Article 29 switching charges"], "Under Article 29(1) of the Data Act, can they charge?") == [
        "Article 29 switching charges"]
    assert keep(["Article 30 charges"], "Under Article 29(1) of the Data Act, can they charge?") == []
