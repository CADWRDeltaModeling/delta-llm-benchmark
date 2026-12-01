"""Reproduce the Round 2 statistics of the paper from grading/round2_answers.csv.

Run from the repository root:  python scripts/reproduce_stats.py
Uses only the Python standard library.
"""
import csv
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BINS = [(0, 49), (50, 69), (70, 84), (85, 94), (95, 100)]


def wilson(k, n, z=1.96):
    """95% Wilson interval for k successes out of n."""
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half


def auroc(conf, ok):
    """Probability that a correct answer has higher confidence than an incorrect one (ties count one half)."""
    pos = [c for c, o in zip(conf, ok) if o]
    neg = [c for c, o in zip(conf, ok) if not o]
    if not pos or not neg:
        return None, 0
    wins = sum(1.0 if p > q else 0.5 if p == q else 0.0 for p in pos for q in neg)
    return wins / (len(pos) * len(neg)), len(pos) * len(neg)


def brier(conf, ok):
    """Mean squared difference between confidence (as a probability) and the outcome (1 or 0)."""
    return sum((c / 100 - o) ** 2 for c, o in zip(conf, ok)) / len(conf)


def main():
    rows = list(csv.DictReader(open(ROOT / "grading" / "round2_answers.csv", encoding="utf-8")))
    for r in rows:
        r["correct"] = int(r["correct"])
        r["confidence_pct"] = int(r["confidence_pct"])
        r["second_choice_is_key"] = int(r["second_choice_is_key"])
    models = list(dict.fromkeys(r["model"] for r in rows))
    conf = [r["confidence_pct"] for r in rows]
    ok = [r["correct"] for r in rows]
    n = len(rows)

    print("ROUND 2, ALL ANSWERS")
    print(f"  correct: {sum(ok)} of {n} ({100 * sum(ok) / n:.1f}%)")
    print(f"  mean stated confidence: {sum(conf) / n:.1f}%")
    print(f"  accuracy minus confidence: {100 * sum(ok) / n - sum(conf) / n:+.1f} points")
    print(f"  pooled Brier score: {brier(conf, ok):.3f}")
    print(f"  pooled AUROC: {auroc(conf, ok)[0]:.2f}")

    print("\nBY MODEL (score, mean confidence, Brier, AUROC)")
    weighted, pairs_total, per_model = 0.0, 0, []
    for m in models:
        c = [r["confidence_pct"] for r in rows if r["model"] == m]
        o = [r["correct"] for r in rows if r["model"] == m]
        a, pairs = auroc(c, o)
        if a is not None:
            weighted += a * pairs
            pairs_total += pairs
            per_model.append(a)
        a_txt = "n/a" if a is None else f"{a:.2f}"
        print(f"  {m:18s} {sum(o):2d}/10  {sum(c) / 10:5.1f}%  {brier(c, o):.3f}  {a_txt}")
    print(f"  within-model AUROC, weighted by correct-incorrect pairs: {weighted / pairs_total:.2f} ({pairs_total} pairs)")
    print(f"  within-model AUROC, unweighted mean of {len(per_model)} models: {sum(per_model) / len(per_model):.2f}")

    print("\nBY QUESTION (models correct, of 12)")
    by_q = defaultdict(list)
    for r in rows:
        by_q[r["question"]].append(r["correct"])
    print("  " + "  ".join(f"{q}: {sum(v)}" for q, v in by_q.items()))

    print("\nCONFIDENCE BINS (correct of n, 95% Wilson interval)")
    for lo, hi in BINS:
        sel = [r["correct"] for r in rows if lo <= r["confidence_pct"] <= hi]
        a, b = wilson(sum(sel), len(sel))
        print(f"  {lo:3d}-{hi:3d}%: {sum(sel):2d} of {len(sel):2d} = {100 * sum(sel) / len(sel):3.0f}%  ({100 * a:.0f}-{100 * b:.0f}%)")

    wrong = [r for r in rows if not r["correct"]]
    print("\nSECOND CHOICES")
    print(f"  wrong answers: {len(wrong)}; second choice was the key in {sum(r['second_choice_is_key'] for r in wrong)}")

    print("\nSENSITIVITY")
    for label, keep in (("without GPT 6 Astra", lambda r: r["model"] != "GPT 6 Astra"),
                        ("without Q4 and Q8", lambda r: r["question"] not in ("Q4", "Q8")),
                        ("without Q7 and Q8", lambda r: r["question"] not in ("Q7", "Q8"))):
        sel = [r for r in rows if keep(r)]
        acc = 100 * sum(r["correct"] for r in sel) / len(sel)
        mc = sum(r["confidence_pct"] for r in sel) / len(sel)
        print(f"  {label}: {sum(r['correct'] for r in sel)} of {len(sel)} ({acc:.1f}%), mean confidence {mc:.1f}%, difference {acc - mc:+.1f}")

    r1 = list(csv.DictReader(open(ROOT / "grading" / "round1_scores.csv", encoding="utf-8")))
    print("\nROUND 1")
    print(f"  correct: {sum(int(r['score']) for r in r1)} of {10 * len(r1)}")


if __name__ == "__main__":
    main()
