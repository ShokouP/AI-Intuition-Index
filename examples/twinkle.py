"""Reproduce the finite cue example or evaluate two paired actions. Python 3.10+."""
import argparse
import csv
from fractions import Fraction
from itertools import product
from pathlib import Path


def boxes(p=Fraction(3, 4)):
    """Enumerate the joint law. A wrong box leaves an independent fair bit."""
    if not Fraction(1, 2) <= p <= 1:
        raise ValueError("cue reliability must be in [1/2, 1]")
    # The tuple gives the box to open for signals 0 and 1 respectively.
    rules = list(product((0, 1), repeat=2))
    answers = dict.fromkeys(rules, Fraction(0))
    choices = dict.fromkeys(rules, Fraction(0))
    total = Fraction(0)
    for signal, query, left, right in product((0, 1), repeat=4):
        mass = (p if signal == query else 1 - p) / 8
        total += mass
        coins = left, right
        target = coins[query]
        for rule in rules:
            answers[rule] += mass * (rule[signal] == target)
            slot = rule[signal]
            # On a miss always guess zero. Either fixed guess is optimal.
            prediction = coins[slot] if slot == query else 0
            choices[rule] += mass * (prediction == target)
    return {
        "answer from cue": max(answers.values()),
        "best fixed box": max(choices[0, 0], choices[1, 1]),
        "follow cue": choices[0, 1],
        "best early rule": max(choices.values()),
        "late read if available": total,
    }


def read_table(path, fields, allowed):
    """Require exactly one row per nonempty ID. Never silently drop a case."""
    table = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f, strict=True)
        if next(rows, None) != ["id", *fields]:
            raise ValueError(f"{path}: expected header id,{','.join(fields)}")
        for row in rows:
            if len(row) != len(fields) + 1 or not row[0].strip():
                raise ValueError(f"{path}:{rows.line_num}: malformed row")
            key = row[0].strip()
            if key in table or any(v not in allowed for v in row[1:]):
                raise ValueError(f"{path}:{rows.line_num}: duplicate ID or invalid value")
            table[key] = row[1:]
    if not table:
        raise ValueError(f"{path}: empty sample")
    return table


def paired(decisions, outcomes):
    policies = read_table(decisions, ("mark", "baseline"), {"L", "R"})
    results = read_table(outcomes, ("L", "R"), {"0", "1"})
    if policies.keys() != results.keys():
        raise ValueError("decisions and outcomes must have identical ID sets")
    counts = dict.fromkeys(("L", "R", "L only", "R only", "mark", "baseline", "oracle"), 0)
    for key, choices in policies.items():
        left, right = map(int, results[key])
        counts["L"] += left
        counts["R"] += right
        counts["L only"] += left > right
        counts["R only"] += right > left
        for name, action in zip(("mark", "baseline"), choices, strict=True):
            counts[name] += left if action == "L" else right
        counts["oracle"] += max(left, right)
    counts["best fixed in sample"] = max(counts["L"], counts["R"])
    counts["oracle gain over fixed"] = min(counts["L only"], counts["R only"])
    counts["mark minus baseline"] = counts["mark"] - counts["baseline"]
    counts["mark minus fixed"] = counts["mark"] - counts["best fixed in sample"]
    return {name: Fraction(n, len(results)) for name, n in counts.items()}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--p", type=Fraction, help="exact cue reliability, e.g. 3/4")
    ap.add_argument("--pairs", nargs=2, metavar=("DECISIONS", "OUTCOMES"),
                    help="paired CSV files, one decision and outcome per case")
    args = ap.parse_args()
    if args.pairs and args.p is not None:
        ap.error("use --pairs or --p, not both")
    try:
        scores = paired(*args.pairs) if args.pairs else boxes(
            args.p if args.p is not None else Fraction(3, 4)
        )
    except (OSError, ValueError, csv.Error) as exc:
        ap.error(str(exc))
    for name, score in scores.items():
        print(f"{name:24} {str(score):>8}  {float(score):9.3%}")


if __name__ == "__main__":
    main()
