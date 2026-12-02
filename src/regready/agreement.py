"""Compare hand labels with the Claude scorer's blind scores.

An LLM judge is trusted only after it agrees with the developer's own
labels (see AGENTS.md). This module reads a labels file, such as
eval/labels/2026-12-02_gautam.toml, and the scorer's table in
eval/baselines/2026-12-02_scores.md, and reports for each criterion:

  exact      share of answers where both gave the same score
  within 1   share where the scores differ by at most 1
  bias       mean of (label - scorer). Negative means the scorer is more
             generous than the labeller.

It also reports how often both prefer the same answer of a pair (A better,
B better or a tie, by total score), and lists every answer where a
criterion differs.

Labels file format, one table per question. -1 means not labelled yet;
those answers are skipped:

  [[labels]]
  id = "q002"
  a = { fact = 2, cond = 1, cite = 1 }
  b = { fact = 2, cond = 2, cite = 2 }

Unanswerable questions use scope and use in place of fact, cond and cite.

Run: uv run python -m regready.agreement eval/labels/2026-12-02_gautam.toml
"""

import argparse
import re
import tomllib
from pathlib import Path

SCORES = Path("eval/baselines/2026-12-02_scores.md")
ANSWERABLE = ("fact", "cond", "cite")
UNANSWERABLE = ("scope", "use")
ROW = re.compile(r"^\| (q\d{3}) \| (\w+) \| (.+) \|$")


def scorer_scores(path: Path = SCORES) -> dict[str, dict[str, dict[str, int]]]:
    """The scorer's scores per question and answer, from the table in its
    report: {"q002": {"a": {"fact": 2, ...}, "b": {...}}}."""
    text = path.read_text().split("## Scorer report", 1)[1]
    scores = {}
    for line in text.splitlines():
        m = ROW.match(line)
        if not m:
            continue
        qid, kind, cells = m.group(1), m.group(2), [c.strip() for c in m.group(3).split("|")]
        if kind == "unanswerable":
            a, b = (dict((k, int(v)) for k, v in re.findall(r"(scope|use) (\d)", cell)) for cell in (cells[0], cells[3]))
        else:
            a, b = dict(zip(ANSWERABLE, map(int, cells[:3]))), dict(zip(ANSWERABLE, map(int, cells[3:6])))
        scores[qid] = {"a": a, "b": b}
    return scores


def preference(a: dict[str, int], b: dict[str, int]) -> str:
    total_a, total_b = sum(a.values()), sum(b.values())
    return "A" if total_a > total_b else "B" if total_b > total_a else "tie"


def compare(labels: list[dict], scorer: dict) -> dict:
    """Agreement per criterion, preference agreement and the differences."""
    pairs: dict[str, list[tuple[int, int]]] = {}
    differences, preferences = [], []
    for item in labels:
        qid = item["id"]
        done = {side: item[side] for side in ("a", "b") if -1 not in item[side].values()}
        for side, mine in done.items():
            theirs = scorer[qid][side]
            for criterion, score in mine.items():
                pairs.setdefault(criterion, []).append((score, theirs[criterion]))
                if score != theirs[criterion]:
                    differences.append(f"{qid} {side.upper()} {criterion}: label {score}, scorer {theirs[criterion]}")
        if len(done) == 2:
            preferences.append(preference(done["a"], done["b"]) == preference(scorer[qid]["a"], scorer[qid]["b"]))
    criteria = {c: {"answers": len(p),
                    "exact": round(sum(x == y for x, y in p) / len(p), 2),
                    "within 1": round(sum(abs(x - y) <= 1 for x, y in p) / len(p), 2),
                    "bias": round(sum(x - y for x, y in p) / len(p), 2)}
                for c, p in pairs.items()}
    return {"criteria": criteria,
            "same preference": f"{sum(preferences)} of {len(preferences)}",
            "differences": differences}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("labels", type=Path, help="the labels file")
    args = parser.parse_args()
    result = compare(tomllib.load(open(args.labels, "rb"))["labels"], scorer_scores())
    print("criterion\tanswers\texact\twithin 1\tbias")
    for criterion, row in result["criteria"].items():
        print("\t".join([criterion, *(str(v) for v in row.values())]))
    print(f"\nSame preferred answer: {result['same preference']} pairs")
    print("\n".join(["", "Differences:", *result["differences"]]) if result["differences"] else "\nNo differences.")


if __name__ == "__main__":
    main()
