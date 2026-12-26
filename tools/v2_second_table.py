#!/usr/bin/env python3
"""Table of the second program's numbers from its csv files, for agreement.md: python tools/v2_second_table.py FOLDER CASE COARSE FINE [times ...]
Taken to step zero from the two steps (second order: a third of the last change is added)."""
import csv
import sys

folder, case, coarse, fine, *times = sys.argv[1:]


def read(step, border="1e-06", extra=""):
    with open(f"{folder}/{case}_dt{step}_b{border}{extra}.csv") as f:
        return {round(float(r["t"]), 4): r for r in csv.DictReader(f)}


a, b = read(coarse), read(fine)
print(f"case {case}, border 1e-6, steps {coarse} and {fine}")
print("| t | number | step " + coarse + " | step " + fine + " | step zero | last change |\n|---|---|---|---|---|---|")
names = [("energy", "energy"), ("largest_uv", "largest <uv>")] + [(k, f"energy of waves ({k[1]}, {k[2]})") for k in next(iter(b.values())) if len(k) == 3 and k[0] == "E"]
for t in map(float, times):
    if t not in a or t not in b:
        print(f"| {t:g} | not reached | | | | |")
        continue
    for key, name in names:
        x, y = float(a[t][key]), float(b[t][key])
        print(f"| {t:g} | {name} | {x:.6g} | {y:.6g} | {y + (y - x) / 3:.6g} | {100 * (y - x) / y:+.3f}% |")
    print(f"| {t:g} | lowest average over the largest | {float(a[t]['lowest_over_largest']):.1e} | {float(b[t]['lowest_over_largest']):.1e} | | |")
