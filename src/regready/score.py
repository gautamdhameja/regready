"""Score retrieval against the eval set, under the rules in eval/README.md.

A retriever gives, for each question, a ranked list of context pieces. A
piece is the text the model receives, described by the blocks it holds:

  {"act": "ai_act", "blocks": [563, 564], "words": 120}

The scorer works only from block seq numbers and word counts, so it does not
depend on the chunking strategy or the retrieval mode.

A gold citation is found if at least one of its non-title blocks is in the
context. A gold field that is left out matches any value: Article 5(1)
covers the blocks of 5(1) and of its points, and Article 113, point (c)
covers point (c) in any paragraph.

Metrics per question:

  recall@B        share of gold citations found within budget B words
  full_recall@B   1 if all gold citations are found within budget B, else 0
  mrr             1 / rank of the first piece that holds a gold block, over
                  the whole ranked list; 0 if none does
  ndcg@10         a piece counts as relevant if it holds a block of a gold
                  citation that no higher-ranked piece holds. The ideal
                  ranking finds one new citation at each rank.

Answers are scored for citations and abstention (see score_answer).
Correctness and faithfulness need a judge and are not scored here.

Run record, written to eval/runs/<date>_<name>.json:

  date, name    when the run was made and a short name for it
  settings      chunking strategy, retrieval mode, models and any other
                choices that produced the run
  summary       every metric averaged per question type and overall
  questions     per question: metrics and the gold cites missed at each
                budget
"""

import json
import math
import tomllib
from datetime import date
from pathlib import Path

from regready.parse import LOCATION, make_cite

BUDGETS = (750, 1500, 3000)
QUESTIONS = Path("eval/questions.toml")
UNITS_DIR = Path("data/units")
RUNS_DIR = Path("eval/runs")


def load_questions(path: Path = QUESTIONS, scored_only: bool = True) -> list[dict]:
    """Questions with gold citations, or all questions. Unanswerable
    questions are scored only at the generation stage."""
    questions = tomllib.load(open(path, "rb"))["questions"]
    return [q for q in questions if q["gold"] or not scored_only]


def load_units(acts) -> list[dict]:
    return [json.loads(line) for act in acts for line in open(UNITS_DIR / f"{act}.jsonl")]


def gold_blocks(gold: dict, units: list[dict]) -> set[tuple[str, int]]:
    """(act, seq) of every non-title block the gold citation covers."""
    return {(b["act"], b["seq"]) for b in units
            if b["kind"] != "title" and all(gold.get(k) is None or gold[k] == b[k] for k in LOCATION)}


def held(piece: dict) -> set[tuple[str, int]]:
    return {(piece["act"], seq) for seq in piece["blocks"]}


def within_budget(ranking: list[dict], budget: int) -> list[dict]:
    """Pieces in rank order until the next one would exceed the budget. The
    first piece is always included."""
    taken, words = [], 0
    for piece in ranking:
        if taken and words + piece["words"] > budget:
            break
        taken.append(piece)
        words += piece["words"]
    return taken


def ndcg_at_10(ranking: list[dict], targets: list[set]) -> float:
    found: set[int] = set()  # indexes of gold citations already found
    dcg = 0.0
    for rank, piece in enumerate(ranking[:10], start=1):
        new = {i for i, blocks in enumerate(targets) if i not in found and blocks & held(piece)}
        if new:
            dcg += 1 / math.log2(rank + 1)
            found |= new
    ideal = sum(1 / math.log2(rank + 1) for rank in range(1, min(10, len(targets)) + 1))
    return dcg / ideal


def score_question(question: dict, ranking: list[dict], units: list[dict]) -> dict:
    cites = [make_cite(*(g.get(k) for k in LOCATION)) for g in question["gold"]]
    targets = [gold_blocks(g, units) for g in question["gold"]]
    for cite, blocks in zip(cites, targets):
        if not blocks:
            raise ValueError(f"{question['id']}: gold citation {cite} matches no block")

    result = {"id": question["id"], "type": question["type"]}
    for budget in BUDGETS:
        context = set().union(*(held(p) for p in within_budget(ranking, budget)))
        missed = [cite for cite, blocks in zip(cites, targets) if not blocks & context]
        result[f"recall@{budget}"] = 1 - len(missed) / len(cites)
        result[f"full_recall@{budget}"] = 0.0 if missed else 1.0
        result[f"missed@{budget}"] = missed

    all_gold = set().union(*targets)
    ranks = [rank for rank, piece in enumerate(ranking, start=1) if held(piece) & all_gold]
    result["mrr"] = 1 / ranks[0] if ranks else 0.0
    result["ndcg@10"] = ndcg_at_10(ranking, targets)
    return result


def summarize(results: list[dict]) -> dict[str, dict[str, float]]:
    """Mean of every metric per question type, and overall."""
    metrics = [k for k in results[0] if k not in ("id", "type") and not k.startswith("missed")]
    groups = {"overall": results}
    for r in results:
        groups.setdefault(r["type"], []).append(r)
    return {name: {"questions": len(group), **{m: round(sum(r[m] for r in group) / len(group), 3) for m in metrics}}
            for name, group in groups.items()}


def score(rankings: dict[str, list[dict]], questions: list[dict] | None = None,
          units: list[dict] | None = None) -> list[dict]:
    """Score a ranking for every question. rankings maps question id to its
    ranked pieces; every scored question must have one."""
    questions = questions if questions is not None else load_questions()
    if units is None:
        units = load_units({g["act"] for q in questions for g in q["gold"]})
    return [score_question(q, rankings[q["id"]], units) for q in questions]


def write_record(name: str, settings: dict, summary: dict, results: list[dict]) -> Path:
    RUNS_DIR.mkdir(parents=True, exist_ok=True)
    today = date.today().isoformat()
    path = RUNS_DIR / f"{today}_{name}.json"
    record = {"date": today, "name": name, "settings": settings, "summary": summary, "questions": results}
    path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    return path


def write_run(name: str, settings: dict, results: list[dict]) -> Path:
    return write_record(name, settings, summarize(results), results)


# --- Answers ---


def score_answer(question: dict, abstained: bool, cited: list[dict], units: list[dict]) -> dict:
    """Citation and abstention scores for one answer. cited holds the
    context pieces the answer cites.

    Answerable questions:
      citation_recall     share of gold citations the answer cites
      citation_precision  share of cited pieces that hold a gold block;
                          0 if nothing is cited
      abstained           1 if the system wrongly abstained
    Unanswerable questions:
      abstained           1 if the system correctly abstained
    """
    if not question["gold"]:
        return {"abstained": float(abstained)}
    targets = [gold_blocks(g, units) for g in question["gold"]]
    blocks = set().union(*(held(p) for p in cited))
    gold = set().union(*targets)
    return {
        "citation_recall": sum(bool(t & blocks) for t in targets) / len(targets),
        "citation_precision": sum(bool(held(p) & gold) for p in cited) / len(cited) if cited else 0.0,
        "abstained": float(abstained),
    }


def summarize_answers(results: list[dict]) -> dict[str, dict[str, float]]:
    """Mean of every answer score per question type, answerable questions
    overall, and unanswerable questions."""
    answerable = [r for r in results if r["type"] != "unanswerable"]
    groups = {"answerable": answerable}
    for r in results:
        groups.setdefault(r["type"], []).append(r)
    summary = {}
    for name, group in groups.items():
        row = {"questions": len(group)}
        for metric in group[0]["scores"]:
            row[metric] = round(sum(r["scores"][metric] for r in group) / len(group), 3)
        row["seconds"] = round(sum(r["seconds"] for r in group) / len(group), 1)
        summary[name] = row
    return summary


def write_answers(name: str, settings: dict, results: list[dict]) -> Path:
    return write_record(name, settings, summarize_answers(results), results)


def report(results: list[dict]) -> str:
    """Summary table and missed citations, for the console."""
    summary = summarize(results)
    metrics = [k for k in summary["overall"] if k != "questions"]
    lines = ["\t".join(["group", "n", *metrics])]
    for name, row in summary.items():
        lines.append("\t".join([name, str(row["questions"]), *(f"{row[m]:.2f}" for m in metrics)]))
    budget = BUDGETS[-1]
    for r in results:
        if r[f"missed@{budget}"]:
            lines.append(f"missed@{budget} {r['id']} ({r['type']}): {', '.join(r[f'missed@{budget}'])}")
    return "\n".join(lines)
