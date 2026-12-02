"""Compare repeated answer runs, to see how much the scores move between runs.

The LLM samples its answer, so two runs of the same settings can cite
different provisions. This module reads several answer runs (see
generate.py) and reports:

  per metric  the mean and the range (lowest to highest) of the run
              summaries: citation recall and precision and wrong
              abstentions over answerable questions, correct abstentions
              over unanswerable questions, and invalid citation markers
  per question
              the questions whose citations or abstention change between
              runs. Overlap is the mean Jaccard overlap of the cited
              provisions over all pairs of runs: 1 means every run cites
              the same provisions.

Run: uv run python -m regready.variance eval/runs/<run 1>.json eval/runs/<run 2>.json ...
"""

import argparse
import json
from itertools import combinations
from pathlib import Path
from typing import Any


def metrics(run: dict) -> dict[str, float]:
    summary = run["summary"]
    return {"citation_recall": summary["answerable"]["citation_recall"],
            "citation_precision": summary["answerable"]["citation_precision"],
            "wrong_abstentions": summary["answerable"]["abstained"],
            "correct_abstentions": summary["unanswerable"]["abstained"],
            "invalid_markers": sum(len(q["invalid_markers"]) for q in run["questions"])}


def overlap(cited: list[list[str]]) -> float:
    """Mean Jaccard overlap of the cited sets over all pairs of runs."""
    scores = [len(set(a) & set(b)) / len(set(a) | set(b)) if set(a) | set(b) else 1.0
              for a, b in combinations(cited, 2)]
    return round(sum(scores) / len(scores), 2)


def compare(runs: list[dict]) -> dict:
    per_run = [metrics(run) for run in runs]
    spread = {m: {"mean": round(sum(r[m] for r in per_run) / len(per_run), 3),
                  "low": min(r[m] for r in per_run), "high": max(r[m] for r in per_run)}
              for m in per_run[0]}
    questions: list[dict[str, Any]] = []
    for answers in zip(*(run["questions"] for run in runs)):
        assert len({a["id"] for a in answers}) == 1, "runs must answer the same questions in the same order"
        first = answers[0]
        row: dict[str, Any] = {"id": first["id"], "type": first["type"],
                               "overlap": overlap([a["cited"] for a in answers]),
                               "abstained": [a["abstain"] for a in answers]}
        if "citation_recall" in first["scores"]:
            row["recall"] = [round(a["scores"]["citation_recall"], 2) for a in answers]
        questions.append(row)
    return {"runs": len(runs), "metrics": spread,
            "mean overlap": round(sum(q["overlap"] for q in questions) / len(questions), 2),
            "unstable": [q for q in questions if q["overlap"] < 1 or len(set(q["abstained"])) > 1]}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("runs", type=Path, nargs="+", help="answer run files")
    args = parser.parse_args()
    result = compare([json.loads(path.read_text()) for path in args.runs])
    print(f"{result['runs']} runs\nmetric\tmean\tlow\thigh")
    for metric, row in result["metrics"].items():
        print(f"{metric}\t{row['mean']}\t{row['low']}\t{row['high']}")
    print(f"\nMean overlap of cited provisions: {result['mean overlap']}\n\nQuestions that change between runs:")
    for q in result["unstable"]:
        print(f"{q['id']} {q['type']:12} overlap {q['overlap']:.2f} abstained {q['abstained']} recall {q.get('recall', '-')}")


if __name__ == "__main__":
    main()
