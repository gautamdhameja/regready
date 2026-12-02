"""HTTP API for the chat front end in web/.

POST /api/ask with {"question": "..."} runs classic RAG, as in
generate.py: retrieve once, then answer. Each question is answered on its
own; earlier questions in the chat are not sent to the model.

Response:

  abstain, short_answer, answer   the model's answer, as in generate.py.
                                  answer cites provisions as [n].
  sources                         the context pieces, numbered from 1 as
                                  the model saw them: n, label (such as
                                  "GDPR, Article 33(1), Notification of a
                                  personal data breach ..."), text, url (the
                                  article, annex or recital on EUR-Lex) and
                                  cited (whether the answer cites it)
  seconds                         time to retrieve and answer

The embedding, reranker and LLM servers must be running (see README.md).

Run: uv run uvicorn regready.api:app --port 8000
"""

import json
import time

from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel

from regready.corpus import ACTS, eurlex_url
from regready.generate import (GROUPS, LINKS, LOOKUP, PARENT, RERANK, RETRIEVER, REWRITE, SERVER, answer, cited,
                               context)
from regready.retrieve import CHUNKS, Units, build
from regready.score import load_units

chunks = [json.loads(line) for line in open(CHUNKS)]
find, _, _ = build(RETRIEVER, RERANK, chunks, REWRITE, LOOKUP, LINKS, PARENT, GROUPS)
units = Units(load_units([act.key for act in ACTS]))
client = OpenAI(base_url=f"{SERVER}/v1", api_key="local")

app = FastAPI(title="regready")


class Question(BaseModel):
    question: str


def source(n: int, piece: dict, cited_cites: set[str]) -> dict:
    header, _, text = piece["text"].partition("\n")
    act, unit, number = piece["cite"].split(":")[:3]
    return {"n": n, "label": header, "text": text, "url": eurlex_url(act, unit, number),
            "cited": piece["cite"] in cited_cites}


@app.post("/api/ask")
def ask(q: Question) -> dict:
    started = time.perf_counter()
    pieces = context(q.question, find, chunks, units)
    result = answer(client, q.question, pieces, thinking=False)
    cited_cites = {p["cite"] for p in cited(result["answer"], pieces)[0]}
    return {"abstain": result["abstain"], "short_answer": result["short_answer"], "answer": result["answer"],
            "sources": [source(n, p, cited_cites) for n, p in enumerate(pieces, start=1)],
            "seconds": round(time.perf_counter() - started, 1)}
