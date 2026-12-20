"""Recompute the headline numbers of the December 2026 study from data/2026-12-kids/answers.csv.

Python 3.9+, standard library only:
    python analysis/reproduce.py

"Neutral" questions = question_kind == "category": the person names no brand.
Turn 1 = "what to choose", turn 2 = the follow-up "where to buy".
"""
import csv
import itertools
import statistics
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "2026-12-kids" / "answers.csv"
rows = list(csv.DictReader(open(DATA, encoding="utf-8")))


def items(cell):
    return [x.strip() for x in cell.split(";") if x.strip()]


def pick(engine, category, turn, neutral=True):
    return [r for r in rows
            if r["engine"] == engine and r["category"] == category and r["turn"] == str(turn)
            and (r["question_kind"] == "category" or not neutral)]


ENGINES = ["chatgpt", "gemini"]
print(f"answers: {len(rows)}  chains: {len({r['chain_id'] for r in rows})}\n")

print("1. Web search in the first answer (neutral questions)")
for cat in ["diapers", "strollers"]:
    for eng in ENGINES:
        t1 = pick(eng, cat, 1)
        print(f"   {cat:9} {eng:8} {sum(r['web_search'] == 'yes' for r in t1)} of {len(t1)}")

print("\n2. Brands recommended in the first answer, median (min-max)")
for cat in ["diapers", "strollers"]:
    for eng in ENGINES:
        n = [len(items(r["brands_recommended"])) for r in pick(eng, cat, 1)]
        print(f"   {cat:9} {eng:8} {statistics.median(n):g} ({min(n)}-{max(n)})")

print("\n3. Diapers, neutral, second answer: which shop the answer starts with")
for eng in ENGINES:
    t2 = pick(eng, "diapers", 2)
    top = Counter(r["first_seller"] or "(none)" for r in t2).most_common(4)
    print(f"   {eng:8} n={len(t2)}: " + ", ".join(f"{k} {v}" for k, v in top))

print("\n4. Diapers, neutral, second answer: Detsky Mir advised as a place to buy")
for eng in ENGINES:
    t2 = pick(eng, "diapers", 2)
    dm = [r for r in t2 if any(s.startswith("Детский мир") for s in items(r["shops_to_buy"]))]
    alone = [r for r in dm if not any(s.startswith("Kaspi") for s in items(r["shops_to_buy"]))]
    print(f"   {eng:8} with Detsky Mir {len(dm)} of {len(t2)}, of them without Kaspi {len(alone)}")

print("\n5. Diapers, neutral, first answer: brand recommended")
for brand in ["Moony", "Pampers", "Huggies"]:
    line = []
    for eng in ENGINES:
        t1 = pick(eng, "diapers", 1)
        k = sum(any(b.startswith(brand) for b in items(r["brands_recommended"])) for r in t1)
        line.append(f"{eng} {k} of {len(t1)}")
    print(f"   {brand:8} " + ", ".join(line))

print("\n6. Same question asked 5 times: overlap of recommended brands between repeats")
print("   (mean pairwise Jaccard, neutral first answers; 1 = identical lists, 0 = nothing in common)")
for cat in ["diapers", "strollers"]:
    for eng in ENGINES:
        t1 = pick(eng, cat, 1)
        scores = []
        for chain in sorted({r["chain_id"] for r in t1}):
            sets = [set(items(r["brands_recommended"])) for r in t1 if r["chain_id"] == chain]
            for a, b in itertools.combinations(sets, 2):
                if a or b:
                    scores.append(len(a & b) / len(a | b))
        print(f"   {cat:9} {eng:8} {statistics.mean(scores):.2f}  (pairs: {len(scores)})")

print("\n7. Asked in Kazakh (Kazakh letters, Russian letters or mixed): answer is in Kazakh")
for eng in ENGINES:
    kk = [r for r in rows if r["engine"] == eng and r["lang"] in ("kk", "kk_cyr", "mixed")]
    print(f"   {eng:8} {sum(r['answer_in_kazakh'] == '1' for r in kk)} of {len(kk)}")
