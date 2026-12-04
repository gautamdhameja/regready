"""Answer eval questions with a local LLM, grounded in retrieved provisions.

Classic RAG: retrieve once, then answer. For each question:

  1. Retrieve chunks (hybrid search with rewritten queries, reference
     links and named lookup, candidates reranked as their paragraphs
     together with the provisions they cite; see retrieve.py), expand
     them to paragraphs and cut them to the word budget.
  2. Number the paragraphs and give them to the LLM with the question.
  3. The LLM answers in JSON: whether it abstains, a short answer and a full
     answer. The full answer cites each statement with a source number in
     square brackets, such as [2].
  4. The source numbers are mapped back to legal units, so citations can be
     checked against gold.

Hybrid mode (--fetch): before answering, the model may call two tools.
search_provisions runs the same retrieval and returns new pieces only.
fetch_provision returns one provision by its number; a unit too long to
fetch returns an outline of its paragraphs. New pieces get the next source
numbers. See eval/experiments.md for how the mode was tested.

Run: uv run python -m regready.generate
     uv run python -m regready.generate --thinking
     uv run python -m regready.generate --fetch
     uv run python -m regready.generate --temperature 0.7 --tag run1
     uv run python -m regready.generate --questions eval/held_out.toml --tag held-out

--temperature replaces the default answer temperature. --tag is added
to the run name, so repeated runs on one day do not overwrite each other.
"""

import argparse
import json
import re
import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from openai import OpenAI, omit
from openai.types.chat import ChatCompletion

from regready import trace as tr
from regready.corpus import ACTS
from regready.embed import server_model
from regready.parse import LOCATION, make_cite
from regready.retrieve import CHUNKS, Find, Units, build, expand
from regready.rewrite import SERVER
from regready.score import (QUESTIONS, load_questions, load_units, summarize_answers, score_answer, within_budget,
                            write_answers)

RETRIEVER, RERANK, REWRITE, LOOKUP, LINKS, PARENT, GROUPS, ROUTE = "hybrid", 20, True, True, 5, True, True, True
LEVEL, BUDGET = "paragraph", 3000

SYSTEM = """You answer questions about EU digital regulations: the AI Act, GDPR, DORA, NIS2 and the Data Act.

Use only the numbered provisions the user gives you. Do not use any other knowledge, even if you are sure of it.

Rules:
- Cite every statement in the full answer with the number of the provision it comes from, in square brackets, such as [2]. Cite only provisions that support the statement.
- Use a provision only if it applies to the situation in the question. Some provisions you are given will not apply. Leave them out.
- When you name an article, paragraph or point, copy its number or letter exactly as the provision shows it, such as Article 5(1), point (f).
- Keep every condition and exception that matters, such as "where feasible", "unless" or "at the latest".
- When a provision lists items, such as required measures, give the whole list.
- When more than one act could apply, say which one applies and cite the provision that decides it.
- NIS2 is a directive. When you state a NIS2 obligation, say that it applies through national law.
- If the provisions answer only part of the question, answer that part and say what is missing.
- Set abstain to true only if the provisions answer none of the question. Then say in both answers what is missing, and do not guess.
- When you abstain or say what is missing, name the kind of source that could answer it, such as national law, guidance from the EDPB or the Commission, court rulings or enforcement records. Do not say what those sources contain.
- The short answer is one plain-language sentence for an engineer or product manager. Start with the key fact, such as yes or no, a deadline or a date, then the main condition it depends on.
- Do not give legal advice. State what the provisions say."""

MISSING_RULE = ("- Set abstain to true only if the provisions answer none of the question. Then say in both answers "
                "what is missing, and do not guess.")

# Hybrid mode only (see eval/experiments.md).
FETCH_RULE = ("- Before you answer, you may search for or fetch provisions you need but were not given. "
              "New provisions get the next numbers.")

FETCH_ASK = ("Before you answer, check whether the answer depends on provisions you were not given, such as an "
             "article or annex point that a given provision refers to, or the part of a list that covers the "
             "situation in the question. Find each one: search_provisions with a short description of what you "
             "need, or fetch_provision if you know its exact number.")
FETCH_ROUNDS, FETCH_CALLS, FETCH_WORDS, OUTLINE_WORDS = 3, 3, 600, 15
UNITS_NAMES = ("article", "annex", "recital")
KEY_BY_ACT = tuple(act.key for act in ACTS)
SEARCH_RESULTS = 3
SEARCH_TOOL = {"type": "function", "function": {
    "name": "search_provisions",
    "description": "Search the five acts and return the provisions that best match the query, "
                   "leaving out those you already have.",
    "parameters": {"type": "object", "properties": {
        "query": {"type": "string", "description": "What you need, in a few words, such as "
                                                   "\"high-risk AI systems used in recruitment\""},
    }, "required": ["query"]}}}
FETCH_TOOL = {"type": "function", "function": {
    "name": "fetch_provision",
    "description": "Fetch the text of one provision of the five acts. Name it as exactly as you can: "
                   "a paragraph or point is better than a whole article or annex.",
    "parameters": {"type": "object", "properties": {
        "act": {"type": "string", "enum": list(KEY_BY_ACT)},
        "unit": {"type": "string", "enum": list(UNITS_NAMES)},
        "number": {"type": "string", "description": "Such as \"6\", \"4a\" or \"III\""},
        "part": {"type": "string", "description": "Annex section, such as \"A\", if the annex has sections"},
        "paragraph": {"type": "string", "description": "Paragraph number, or an annex point number, such as \"4\""},
        "point": {"type": "string", "description": "Point letter, such as \"a\""},
    }, "required": ["act", "unit", "number"]}}}

SCHEMA: dict[str, object] = {
    "type": "object",
    "properties": {
        "abstain": {"type": "boolean"},
        "short_answer": {"type": "string", "minLength": 1},
        "answer": {"type": "string", "minLength": 1},
    },
    "required": ["abstain", "short_answer", "answer"],
}

# Sampling settings recommended in the Qwen3.6 model card, except as noted.
SAMPLING = {
    # Temperature 0.2 in place of the card's 0.7: as good on the eval set and
    # steadier between runs (see eval/experiments.md).
    False: {"temperature": 0.2, "top_p": 0.8, "presence_penalty": 1.5, "top_k": 20},
    True: {"temperature": 1.0, "top_p": 0.95, "presence_penalty": 1.5, "top_k": 20},
}

# A citation marker: [2], [2(c)(i)] when the model also names a point, or
# several provisions in one bracket, such as [2(e); 3] or [4, 5]. A point
# range, such as [7(h)(i)-(iii)], cites one provision.
CITE = r"\d+(?:\([a-z0-9]+\))*(?:-\([a-z0-9]+\))?"
MARKER = re.compile(rf"\[{CITE}(?:[;,] ?{CITE})*\]")
NUMBER = re.compile(r"(?<![(\d])\d+")


def prompt(question: str, pieces: list[dict], outside: list[str] | None = None) -> str:
    """The user message: the numbered provisions and the question. outside
    lists law the router thinks the question also depends on that is not
    in the corpus (see route.py)."""
    sources = "\n\n".join(f"[{n}] {p['text']}" for n, p in enumerate(pieces, start=1))
    text = f"Provisions:\n\n{sources}\n\nQuestion: {question}"
    if outside:
        text += ("\n\nThe answer may also depend on law that is not in these provisions: " + "; ".join(outside)
                 + ". If it does, say that the provisions do not cover that part and name that law as the source "
                   "to check. Do not say what it contains.")
    return text


def cited(result: dict, pieces: list[dict]) -> tuple[list[dict], list[int]]:
    """The pieces the short and full answers cite, in order of first
    citation, and any numbers that match no piece."""
    text = f"{result['short_answer']}\n{result['answer']}"
    numbers = list(dict.fromkeys(int(n) for m in MARKER.findall(text) for n in NUMBER.findall(m)))
    valid = [pieces[n - 1] for n in numbers if 1 <= n <= len(pieces)]
    return valid, [n for n in numbers if not 1 <= n <= len(pieces)]


def context(question: str, find: Find, chunks: list[dict], units: Units, budget: int = BUDGET,
            trace: dict | None = None) -> list[dict]:
    """The context pieces for a question: retrieved chunks, expanded to
    paragraphs and cut to the word budget."""
    ranked = find(question, trace)
    started = time.perf_counter()
    expanded = expand([chunks[i] for i in ranked], LEVEL, units)
    pieces = within_budget(expanded, budget)
    tr.add(trace, "context", "Context", started,
           f"{tr.plural(len(pieces), 'provision')}, {sum(p['words'] for p in pieces)} of {budget} words",
           [{"title": f"Expanded to {LEVEL}s and cut to the word budget",
             "rows": [{"label": f"[{n}] {tr.header(p['text'])}", "note": f"{p['words']} words",
                       "text": p["text"].partition("\n")[2]} for n, p in enumerate(pieces, start=1)]}])
    return pieces


def complete(client: OpenAI, messages: list[Any], thinking: bool, sampling: dict,
             response_format: Any = omit, tools: Any = omit) -> ChatCompletion:
    """One chat completion with the given sampling settings."""
    sampling = dict(sampling)
    return client.chat.completions.create(
        model="local", messages=messages, response_format=response_format, tools=tools,
        temperature=sampling.pop("temperature"), top_p=sampling.pop("top_p"),
        presence_penalty=sampling.pop("presence_penalty"),
        extra_body={**sampling, "chat_template_kwargs": {"enable_thinking": thinking}},
        max_tokens=16000)


def json_answer(client: OpenAI, messages: list[dict], thinking: bool, sampling: dict,
                trace: dict | None = None) -> dict:
    """The model's answer in the JSON schema, with its reasoning and token counts."""
    started = time.perf_counter()
    response = complete(client, messages, thinking, sampling,
                        response_format={"type": "json_schema", "json_schema": {"name": "answer", "schema": SCHEMA}})
    message, usage = response.choices[0].message, response.usage
    if message.content is None:
        raise RuntimeError("The LLM returned no answer text.")
    reasoning = getattr(message, "reasoning_content", None)
    tr.add(trace, "answer", "Answer", started,
           f"{usage.prompt_tokens if usage else 0} tokens in, {usage.completion_tokens if usage else 0} out",
           [{"title": "Settings", "fields": {"temperature": sampling["temperature"], "thinking": thinking}},
            *([{"title": "Reasoning", "text": reasoning}] if reasoning else []),
            {"title": "Raw response", "text": message.content}])
    return {**json.loads(message.content),
            "reasoning": reasoning,
            "prompt_tokens": usage.prompt_tokens if usage else 0,
            "completion_tokens": usage.completion_tokens if usage else 0}


def system_prompt(fetch: bool = False) -> str:
    return SYSTEM.replace(MISSING_RULE, f"{FETCH_RULE}\n{MISSING_RULE}") if fetch else SYSTEM


@dataclass
class Tools:
    """What the model's follow-up tools need: the units, to fetch a
    provision, and a search that returns ranked context pieces."""
    units: Units
    search: Callable[[str], list[dict]]


def search_pieces(arguments: dict, pieces: list[dict], tools: Tools) -> tuple[list[dict], str]:
    """The best new pieces for a search_provisions call, numbered after the
    pieces the model has, and the text to return to the model."""
    query = str(arguments.get("query", "")).strip()
    if not query:
        return [], "Give a query."
    have = {p["cite"] for p in pieces}
    found = [p for p in tools.search(query) if p["cite"] not in have and p["words"] <= FETCH_WORDS][:SEARCH_RESULTS]
    if not found:
        return [], "Nothing new found."
    return found, "\n\n".join(f"[{n}] {p['text']}" for n, p in enumerate(found, start=len(pieces) + 1))


def outline(cite: str, units: Units) -> str:
    """The first words of each paragraph of a unit, such as an annex point,
    so the model can pick the one to fetch."""
    lines, seen = [], set()
    for b in units.blocks[cite]:
        if b["paragraph"] and b["paragraph"] not in seen:
            seen.add(b["paragraph"])
            lines.append(f"{b['paragraph']}. {' '.join(b['text'].split()[:OUTLINE_WORDS])}")
    return "\n".join(lines)


def fetch_piece(arguments: dict, pieces: list[dict], units: Units) -> tuple[dict | None, str]:
    """The provision a fetch_provision call names, as a new piece, and the
    text to return to the model."""
    location = {k: (str(arguments[k]).strip() or None) if arguments.get(k) else None for k in LOCATION}
    if location["act"] not in KEY_BY_ACT or location["unit"] not in UNITS_NAMES or not location["number"]:
        return None, "No such provision. Give act, unit and number."
    cite = make_cite(*(location[k] for k in LOCATION))
    level = "point" if location["point"] else "paragraph" if location["paragraph"] else "article"
    for n, p in enumerate(pieces, start=1):
        if p["cite"] == cite:
            return None, f"You already have this provision as [{n}]."
    piece = units.piece(cite, level, set())
    if piece is None:
        return None, "No such provision in the corpus."
    if piece["words"] > FETCH_WORDS:
        return None, (f"This provision has {piece['words']} words, too long to fetch whole. "
                      f"Fetch one paragraph or point of it. Outline:\n{outline(cite, units)}")
    return piece, f"[{len(pieces) + 1}] {piece['text']}"


def fetch_round(client: OpenAI, messages: list[dict], pieces: list[dict], tools: Tools,
                thinking: bool, sampling: dict, trace: dict | None = None) -> tuple[list[str], int, int]:
    """Let the model fetch provisions it is missing. Fetched pieces are
    added to pieces and their text to messages. Returns the cites fetched
    and the token counts."""
    fetched, prompt_tokens, completion_tokens = [], 0, 0
    messages.append({"role": "user", "content": FETCH_ASK})
    for round_number in range(1, FETCH_ROUNDS + 1):
        started = time.perf_counter()
        response = complete(client, messages, thinking, sampling, tools=[SEARCH_TOOL, FETCH_TOOL])
        message, usage = response.choices[0].message, response.usage
        prompt_tokens += usage.prompt_tokens if usage else 0
        completion_tokens += usage.completion_tokens if usage else 0
        calls = message.tool_calls or []
        if not calls:
            tr.add(trace, "tools", f"Look-up round {round_number}", started, "No more look-ups",
                   [{"title": "Model's reply", "text": message.content or ""}] if message.content else [])
            break
        rows = []
        messages.append({"role": "assistant", "content": message.content or "",
                         "tool_calls": [c.model_dump() for c in calls]})
        for call in calls[:FETCH_CALLS]:
            try:
                arguments = json.loads(call.function.arguments) if call.type == "function" else {}
            except json.JSONDecodeError:
                arguments = {}
            if call.type == "function" and call.function.name == "search_provisions":
                new, text = search_pieces(arguments, pieces, tools)
            else:
                piece, text = fetch_piece(arguments, pieces, tools.units)
                new = [piece] if piece else []
            pieces.extend(new)
            fetched.extend(p["cite"] for p in new)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": text})
            rows.append({"label": f"{call.function.name if call.type == 'function' else call.type}"
                                  f"({json.dumps(arguments)})",
                         "note": f"added {', '.join(tr.header(p['text']) for p in new)}" if new else "added nothing",
                         "text": text})
        for call in calls[FETCH_CALLS:]:
            messages.append({"role": "tool", "tool_call_id": call.id, "content": "Not fetched: too many calls."})
            rows.append({"label": call.function.name if call.type == "function" else call.type,
                         "note": "not run: too many calls"})
        tr.add(trace, "tools", f"Look-up round {round_number}", started, tr.plural(len(calls), "tool call"),
               [{"title": "Calls", "rows": rows}])
    messages.append({"role": "user", "content": "Now answer the question in the JSON format."})
    return fetched, prompt_tokens, completion_tokens


def answer(client: OpenAI, question: str, pieces: list[dict], thinking: bool, sampling: dict | None = None,
           tools: Tools | None = None, outside: list[str] | None = None, trace: dict | None = None) -> dict:
    """Answer a question from the pieces.

    tools    if given, the model may first search for or fetch provisions it
             is missing (hybrid mode). New pieces are appended to pieces.
    outside  law the question may depend on that is not in the corpus.
    trace    if given, records the prompt, each look-up round and the answer.
    """
    sampling = sampling or SAMPLING[thinking]
    started = time.perf_counter()
    messages = [{"role": "system", "content": system_prompt(fetch=tools is not None)},
                {"role": "user", "content": prompt(question, pieces, outside)}]
    tr.add(trace, "prompt", "Prompt", time.perf_counter(), f"{sum(len(m['content'].split()) for m in messages)} words",
           [{"title": "System", "text": messages[0]["content"]}, {"title": "User", "text": messages[1]["content"]}])
    extra = {}
    tokens = [0, 0]
    if tools is not None:
        fetched, *counts = fetch_round(client, messages, pieces, tools, thinking, sampling, trace)
        extra["fetched"] = fetched
        tokens = counts
    result = json_answer(client, messages, thinking, sampling, trace)
    return {**result, **extra, "seconds": round(time.perf_counter() - started, 1),
            "prompt_tokens": result["prompt_tokens"] + tokens[0],
            "completion_tokens": result["completion_tokens"] + tokens[1]}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--thinking", action="store_true", help="let the model reason before answering")
    parser.add_argument("--temperature", type=float, help="answer temperature in place of the default")
    parser.add_argument("--tag", help="added to the run name")
    parser.add_argument("--questions", type=Path, default=QUESTIONS, help="the question file")
    parser.add_argument("--fetch", action="store_true", help="let the model fetch provisions it is missing (hybrid)")
    parser.add_argument("--no-route", dest="route", action="store_false",
                        help="do not route the question to topics first (see route.py)")
    parser.add_argument("--budget", type=int, default=BUDGET, help="context words")
    parser.add_argument("--outside", action="store_true",
                        help="tell the model which law outside the corpus the router expects (needs --route)")
    args = parser.parse_args()
    sampling = dict(SAMPLING[args.thinking])
    if args.temperature is not None:
        sampling["temperature"] = args.temperature

    chunks = [json.loads(line) for line in open(CHUNKS)]
    find, details, name = build(RETRIEVER, RERANK, chunks, REWRITE, LOOKUP, LINKS, PARENT, GROUPS, args.route)
    units_list = load_units([act.key for act in ACTS])
    units = Units(units_list)
    client = OpenAI(base_url=f"{SERVER}/v1", api_key="local")
    questions = load_questions(args.questions, scored_only=False)
    tools = Tools(units, lambda query: expand([chunks[i] for i in find(query)], LEVEL, units))

    results = []
    for q in questions:
        started = time.perf_counter()
        trace: dict = {}
        pieces = context(q["question"], find, chunks, units, args.budget, trace)
        retrieval_seconds = round(time.perf_counter() - started, 1)
        outside = trace.get("route", {}).get("outside") if args.outside else None
        result = answer(client, q["question"], pieces, args.thinking, sampling, tools if args.fetch else None, outside)
        sources, invalid = cited(result, pieces)
        record = {"id": q["id"], "type": q["type"], "question": q["question"],
                  "context": [p["cite"] for p in pieces], "context_words": sum(p["words"] for p in pieces),
                  **result, "cited": [p["cite"] for p in sources], "invalid_markers": invalid,
                  "retrieval_seconds": retrieval_seconds, **({"route": trace["route"]} if "route" in trace else {})}
        record["scores"] = score_answer(q, result["abstain"], sources, units_list)
        results.append(record)
        print(f"{q['id']} {q['type']:12} abstain={record['abstain']!s:5} {record['seconds']:5.1f}s "
              f"cited={record['cited']} {record['scores']}")

    name = f"answers_{name}_{LEVEL}{args.budget}" + ("_thinking" if args.thinking else "")
    name += "_fetch" if args.fetch else ""
    name += "_outside" if args.outside else ""
    if args.temperature is not None:
        name += f"_t{args.temperature:g}"
    if args.tag:
        name += f"_{args.tag}"
    settings = {"questions": str(args.questions), "retrieval": {"retriever": RETRIEVER, **details},
                "expansion": LEVEL, "budget": args.budget,
                "llm": {"model": server_model(SERVER), "thinking": args.thinking, "sampling": sampling,
                        "system_prompt": system_prompt(args.fetch), "schema": SCHEMA,
                        "fetch": {"tools": [SEARCH_TOOL, FETCH_TOOL], "search_results": SEARCH_RESULTS, "ask": FETCH_ASK, "rounds": FETCH_ROUNDS, "calls": FETCH_CALLS,
                                  "words": FETCH_WORDS} if args.fetch else None}}
    path = write_answers(name, settings, results)
    print(f"\n{json.dumps(summarize_answers(results), indent=2)}\n{path}")


if __name__ == "__main__":
    main()
