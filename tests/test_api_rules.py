"""Source links for the chat API, tested without the data or model servers."""

from regready.corpus import eurlex_url


def test_links_point_to_the_unit_anchor_in_the_indexed_text():
    assert eurlex_url("gdpr", "article", "33").endswith("CELEX:02016R0679-20160504#art_33")
    assert eurlex_url("ai_act", "annex", "III").endswith("CELEX:02024R1689-20260727#anx_III")
    assert eurlex_url("data_act", "recital", "99").endswith("CELEX:32023R2854#rct_99")
