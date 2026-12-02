"""Cleanup rules, tested on a minimal docling document."""

from docling_core.types.doc import BoundingBox, CoordOrigin, DocItemLabel, DoclingDocument, ProvenanceItem, Size

from regready.clean import clean


def doc(*texts):
    """A docling document with one body item per (label, text), on page 1."""
    document = DoclingDocument(name="test")
    for label, text in texts:
        prov = ProvenanceItem(page_no=1, bbox=BoundingBox(l=0, t=0, r=1, b=1), charspan=(0, len(text)))
        document.add_text(label=DocItemLabel(label), text=text, prov=prov)
    return document


def test_footnote_label_without_marker_is_body_text():
    # Docling labelled DORA Article 31(1), point (a), as a footnote.
    items, _ = clean(doc(("footnote", "(a) designate the ICT third-party service providers")))
    assert items[0]["label"] == "list_item"


def test_spaced_marker_is_a_footnote():
    items, _ = clean(doc(("text", "( 1 ) OJ C 233, 16.6.2022, p. 22.")))
    assert items[0]["label"] == "footnote"


def test_consolidation_markers_and_soft_hyphens_are_removed():
    items, _ = clean(doc(("text", "▼M1 dispropor\u00ad tionate")))
    assert items[0]["text"] == "disproportionate"



def test_corrigendum_end_marker_is_removed():
    items, _ = clean(doc(("text", "pursuant to Article 63. ◄ In the case of")))
    assert items[0]["text"] == "pursuant to Article 63. In the case of"


def laid_out(*rows):
    """A docling document with one body item per (label, text, page, top,
    bottom, marker), positioned from the top of an A4 page."""
    document = DoclingDocument(name="test")
    for page in {row[2] for row in rows}:
        document.add_page(page_no=page, size=Size(width=595, height=842))
    group = document.add_list_group()
    for label, text, page, top, bottom, marker in rows:
        bbox = BoundingBox(l=50, t=top, r=500, b=bottom, coord_origin=CoordOrigin.TOPLEFT)
        prov = ProvenanceItem(page_no=page, bbox=bbox, charspan=(0, len(text)))
        if label == "list_item":
            document.add_list_item(text=text, marker=marker, prov=prov, parent=group)
        else:
            document.add_text(label=DocItemLabel(label), text=text, prov=prov)
    return document


def test_second_line_of_a_footnote_joins_the_footnote():
    items, _ = clean(laid_out(("text", "( 1 ) Regulation (EC) No 765/2008 of the Council", 1, 766, 774, ""),
                              ("text", "of 9 July 2008 (OJ L 218, 13.8.2008, p. 30).", 1, 776, 784, "")))
    assert [(i["label"], i["text"]) for i in items] == [
        ("footnote", "( 1 ) Regulation (EC) No 765/2008 of the Council of 9 July 2008 (OJ L 218, 13.8.2008, p. 30).")]


def test_body_text_a_line_or_more_below_a_footnote_stays_body_text():
    items, _ = clean(laid_out(("text", "(*) Regulation (EU) 2024/1689 (OJ L, 2024/1689).", 1, 640, 650, ""),
                              ("text", "Article 103", 1, 670, 680, "")))
    assert [i["label"] for i in items] == ["footnote", "text"]


def test_lower_case_text_on_a_new_page_continues_the_sentence():
    items, _ = clean(laid_out(("text", "Financial entities shall", 1, 700, 710, ""),
                              ("text", "report the incident.", 2, 60, 70, "")))
    assert [i["text"] for i in items] == ["Financial entities shall report the incident."]


def test_an_item_with_its_own_marker_on_a_new_page_is_not_joined():
    items, _ = clean(laid_out(("list_item", "the subcontracting concerns critical functions; and", 1, 700, 710, "-"),
                              ("list_item", "the Lead Overseer deems that the risk is clear.", 2, 60, 70, "-")))
    assert [i["text"] for i in items] == ["the subcontracting concerns critical functions; and",
                                          "the Lead Overseer deems that the risk is clear."]
