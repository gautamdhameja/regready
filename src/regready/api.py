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
  trace                           each pipeline step, in order, for the
                                  activity panel (see trace.py)

Each question writes trace lines to the log: the question and mode, the
topics the router found (see route.py), what retrieval found, what the model looked up, and the answer's citations,
time and token counts.

The embedding, reranker and LLM servers must be running (see README.md).

Run: uv run uvicorn regready.api:app --port 8000
"""

import json
import logging
import sys
import time
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from typing import Annotated, Literal

from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel, StringConstraints

from regready.corpus import ACTS, NAME_BY_KEY, eurlex_url
from regready.generate import (GROUPS, LEVEL, LINKS, LOOKUP, PARENT, RERANK, RETRIEVER, REWRITE, ROUTE, SERVER,
                               Tools, answer, cited, context)
from regready.retrieve import CHUNKS, Units, build, expand
from regready.score import load_units
from regready import trace as tr
from regready.sheet import provision

# Trace lines for each question, on stderr next to uvicorn's own lines.
log = logging.getLogger("regready.api")
log.setLevel(logging.INFO)
log.propagate = False
if not log.handlers:
    _handler = logging.StreamHandler(sys.stderr)
    _handler.setFormatter(logging.Formatter("%(asctime)s  %(message)s", datefmt="%H:%M:%S"))
    log.addHandler(_handler)

# Filled at startup, so importing this module needs no data or servers.
state: dict = {}


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None]:
    chunks = [json.loads(line) for line in open(CHUNKS)]
    find, _, _ = build(RETRIEVER, RERANK, chunks, REWRITE, LOOKUP, LINKS, PARENT, GROUPS, ROUTE)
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


def short(text: str, length: int = 80) -> str:
    """Text on one line, cut to length."""
    text = " ".join(text.split())
    return text if len(text) <= length else text[: length - 1] + "…"


def names(cites: list[str]) -> str:
    return "; ".join(provision(cite) for cite in cites) or "none"


@app.post("/api/ask")
def ask(q: Question) -> dict:
    started = time.perf_counter()
    log.info("Question (%s): %s", q.mode, short(q.question))
    trace: dict = {}
    pieces = context(q.question, state["find"], state["chunks"], state["units"], trace=trace)
    retrieved = len(pieces)
    if "route" in trace:
        log.info("  Topics: %s", "; ".join(f"{t['query']} ({', '.join(NAME_BY_KEY[a] for a in t['acts'])})"
                                           for t in trace["route"]["topics"]) or "none")
        if trace["route"]["outside"]:
            log.info("  Outside the corpus: %s", "; ".join(trace["route"]["outside"]))
    log.info("  Retrieved %d %s, %d words, in %.1f s", retrieved, "provision" if retrieved == 1 else "provisions",
             sum(p["words"] for p in pieces), time.perf_counter() - started)
    tools = state["tools"] if q.mode == "hybrid" else None
    try:
        result = answer(state["client"], q.question, pieces, thinking=False, tools=tools, trace=trace)
    except Exception:
        log.exception("  Failed after %.1f s", time.perf_counter() - started)
        raise
    if tools is not None:
        log.info("  Looked up: %s", names(result.get("fetched", [])))
    sources, invalid = cited(result, pieces)
    tr.add(trace, "citations", "Citations", time.perf_counter(),
           f"{tr.plural(len(sources), 'provision')} cited" + (", abstained" if result["abstain"] else ""),
           [{"title": "Cited", "rows": [{"label": tr.header(p["text"])} for p in sources]},
            *([{"title": "Numbers that match no provision", "rows": [{"label": f"[{n}]"} for n in invalid]}]
              if invalid else [])])
    log.info("  Answered in %.1f s%s. Cites: %s", result["seconds"], ", abstained" if result["abstain"] else "",
             names([p["cite"] for p in sources]))
    if invalid:
        log.info("  Citation numbers that match no provision: %s", ", ".join(map(str, invalid)))
    log.info("  Tokens: %d in, %d out. Total %.1f s", result["prompt_tokens"], result["completion_tokens"],
             time.perf_counter() - started)
    return {**reply(result, pieces, time.perf_counter() - started, retrieved, q.mode),
            "trace": trace.get("steps", [])}
