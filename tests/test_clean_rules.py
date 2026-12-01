"""Cleanup rules, tested on a minimal docling document."""

from docling_core.types.doc import BoundingBox, DocItemLabel, DoclingDocument, ProvenanceItem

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
