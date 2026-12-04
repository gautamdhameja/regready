"""A record of each pipeline step for one question, for the activity panel.

A trace is a dict. Each step appends one entry to trace["steps"]:

  name      a short key, such as "rerank"
  title     a heading, such as "Reranking"
  seconds   time the step took
  summary   one line, such as "41 candidates, top 20 shown"
  sections  what the step saw or produced, each one of:
              {"title", "rows": [{"label", "score"?, "note"?, "text"?}]}
              {"title", "text"}     long text, such as a prompt
              {"title", "fields": {name: value}}

Every function here accepts trace=None and then does nothing, so code that
needs no trace, such as the eval runs, pays nothing for it.
"""

import time

SHOWN = 20  # rows shown per ranked list


def add(trace: dict | None, name: str, title: str, started: float, summary: str,
        sections: list[dict] | None = None) -> None:
    """Append a step that started at started (time.perf_counter())."""
    if trace is None:
        return
    trace.setdefault("steps", []).append({"name": name, "title": title,
                                          "seconds": round(time.perf_counter() - started, 2),
                                          "summary": summary, "sections": sections or []})


def header(text: str) -> str:
    """The first line of a chunk or piece: its act, unit and title."""
    return text.partition("\n")[0]


def chunk_rows(chunks: list[dict], ids: list[int], scores: dict[int, float] | None = None,
               limit: int = SHOWN) -> list[dict]:
    """Rows for ranked chunks: label, reranker score if known, and text."""
    rows = []
    for i in ids[:limit]:
        row: dict = {"label": header(chunks[i]["text"]), "text": chunks[i]["text"].partition("\n")[2]}
        if scores is not None and i in scores:
            row["score"] = round(scores[i], 4)
        rows.append(row)
    return rows


def plural(n: int, word: str) -> str:
    return f"{n} {word}" if n == 1 else f"{n} {word}s"
