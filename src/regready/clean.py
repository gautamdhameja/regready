"""Clean docling JSON into a flat list of items in reading order.

Input:  data/extracted/<name>.json (see extract.py)
Output: data/cleaned/<name>.jsonl, one item per line

Each item is a dict with these keys:
  label   docling label, such as "section_header", "list_item", "text",
          "footnote", or "table"
  text    cleaned text
  marker  list marker that docling split off the text, such as "1.", or ""
  page    page number in the PDF

Cleaning steps:
  1. Walk the document tree in reading order. Skip page headers, footers
     and stray page stamps.
  2. Remove consolidation markers (▼B, ▼M1, ►C1 ... ◄), soft hyphens and
     rule lines. Decide footnotes by their marker, not docling's label.
  3. Join the second line of a footnote, when docling splits it off, onto
     the footnote.
  4. Join an item that continues a sentence across a page break onto the
     item before it, unless it has its own list marker.

Run: uv run python -m regready.clean
"""

import json
import re
from pathlib import Path

from docling_core.types.doc import ContentLayer, DoclingDocument, TableItem, TextItem

IN_DIR = Path("data/extracted")
OUT_DIR = Path("data/cleaned")

# Consolidated EUR-Lex texts mark the origin of each passage: ▼B for the
# original act, ▼M1 for the first amendment, ▼C1 for the first corrigendum.
# A corrected passage inside a sentence is wrapped as ►C1 ... ◄.
MARKER = re.compile(r"[▼►][A-Z]\d*|◄")

# Page stamps that docling correctly moves out of the body. Anything else
# outside the body may be real content, so it is reported.
PAGE_STAMP = re.compile(
    r"^\d{5}[RL]\d{4} - EN - "  # consolidated: 02024R1689 - EN - 27.07.2026 - ...
    r"|Official Journal of the European Union"
    r"|^(EN )?(EN|L \d+/\d+|\d{1,2}\.\d{1,2}\.\d{4}|L series|\d+/\d+)$"  # EN 27.12.2022
    r"|^OJ L, \d{1,2}\.\d{1,2}\.\d{4}$"  # Data Act: OJ L, 22.12.2023
    r"|^ELI: "
)

# Some page stamps stay in the body as separate items, such as "EN" or
# "27.12.2022". Only exact matches are dropped, so real text is never lost.
BODY_STAMP = re.compile(r"^(EN )?(EN|L \d+/\d+|\d{1,2}\.\d{1,2}\.\d{4})$")

# Footnotes use a spaced marker, "( 1 )", or "(*)" in amending articles.
# Points never have spaces inside the brackets, so the rule is safe.
FOOTNOTE = re.compile(r"^\(\s+\d+\s+\)|^\(\*\)")

# Amending articles separate quoted text from its footnotes with a rule line.
SEPARATOR = re.compile(r"^_{3,}$")

# A footnote that wraps onto a second line can come out as a separate item
# without a marker. It starts less than half a line, in points, below the
# footnote. Body text after a footnote starts at least a full line below.
FOOTNOTE_LINE_GAP = 6


def walk(doc: DoclingDocument):
    """Yield text and table items in reading order, in every content layer,
    so that items outside the body can be checked."""
    for item, _ in doc.iterate_items(included_content_layers=set(ContentLayer), traverse_pictures=True):
        if isinstance(item, (TextItem, TableItem)):
            yield item


def table_text(table: TableItem) -> str:
    return "\n".join(" | ".join(clean_text(cell.text) for cell in row) for row in table.data.grid)


def clean_text(text: str) -> str:
    text = MARKER.sub("", text)
    # A soft hyphen marks a word split at a line end: "dispropor\u00ad tionate".
    text = re.sub(r"\u00ad\s*", "", text)
    return re.sub(r"\s+", " ", text).strip()


def clean(doc: DoclingDocument) -> tuple[list[dict], list[dict]]:
    """Return the cleaned items and the skipped items that need review."""
    items, review = [], []
    footnote_bottom = None  # bottom of the last item when it is a footnote, from the page top
    for node in walk(doc):
        page = node.prov[0].page_no if node.prov else None
        label = node.label.value
        size = doc.pages[page].size if page in doc.pages else None
        box = node.prov[0].bbox.to_top_left_origin(size.height) if size else None

        if node.content_layer != ContentLayer.BODY:
            text = getattr(node, "text", "")
            if not PAGE_STAMP.search(text):
                review.append({"label": label, "text": text, "page": page})
            continue

        text = table_text(node) if isinstance(node, TableItem) else clean_text(node.text)
        if not text or BODY_STAMP.match(text) or SEPARATOR.match(text):
            continue  # a consolidation marker, page stamp or rule line only

        item = {"label": label, "text": text, "marker": getattr(node, "marker", None) or "", "page": page}

        # A footnote always starts with its marker. Docling misses some
        # footnotes, and once labelled DORA Article 31(1), point (a), as a
        # footnote. The marker decides, not docling's label.
        if FOOTNOTE.match(f"{item['marker']} {text}".strip()):
            item["label"] = "footnote"
        elif item["label"] == "footnote":
            item["label"] = "list_item"

        # The second line of the footnote just before, on the same page.
        if (
            footnote_bottom is not None
            and box
            and items[-1]["page"] == page
            and item["label"] == "text"
            and not item["marker"]
            and 0 <= box.t - footnote_bottom < FOOTNOTE_LINE_GAP
        ):
            items[-1]["text"] += " " + text
            footnote_bottom = box.b
            continue
        footnote_bottom = box.b if item["label"] == "footnote" and box else None

        # A body item that starts in lower case on a new page continues the
        # sentence from the previous page. Footnotes sit between the two parts.
        # An item with its own list marker starts a new item.
        previous = next((i for i in reversed(items) if i["label"] != "footnote"), None)
        if (
            previous
            and text[0].islower()
            and item["label"] in ("text", "list_item")
            and not item["marker"]
            and previous["page"] != page
        ):
            previous["text"] += " " + text
            continue

        items.append(item)
    return items, review


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for path in sorted(IN_DIR.glob("*.json")):
        if path.name.endswith(".meta.json"):
            continue
        items, review = clean(DoclingDocument.load_from_json(path))
        with open(OUT_DIR / f"{path.stem}.jsonl", "w") as f:
            for item in items:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")
        print(f"{path.stem}: {len(items)} items, {len(review)} to review")
        for r in review:
            print(f"  review p.{r['page']} [{r['label']}] {r['text'][:80]}")


if __name__ == "__main__":
    main()
