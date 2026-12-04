"""Step zero: work out what a question asks about before searching.

A question can carry words that are context, not topic. In "I work in AI
consulting. What should I be worried about if I send cold emails?", "AI"
pulls retrieval to the AI Act, while the question is about direct
marketing under the GDPR. The router asks the local LLM, with a short
catalog of the five acts, for the topics the question asks about. For each
topic it writes:

  topic   the topic in plain words
  legal   the legal concept it falls under, in the words of the acts
  acts    the acts that may cover it, possibly none
  query   a search query in the words of the acts

It also lists, as outside, other law the question likely depends on that
is not in the catalog, as areas of law in plain words, such as "national
rules on unsolicited marketing messages". This comes from the model's own
knowledge, so it is only a hint. The model is told not to name specific
laws, which it may get wrong or out of date. Entries that name an act in
the catalog are dropped. The answer step says that the provisions do not
cover these parts, and never what that law contains (see generate.py). A
topic with no act is added to it.

The catalog holds each act's subject matter and scope (the catalog notes
for the start of its Articles 1 and 2) and its chapter titles (see catalog.py).

Retrieval places the best chunks of each topic with an act near the top
(see retrieve.build).

NotesIndex searches the catalog notes by embedding, so a topic in everyday
words, such as "sending marketing emails", finds the provision whose note
describes it.

Uses the LLM server, with thinking off and temperature 0.
"""

import json
from pathlib import Path

import numpy as np
from openai import OpenAI

from regready.corpus import ACTS, NAME_BY_KEY
from regready.embed import SERVER as EMBED_SERVER, embed, server_model, sha256
from regready.rewrite import keep

SERVER = "http://127.0.0.1:8083"
CATALOG_DIR = Path("data/catalog")
MAX_TOPICS = 3

PROMPT = """You prepare a search over five EU acts. The catalog below says what each act covers.

List the topics the user's question asks about: each distinct activity, product feature, event or obligation the user wants rules for. Facts about the user, such as their job, sector, country or product, are context. Keep them in mind when choosing acts, but they are a topic only if the user asks about rules for them. Most questions have one topic.

For each topic write:
- topic: the topic in plain words.
- legal: the legal concept the topic falls under, in the words the acts use.
- acts: the keys of the acts that may cover it. Use [] if no act in the catalog covers it.
- query: a short search query in the words the acts use. Keep any article, annex or recital number the user gives, but never add one.

Then list as outside any other area of law the answer likely depends on that is not in the catalog. Describe each in a few plain words, such as "national rules on unsolicited marketing messages" or "national law implementing a directive". Do not name specific laws, and do not list the acts in the catalog. Use [] if there is none.

Catalog:
{catalog}"""


def schema(keys: list[str]) -> dict:
    topic = {"type": "object",
             "properties": {"topic": {"type": "string", "minLength": 1}, "legal": {"type": "string", "minLength": 1},
                            "acts": {"type": "array", "items": {"enum": keys}}, "query": {"type": "string", "minLength": 1}},
             "required": ["topic", "legal", "acts", "query"]}
    return {"type": "object",
            "properties": {"topics": {"type": "array", "items": topic, "minItems": 1, "maxItems": MAX_TOPICS},
                           "outside": {"type": "array", "items": {"type": "string", "minLength": 1, "maxLength": 120},
                                       "maxItems": MAX_TOPICS}},
            "required": ["topics", "outside"]}


def catalog_text(notes: list[dict], chapters: dict[str, dict[str, str]]) -> str:
    """Each act's key and name, what its Articles 1 and 2 cover, and its
    chapter titles."""
    lines = []
    for act in ACTS:
        # The first note of each: a long Article 2 may be split into notes
        # on its definitions.
        firsts: dict[str, str] = {}
        for n in notes:
            if n["act"] == act.key and n["unit"] == "article" and n["number"] in ("1", "2"):
                firsts.setdefault(n["number"], n["about"])
        about = " ".join(firsts.values())
        titles = "; ".join(f"{number} {title}" for number, title in chapters[act.key].items())
        lines += [f"{act.key}: {act.name} ({act.number}). {about}", f"  Chapters: {titles}"]
    return "\n".join(lines)


def load_catalog(directory: Path = CATALOG_DIR) -> tuple[list[dict], dict]:
    notes = [json.loads(line) for line in open(directory / "notes.jsonl")]
    return notes, json.loads((directory / "meta.json").read_text())


def clean(topics: list[dict], question: str) -> list[dict]:
    """Topics whose query names no unit the question does not name (see
    rewrite.keep), each act listed once."""
    kept = []
    for t in topics:
        if keep([t["query"]], question):
            kept.append({**t, "query": t["query"].replace('"', ""), "acts": list(dict.fromkeys(t["acts"]))})
    return kept


def names_an_act(text: str) -> bool:
    """Whether the text names one of the five acts, by key, name or number."""
    lowered = text.lower()
    return any(term.lower() in lowered for act in ACTS for term in (act.key, act.name, act.number))


class Router:
    def __init__(self, server: str = SERVER, directory: Path = CATALOG_DIR):
        self.client = OpenAI(base_url=f"{server}/v1", api_key="local")
        self.model = server_model(server)
        notes, meta = load_catalog(directory)
        self.prompt = PROMPT.format(catalog=catalog_text(notes, meta["chapters"]))
        self.schema = schema(list(NAME_BY_KEY))

    def __call__(self, question: str) -> dict:
        """{"topics": [...], "outside": [...]}. Topics with no act are
        moved to outside."""
        response = self.client.chat.completions.create(
            model="local",
            messages=[{"role": "system", "content": self.prompt}, {"role": "user", "content": question}],
            response_format={"type": "json_schema", "json_schema": {"name": "topics", "schema": self.schema}},
            temperature=0, max_tokens=600,
            extra_body={"chat_template_kwargs": {"enable_thinking": False}},
        )
        content = response.choices[0].message.content
        if content is None:
            raise RuntimeError("The LLM returned no topics.")
        result = json.loads(content)
        topics = clean(result["topics"], question)
        outside = [*(o for o in result["outside"] if not names_an_act(o)),
                   *(t["topic"] for t in topics if not t["acts"])]
        return {"topics": [t for t in topics if t["acts"]], "outside": list(dict.fromkeys(outside))}


class NotesIndex:
    """Catalog notes, searched by cosine similarity of their embeddings."""

    def __init__(self, directory: Path = CATALOG_DIR, server: str = EMBED_SERVER):
        self.meta = json.loads((directory / "vectors.json").read_text())
        if self.meta["notes_sha256"] != sha256(directory / "notes.jsonl"):
            raise ValueError(f"{directory} vectors were built from other notes: run catalog --embed again")
        running = server_model(server)
        if any(running[k] != self.meta["model"][k] for k in ("repo", "revision", "file")):
            raise ValueError(f"server runs {running['file']}, but the note vectors come from {self.meta['model']['file']}")
        self.notes, _ = load_catalog(directory)
        self.vectors = np.load(directory / "vectors.npy")
        self.server = server

    def search(self, query: str, depth: int, acts: set[str]) -> list[dict]:
        """The notes most similar to the query, best first, from the given
        acts only."""
        [q] = embed([self.meta["query_prompt"].format(query=query)], self.server)
        order = np.argsort(-(self.vectors @ q))
        return [self.notes[i] for i in order if self.notes[i]["act"] in acts][:depth]
