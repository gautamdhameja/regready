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

The LLM runs in llama-server. For Qwen3.6:

  llama-server -m <path to .gguf> -c 32768 -np 1 --jinja --port 8083

Output: eval/runs/<date>_answers_<name>.json, with every question, its
context, the answer, the citations, timings and token counts, and the
citation and abstention scores (see score.py).

Run: uv run python -m regready.generate
     uv run python -m regready.generate --thinking
"""

import argparse
import json
import re
import time

from openai import OpenAI

from regready.corpus import ACTS
from regready.embed import server_model
from regready.retrieve import CHUNKS, Units, build, expand
from regready.rewrite import SERVER
from regready.score import (load_questions, load_units, summarize_answers, score_answer, within_budget,
                            write_answers)

RETRIEVER, RERANK, REWRITE, LOOKUP, LINKS, PARENT, GROUPS = "hybrid", 20, True, True, 5, True, True
LEVEL, BUDGET = "paragraph", 1500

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
- The short answer is one plain-language sentence for an engineer or product manager. Start with the key fact, such as yes or no, a deadline or a date, then the main condition it depends on.
- Do not give legal advice. State what the provisions say."""

SCHEMA: dict[str, object] = {
    "type": "object",
    "properties": {
        "abstain": {"type": "boolean"},
        "short_answer": {"type": "string", "minLength": 1},
        "answer": {"type": "string", "minLength": 1},
    },
    "required": ["abstain", "short_answer", "answer"],
}

# Sampling settings recommended in the Qwen3.6 model card.
SAMPLING = {
    False: {"temperature": 0.7, "top_p": 0.8, "presence_penalty": 1.5, "top_k": 20},
    True: {"temperature": 1.0, "top_p": 0.95, "presence_penalty": 1.5, "top_k": 20},
}

# A citation marker: [2], [2(c)(i)] when the model also names a point, or
# several provisions in one bracket, such as [2(e); 3] or [4, 5]. A point
# range, such as [7(h)(i)-(iii)], cites one provision.
CITE = r"\d+(?:\([a-z0-9]+\))*(?:-\([a-z0-9]+\))?"
MARKER = re.compile(rf"\[{CITE}(?:[;,] ?{CITE})*\]")
NUMBER = re.compile(r"(?<![(\d])\d+")


def prompt(question: str, pieces: list[dict]) -> str:
    sources = "\n\n".join(f"[{n}] {p['text']}" for n, p in enumerate(pieces, start=1))
    return f"Provisions:\n\n{sources}\n\nQuestion: {question}"


def cited(result: dict, pieces: list[dict]) -> tuple[list[dict], list[int]]:
    """The pieces the short and full answers cite, in order of first
    citation, and any numbers that match no piece."""
    text = f"{result['short_answer']}\n{result['answer']}"
    numbers = list(dict.fromkeys(int(n) for m in MARKER.findall(text) for n in NUMBER.findall(m)))
    valid = [pieces[n - 1] for n in numbers if 1 <= n <= len(pieces)]
    return valid, [n for n in numbers if not 1 <= n <= len(pieces)]


def context(question: str, find, chunks: list[dict], units: Units) -> list[dict]:
    """The context pieces for a question: retrieved chunks, expanded to
    paragraphs and cut to the word budget."""
    return within_budget(expand([chunks[i] for i in find(question)], LEVEL, units), BUDGET)


def answer(client: OpenAI, question: str, pieces: list[dict], thinking: bool) -> dict:
    sampling = dict(SAMPLING[thinking])
    started = time.perf_counter()
    response = client.chat.completions.create(
        model="local",
        messages=[{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt(question, pieces)}],
        response_format={"type": "json_schema", "json_schema": {"name": "answer", "schema": SCHEMA}},
        temperature=sampling.pop("temperature"), top_p=sampling.pop("top_p"),
        presence_penalty=sampling.pop("presence_penalty"),
        extra_body={**sampling, "chat_template_kwargs": {"enable_thinking": thinking}},
        max_tokens=16000,
    )
    message, usage = response.choices[0].message, response.usage
    if message.content is None:
        raise RuntimeError("The LLM returned no answer text.")
    return {**json.loads(message.content),
            "reasoning": getattr(message, "reasoning_content", None),
            "seconds": round(time.perf_counter() - started, 1),
            "prompt_tokens": usage.prompt_tokens if usage else None,
            "completion_tokens": usage.completion_tokens if usage else None}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--thinking", action="store_true", help="let the model reason before answering")
    args = parser.parse_args()

    chunks = [json.loads(line) for line in open(CHUNKS)]
    find, details, name = build(RETRIEVER, RERANK, chunks, REWRITE, LOOKUP, LINKS, PARENT, GROUPS)
    units_list = load_units([act.key for act in ACTS])
    units = Units(units_list)
    client = OpenAI(base_url=f"{SERVER}/v1", api_key="local")
    questions = load_questions(scored_only=False)

    results = []
    for q in questions:
        started = time.perf_counter()
        pieces = context(q["question"], find, chunks, units)
        retrieval_seconds = round(time.perf_counter() - started, 1)
        result = answer(client, q["question"], pieces, args.thinking)
        sources, invalid = cited(result, pieces)
        record = {"id": q["id"], "type": q["type"], "question": q["question"],
                  "context": [p["cite"] for p in pieces], "context_words": sum(p["words"] for p in pieces),
                  **result, "cited": [p["cite"] for p in sources], "invalid_markers": invalid,
                  "retrieval_seconds": retrieval_seconds}
        record["scores"] = score_answer(q, result["abstain"], sources, units_list)
        results.append(record)
        print(f"{q['id']} {q['type']:12} abstain={record['abstain']!s:5} {record['seconds']:5.1f}s "
              f"cited={record['cited']} {record['scores']}")

    name = f"answers_{name}_{LEVEL}{BUDGET}" + ("_thinking" if args.thinking else "")
    settings = {"retrieval": {"retriever": RETRIEVER, **details}, "expansion": LEVEL, "budget": BUDGET,
                "llm": {"model": server_model(SERVER), "thinking": args.thinking, "sampling": SAMPLING[args.thinking],
                        "system_prompt": SYSTEM, "schema": SCHEMA}}
    path = write_answers(name, settings, results)
    print(f"\n{json.dumps(summarize_answers(results), indent=2)}\n{path}")


if __name__ == "__main__":
    main()
