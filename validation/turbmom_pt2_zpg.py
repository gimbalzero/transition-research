"""principle-pt2 implementation cross-check, zero-pressure-gradient flat plate (derivation D87 reduction (iii), thin 2-D
layer against the 1-D march; requirement R11). Implementation checks only: not a scored row, not evidence for the law.

The plate is the v8 ZPG row (reports/turbmom_ops/v8/plan.md section 3): nu = 1, U_e = 1, x in [0, 3e6] from the in-house
Re_theta 677 inflow (DNS u, v = 0), y in [0, 2e5], no-slip wall for the whole bottom, pressure outlet; G1 = 192 x 96 cells
(first cell 10, x geometric from 1500) and G2 = 384 x 192 (nested). Three solvers run the same rule (D87 sections 4, 12-15,
principle-c1, g* = 2/3; inflow, outflow and top are 'stream' by type, D87 section 12.5):
  1-D   `sigma.march(closure='principle', edge_anchor='lobe')` (scorecard `principle_lea`: item 9' is PT2's 1-D reduction);
  2-D   rans2d with the closure `rans2d.PT2`, refreshed every 10 outer iterations, top and right pressure outlets;
  SU2   8.5.0 patched 0001-0003, route (a): chunks of 1000 iterations (CFL 1000) alternate with `turbmom.pt2` writing l
        into the restart's Nu_Tilde column (tools/su2_pt2_run.py); top is MARKER_FAR; G2 starts from the converged G1.
C_f = 2 tau_w / U_e^2 at the nine scored momentum-thickness stations (theta from the column's own U_e, as the v8 rows).
The SU2 and rans2d numbers are read from the committed files in reports/turbmom_ops/pt2_su2/ (CI has neither SU2 nor the
hours the plate takes); the 1-D march is computed here. Levels: AGREE <= 0.5 %, CLOSE <= 2 %, DIFFER > 2 % (v8 plan
section 5); two-grid change <= 2 % (project rule). No band is frozen for this row in D87; these are reported, not pass/fail.
    python validation/turbmom_pt2_zpg.py -> .log
"""
import csv
import os
import re
import sys

import numpy as np

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from turbmom import scorecard as SC  # noqa: E402
from turbmom import sigma as SG  # noqa: E402

OUT = os.path.join(ROOT, "reports", "turbmom_ops", "pt2_su2")
RT = [1006.534, 1420.96, 2000.703, 2536.827, 3031.843, 3273.634, 3626.304, 3969.154, 4061.378]


def num(v):  # the rans2d runner wrote numpy reprs ("np.float64(0.004)")
    return float(re.sub(r"^np\.float64\((.*)\)$", r"\1", v))


def stations(path):
    rows = list(csv.DictReader(open(path)))
    return np.array([num(r["cf"]) for r in rows]), rows[0]


def verdict(d):
    d = abs(d)
    return "AGREE" if d <= 0.5 else ("CLOSE" if d <= 2.0 else "DIFFER")


_, y, u0, _, _, _ = SC._zpg_inflow()
h, _ = SG.march(y, u0, 1e12, "wall", 1.0, dx_frac=0.02, stop=lambda r: r is not None and r["theta"] > 4100,
                closure="principle", const={"edge_anchor": "lobe"})
th = np.array([r["theta"] for r in h]); cf1 = np.array([2 * r["tw"] for r in h])
c1 = np.array([np.interp(r, th, cf1) for r in RT])
s1, m1 = stations(os.path.join(OUT, "pt2_zpg_2d_G1.csv")); s2, m2 = stations(os.path.join(OUT, "pt2_zpg_2d_G2.csv"))
r1, k1 = stations(os.path.join(OUT, "pt2_rans2d_zpg_G1.csv")); r2, k2 = stations(os.path.join(OUT, "pt2_rans2d_zpg_G2.csv"))
print("principle-pt2 cross-check, ZPG plate from Re_theta 677: C_f at the nine scored Re_theta; implementation check, not a scored row")
print("constants principle-c1 (kappa 0.401, A 25.2, p 0.639, q 0.352, c 1.118), g* = 2/3")
print(f"1-D march (principle_lea, dx_frac 0.02): {len(h)} steps to Re_theta {th[-1]:.1f}")
for nm, m in (("SU2 2-D G1", m1), ("SU2 2-D G2", m2), ("rans2d G1", k1), ("rans2d G2", k2)):
    print(f"{nm}: {int(m['cells'])} cells, {int(m['iterations'])} iterations, stop: {m['stop'].split(':')[0]}; theta at the last column "
          f"{float(m['theta_end']):.1f}" + (f"; spanwise non-uniformity n/a" if False else ""))
print("rans2d spread (max - min of the last 5 blocks of 50, relative), per station: G1 "
      + " ".join(f"{100 * num(r['spread']):.2f}" for r in csv.DictReader(open(os.path.join(OUT, 'pt2_rans2d_zpg_G1.csv')))) + " %; G2 "
      + " ".join(f"{100 * num(r['spread']):.2f}" for r in csv.DictReader(open(os.path.join(OUT, 'pt2_rans2d_zpg_G2.csv')))) + " %")
print("SU2 stop: both grids ended at maxiter (the driver's C_f(x) change < 1e-6 per chunk test was not met: the change sat at 4e-4 to 1.5e-3, "
      "the ambient l toggling); the C_f(4061) read-out of each was stable to 4e-6 (G1, last 5000 iterations) and 2e-4 per chunk (G2, last chunks)")
print()
print("  Re_theta      1-D    SU2 G1    SU2 G2  rans2d G1 rans2d G2")
for k, r in enumerate(RT):
    print(f"  {r:8.1f}  {c1[k]:.6f}  {s1[k]:.6f}  {s2[k]:.6f}  {r1[k]:.6f}  {r2[k]:.6f}")
print()
pc = lambda a, b: 100.0 * (a / b - 1.0)  # noqa: E731


def row(label, a, b):
    d = pc(a, b)
    print(f"{label:34s} max {np.max(np.abs(d)):6.3f} %  mean {np.mean(np.abs(d)):6.3f} %  at Re_theta 4061 {d[-1]:+7.3f} %  -> {verdict(np.max(np.abs(d)))}")


print("Two-grid change (G2 against G1; project rule: within 2 %)")
row("SU2", s2, s1)
row("rans2d", r2, r1)
print("Solver against solver on the finest grid (levels AGREE 0.5 %, CLOSE 2 %)")
row("SU2 G2 against rans2d G2", s2, r2)
row("SU2 G2 against the 1-D march", s2, c1)
row("rans2d G2 against the 1-D march", r2, c1)
