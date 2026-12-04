"""Write a catalog of what each article and annex covers, in plain words.

Users describe what they do ("send cold emails"), and the acts use legal
terms ("processing for direct marketing purposes", GDPR Article 21(2)).
Titles do not bridge this: Article 21 is titled "Right to object". At
indexing time, the local LLM reads each article and annex and writes:

  about       one plain sentence on what the provision covers
  situations  3 to 6 everyday situations, in the words of product,
              engineering and business staff, in which someone would need it

The model reads only the provision's text and is told to use nothing else.
The notes are still the model's words, not the law: they help find
provisions and are never shown as the law or used as context for answers.
Each note keeps its cite, and the file records the model that wrote it.

A provision over WINDOW_WORDS words, such as a definitions article, is
split at block boundaries into windows of about that size, each with its own
note. One note for all of GDPR Article 4 named only "profiling", one of 26
definitions. Each note lists the paragraph cites its window covers.

Recitals are left out: they explain the articles and add no obligations.

Output: data/catalog/notes.jsonl, one line per article, annex or window, and
data/catalog/meta.json (model, chunks hash, date, chapter titles).

With --embed, embeds each note (see note_text) with the embedding server
into data/catalog/vectors.npy and vectors.json (model, notes hash). The
router searches them to find provisions for a topic (see route.py).

Uses the LLM server (see generate.py), with thinking off and temperature 0.

Run: uv run python -m regready.catalog
     uv run python -m regready.catalog --embed
A run that stopped resumes where it stopped. Delete notes.jsonl to start over.
"""

import argparse
import json
import re
import time
from datetime import date
from pathlib import Path

import numpy as np
from openai import OpenAI

from regready.chunk import label, parents
from regready.corpus import ACTS, NAME_BY_KEY
from regready.embed import CHUNKS, SERVER as EMBED_SERVER, embed, query_prompt, server_model, sha256
from regready.parse import LOCATION
from regready.retrieve import Units, marked
from regready.score import load_units

SERVER = "http://127.0.0.1:8083"
OUT_DIR = Path("data/catalog")
CLEANED_DIR = Path("data/cleaned")
WINDOW_WORDS = 600  # longest text one note describes
CHAPTER = re.compile(r"^CHAPTER ([IVXLC]+)(?: (.+))?$")

PROMPT = """You describe one provision of an EU act for people who do not know legal terms: product managers, engineers and business staff.

Write:
- about: one plain sentence on what the provision covers and who it applies to.
- situations: 3 to 6 short situations, in the words such a person would use, in which they would need this provision. Name concrete activities.

If the text defines terms, about must name every term it defines.

Use only what the text says. Every situation must be one the text itself covers; do not stretch a general term to other activities. Do not add rules, numbers or other provisions from your own knowledge. If the text is only part of a provision, describe only that part."""

SCHEMA: dict[str, object] = {
    "type": "object",
    "properties": {
        "about": {"type": "string", "minLength": 1, "maxLength": 500},
        "situations": {"type": "array", "items": {"type": "string", "minLength": 1, "maxLength": 200},
                       "minItems": 3, "maxItems": 6},
    },
    "required": ["about", "situations"],
}


def provisions(blocks: list[dict]) -> list[dict]:
    """Every article and annex, in document order, with its act, number,
    title and chapter."""
    seen: dict[str, dict] = {}
    for b in blocks:
        if b["unit"] in ("article", "annex"):
            cite = f"{b['act']}:{b['unit']}:{b['number']}:::"
            seen.setdefault(cite, {"cite": cite, "act": b["act"], "unit": b["unit"], "number": b["number"],
                                   "title": b["title"], "chapter": b["chapter"] if b["unit"] == "article" else None})
    return list(seen.values())


def chapter_titles(lines: list[dict]) -> dict[str, str]:
    """Chapter numbers and titles from a cleaned document. The title follows
    "CHAPTER X" on the same line or on the next."""
    titles = {}
    for line, following in zip(lines, lines[1:]):
        m = CHAPTER.match(line["text"].strip())
        if m and m.group(1) not in titles:
            titles[m.group(1)] = (m.group(2) or following["text"]).strip().capitalize()
    return titles


def windows(blocks: list[dict], size: int = WINDOW_WORDS) -> list[list[dict]]:
    """Blocks in consecutive groups of about size words. A group ends before
    the block that would take it over size, so a single long block is a
    group of its own."""
    groups: list[list[dict]] = [[]]
    words = 0
    for b in blocks:
        n = len(b["text"].split())
        if groups[-1] and words + n > size:
            groups.append([])
            words = 0
        groups[-1].append(b)
        words += n
    return groups


def window_text(item: dict, blocks: list[dict]) -> str:
    """The provision's header, then the window's blocks with their paragraph
    and point markers."""
    location = dict(zip(LOCATION, (value or None for value in item["cite"].split(":"))))
    header = ", ".join(p for p in (NAME_BY_KEY[item["act"]], label(location), item["title"]) if p)
    return "\n".join([header, *marked(blocks, location)])


class Writer:
    def __init__(self, server: str = SERVER):
        self.client = OpenAI(base_url=f"{server}/v1", api_key="local")
        self.model = server_model(server)

    def __call__(self, text: str) -> dict:
        response = self.client.chat.completions.create(
            model="local",
            messages=[{"role": "system", "content": PROMPT}, {"role": "user", "content": text}],
            response_format={"type": "json_schema", "json_schema": {"name": "note", "schema": SCHEMA}},
            temperature=0, max_tokens=1000,
            extra_body={"chat_template_kwargs": {"enable_thinking": False}},
        )
        content = response.choices[0].message.content
        if content is None:
            raise RuntimeError("The LLM returned no note.")
        return json.loads(content)


def note_text(note: dict) -> str:
    """What is embedded for a note: the provision's name and title, then
    the note."""
    name = f"{NAME_BY_KEY[note['act']]} {note['unit'].capitalize()} {note['number']}, {note['title']}"
    return f"{name}. {note['about']} " + " ".join(note["situations"])


def embed_notes() -> None:
    path = OUT_DIR / "notes.jsonl"
    notes = [json.loads(line) for line in open(path)]
    model = server_model(EMBED_SERVER)
    np.save(OUT_DIR / "vectors.npy", embed([note_text(n) for n in notes]))
    meta = {"model": model, "query_prompt": query_prompt(model), "notes_sha256": sha256(path), "count": len(notes)}
    (OUT_DIR / "vectors.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(f"Embedded {len(notes)} notes")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--embed", action="store_true", help="embed the notes instead of writing them")
    if parser.parse_args().embed:
        embed_notes()
        return
    blocks = load_units([act.key for act in ACTS])
    units = Units(blocks)
    writer = Writer()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    items = provisions(blocks)
    path = OUT_DIR / "notes.jsonl"
    # A run that stopped is resumed: windows already written are skipped.
    done = {(n["act"], n["start"]) for n in map(json.loads, open(path))} if path.exists() else set()
    with open(path, "a") as out:
        for n, item in enumerate(items, start=1):
            for group in windows(units.blocks[item["cite"]]):
                covers = list(dict.fromkeys(parents(b)["paragraph"] for b in group))
                if (item["act"], group[0]["seq"]) in done:
                    continue
                note = writer(window_text(item, group))
                out.write(json.dumps({**item, "start": group[0]["seq"], "covers": covers, **note}) + "\n")
                out.flush()
            if n % 25 == 0:
                print(f"{n} of {len(items)} in {time.perf_counter() - started:.0f} s", flush=True)
    chapters = {act.key: chapter_titles([json.loads(line) for line in open(CLEANED_DIR / f"{act.stem}.jsonl")])
                for act in ACTS}
    meta = {"model": writer.model, "prompt": PROMPT, "temperature": 0, "chunks_sha256": sha256(CHUNKS),
            "date": date.today().isoformat(), "chapters": chapters,
            "acts": {key: name for key, name in NAME_BY_KEY.items()}}
    (OUT_DIR / "meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    print(f"Wrote {len(items)} notes in {time.perf_counter() - started:.0f} s")


if __name__ == "__main__":
    main()
