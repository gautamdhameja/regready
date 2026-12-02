"""Build a blind scoring sheet that compares two answer runs.

For each question the sheet shows the question, the gold citations and
answers, and the two runs' answers as A and B in random order. Each [n]
in an answer is replaced by the provision it cites, such as
[AI Act Article 6(3)], so a scorer can check it without the context.
The key, which says which run is A, is written to a separate file.

Output: <out>.md (the sheet) and <out>_key.md (the key).

Run: uv run python -m regready.sheet <run A>.json <run B>.json eval/judge/<name> --seed 1
"""

import argparse
import json
import random
import re
from pathlib import Path

from regready.chunk import label
from regready.corpus import NAME_BY_KEY
from regready.generate import MARKER, NUMBER
from regready.parse import LOCATION
from regready.score import QUESTIONS, load_questions


def provision(cite: str) -> str:
    """A cite such as "ai_act:article:6::3:" as "AI Act Article 6(3)"."""
    location = dict(zip(LOCATION, (value or None for value in cite.split(":"))))
    return f"{NAME_BY_KEY[cite.split(':')[0]]} {label(location)}"


def labelled(text: str, context: list[str]) -> str:
    """The text with each source number replaced by its provision."""
    def name(n: str) -> str:
        return provision(context[int(n) - 1]) if 1 <= int(n) <= len(context) else f"invalid citation {n}"
    return MARKER.sub(lambda m: "[" + "; ".join(name(n) for n in NUMBER.findall(m.group())) + "]", text)


def gold_text(gold: list[dict]) -> str:
    return "; ".join(provision(":".join(g.get(k) or "" for k in LOCATION)) for g in gold) or "none (unanswerable)"


def build(runs: list[dict], questions: list[dict], seed: int) -> tuple[str, str]:
    rng = random.Random(seed)
    answers = [{q["id"]: q for q in run["questions"]} for run in runs]
    sheet, key = ["# Blind scoring sheet\n"], ["# Key\n"]
    for q in questions:
        order = [0, 1]
        rng.shuffle(order)
        key.append(f"- {q['id']}: A = run {order[0] + 1}")
        sheet += [f"## {q['id']} ({q['type']})", f"Question: {q['question']}",
                  f"Gold citations: {gold_text(q['gold'])}", f"Gold short answer: {q['short_answer']}",
                  f"Gold full answer: {q['full_answer']}"]
        if q.get("notes"):
            sheet.append(f"Notes: {q['notes']}")
        for letter, i in zip("AB", order):
            a = answers[i][q["id"]]
            sheet += ["", f"### Answer {letter}", f"Short: {labelled(a['short_answer'], a['context'])}",
                      f"Full: {labelled(a['answer'], a['context'])}"]
        sheet.append("")
    return "\n".join(sheet), "\n".join(key) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("runs", type=Path, nargs=2, help="two answer run files")
    parser.add_argument("out", type=Path, help="output path without .md")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--questions", type=Path, default=QUESTIONS)
    args = parser.parse_args()
    runs = [json.loads(path.read_text()) for path in args.runs]
    sheet, key = build(runs, load_questions(args.questions, scored_only=False), args.seed)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    Path(f"{args.out}.md").write_text(sheet)
    Path(f"{args.out}_key.md").write_text(f"Run 1: {args.runs[0]}\nRun 2: {args.runs[1]}\n\n{key}")


if __name__ == "__main__":
    main()
