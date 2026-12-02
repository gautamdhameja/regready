"""HTTP API for the chat front end in web/.

POST /api/ask with {"question": "...", "mode": "classic"} answers a question
of 1 to 2,000 characters as generate.py does. mode is "classic" (the
default: retrieve once, then answer) or "hybrid" (retrieve, then let the
model search for or fetch provisions it is missing, then answer; about four
times slower). Each question is answered on its own; earlier questions in
the chat are not sent to the model.

Response:

  abstain, short_answer, answer   the model's answer, as in generate.py.
                                  Both answers cite provisions as [n].
  sources                         the context pieces, numbered from 1 as
                                  the model saw them: n, label (such as
                                  "GDPR, Article 33(1), Notification of a
                                  personal data breach ..."), text, url (the
                                  article, annex or recital on EUR-Lex) and
                                  cited (whether either answer cites it)
                                  and looked_up (whether the model found
                                  it with a tool, in hybrid mode)
  mode                            the mode that answered
  seconds                         time to retrieve and answer

The embedding, reranker and LLM servers must be running (see README.md).

Run: uv run uvicorn regready.api:app --port 8000
"""

import json
import time
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import Annotated, Literal

from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel, StringConstraints

from regready.corpus import ACTS, eurlex_url
from regready.generate import (GROUPS, LEVEL, LINKS, LOOKUP, PARENT, RERANK, RETRIEVER, REWRITE, SERVER, Tools,
                               answer, cited, context)
from regready.retrieve import CHUNKS, Units, build, expand
from regready.score import load_units

# Filled at startup, so importing this module needs no data or servers.
state: dict = {}


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None]:
    chunks = [json.loads(line) for line in open(CHUNKS)]
    find, _, _ = build(RETRIEVER, RERANK, chunks, REWRITE, LOOKUP, LINKS, PARENT, GROUPS)
    units = Units(load_units([act.key for act in ACTS]))
    state.update(chunks=chunks, find=find, units=units, client=OpenAI(base_url=f"{SERVER}/v1", api_key="local"),
                 tools=Tools(units, lambda query: expand([chunks[i] for i in find(query)], LEVEL, units)))
    yield


app = FastAPI(title="regready", lifespan=lifespan)


class Question(BaseModel):
    # Long enough for any real question, short enough to fit the LLM context.
    question: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)]
    mode: Literal["classic", "hybrid"] = "classic"


def source(n: int, piece: dict, cited_cites: set[str], looked_up: bool) -> dict:
    header, _, text = piece["text"].partition("\n")
    act, unit, number = piece["cite"].split(":")[:3]
    return {"n": n, "label": header, "text": text, "url": eurlex_url(act, unit, number),
            "cited": piece["cite"] in cited_cites, "looked_up": looked_up}


def reply(result: dict, pieces: list[dict], seconds: float, retrieved: int | None = None,
          mode: str = "classic") -> dict:
    """The response body for one answer. Pieces after the first retrieved
    were looked up by the model's tools."""
    retrieved = len(pieces) if retrieved is None else retrieved
    cited_cites = {p["cite"] for p in cited(result, pieces)[0]}
    return {"abstain": result["abstain"], "short_answer": result["short_answer"], "answer": result["answer"],
            "sources": [source(n, p, cited_cites, n > retrieved) for n, p in enumerate(pieces, start=1)],
            "mode": mode, "seconds": round(seconds, 1)}


@app.post("/api/ask")
def ask(q: Question) -> dict:
    started = time.perf_counter()
    pieces = context(q.question, state["find"], state["chunks"], state["units"])
    retrieved = len(pieces)
    tools = state["tools"] if q.mode == "hybrid" else None
    result = answer(state["client"], q.question, pieces, thinking=False, tools=tools)
    return reply(result, pieces, time.perf_counter() - started, retrieved, q.mode)
