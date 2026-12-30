"""Diagnosis on a SEEN flow, no verdict: energy that the waves below k = 1.5 lose because of the carriers (with carriers less without), draws, form, pairs.
python low_waves.py VALUES.json    (run in the repository, with origin/claude/kaneda-shear fetched)
Closures: 1.5 (u2 - band) of the R0 logs at 362b2bd4b; this holds what lies above k = 10 too (small).  Draws: bands 1/6-1/3 and 1/3-1.5; the waves exactly at 1/6 enter with half weight,
so half of their energy is missing.  Lower figure: that half loses nothing; upper: it loses the same share as the rest.  Viscosity's part, 1.5 V^2 (1 - exp(-2 nu k^2 t)), is taken off everywhere."""
import json
import math
import re
import subprocess
import sys

v = json.load(open(sys.argv[1]))


def low(c, V):
    p = f"362b2bd4b:reports/turbmom_ops/push/kaneda-shear/programs/logs/exam/R0_{c}_V{V}.log"
    t = subprocess.run(["git", "show", p], capture_output=True, text=True, check=True).stdout
    return {float(a): 1.5 * (float(b) - float(d)) for a, b, d in re.findall(r"^([\d.]+) u2 ([\d.]+) band ([\d.]+)", t, re.M)}


for V in (1, 3):
    f = lambda U, j: sum(v[f"E_{b}_V{U}"][j] for b in ("0.17_0.33", "0.33_1.50"))
    e0 = 1.5 * V * V
    start = f(V, 0) - f(0, 0)
    for t in (0.8, 1.2):
        j, vis = round(t / 0.02), e0 * (1 - math.exp(-2 * 0.03 * 0.0677 * t))
        loss = start - (f(V, j) - f(0, j))
        lo, hi = loss - vis, loss * e0 / start - vis
        print(f"V {V} t {t}: draws {lo:.4f} to {hi:.4f}", end="")
        for c in ("form", "pairs"):
            x = e0 - (low(c, V)[t] - low(c, 0)[t]) - vis
            print(f" | {c} {x:.4f} = {x / hi:.0%} to {x / lo:.0%} of the draws", end="")
        print()
