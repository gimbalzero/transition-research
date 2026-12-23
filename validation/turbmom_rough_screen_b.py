"""Screen S-ROUGH-B: transition laws against cubes in a channel (Abderrahaman-Elena et al. 2019, Table 1, collocated).

The line was committed before the data were opened (reports/turbmom_ops/b1d/screen_rough_plan.md, 123cde5): one free factor f on
k_s per law, least squares on C06 to C24; a law fails if a residual exceeds 0.3 or f leaves 0.8 to 1.25.  Screen-grade.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_rough_laws import CUBES, LAWS, cube  # noqa: E402

DATA = Path(__file__).resolve().parents[1] / "data/rough_wall_cubes_abderrahaman2019/table1_collocated.csv"
LIMIT, RANGE = 0.3, (0.8, 1.25)
data = {r["case"]: float(r["dU_plus"]) for r in csv.DictReader(open(DATA))}
used = [c for c in CUBES if c != "C36"]


def residuals(law, f, cases=used):
    return np.array([cube(c, law, f) - data[c] for c in cases])


print("predicted minus source Delta U+; C36 is printed only")
print("law         f     " + "".join(f"{c:>8s}" for c in used) + "   (C36)   largest  verdict")
for name, law in LAWS.items():
    grid = np.geomspace(0.3, 3.0, 47)
    i = int(np.argmin([np.sum(residuals(law, f) ** 2) for f in grid]))
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    best = minimize_scalar(lambda f: np.sum(residuals(law, f) ** 2), bounds=(lo, hi), method="bounded",
                           options=dict(xatol=1e-6)).x
    for f, tag in ((1.0, "as given"), (best, None)):
        e = residuals(law, f)
        big = float(np.max(np.abs(e)))
        if tag is None:
            ok = big <= LIMIT and RANGE[0] <= f <= RANGE[1]
            tag = ("passes" if ok else "FAILS") + f"; with 0.05 rounding in its favour {big - 0.05:.2f}"
        print(f"{name:10s} {f:.3f}  " + "".join(f"{x:+8.2f}" for x in e)
              + f"  {residuals(law, f, ['C36'])[0]:+6.2f}  {big:7.2f}  {tag}")

print("\nPost hoc (not in the plan): share of the fully rough line reached, xi = Delta U+ / [ln(k_s+)/kappa + B0 - 8.5]")
import math  # noqa: E402

from turbmom_rough_laws import B0, K, R  # noqa: E402

print("case    k_s+   line   source xi   sand's xi")
for c, (_, k) in CUBES.items():
    b = math.log(k) / K + B0 - R.BS
    print(f"{c} {k:7.1f} {b:7.2f} {data[c] / b:9.2f} {R.sand(k, B0) / b:11.2f}")
