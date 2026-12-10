"""Result 94, table 2a (reports/turbmom_results/R94.md): ducts in treatment (W) (klwidth form d7, k to the wall,
y* damping), bulk-velocity error % for core coefficient a on W (wfac) = 0.707, 0.85, 1.0, 1.2, for the D7 pair
(L_eps = 2L) and the D23 pair (eps_cap 1: L_eps cap aW). Friction mode, grids 800 / 1600.
Primary rows: D22's set (Re_tau >= 500); channel 180 and pipe 496 listed separately.
python validation/turbmom_r94_ducts.py > validation/turbmom_r94_ducts.log"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np
from turbmom import klwidth as K, data as DT

AS = (2 ** -0.5, 0.85, 1.0, 1.2)
prof = DT.by_name(DT.load_all())
rows = [(nm, p) for nm, p in prof.items() if p.geometry in ("channel", "pipe")]
for lab, ec in (("D7 pair (L, 2L)", None), ("D23 pair (eps_cap 1)", 1.0)):
    print(f"{lab}: bulk-velocity error %, grid 800 / 1600, a = " + ", ".join(f"{a:.3f}" for a in AS))
    worst = 0.0; rng = {a: [] for a in AS}
    for nm, p in rows:
        ref = float(p.bulk()); cells = []
        for a in AS:
            e = [100 * (K.solve(p.geometry, p.Re_tau, "tau", n=n, form="d7", nexp=2.0, eps_cap=ec, wfac=a)["Ub_plus"] / ref - 1)
                 for n in (800, 1600)]
            worst = max(worst, abs(e[1] - e[0]))
            cells.append(f"{e[0]:+6.2f}/{e[1]:+6.2f}")
            if p.Re_tau >= 500:
                rng[a].append(e[1])
        tag = "" if p.Re_tau >= 500 else "  (not in D22's set)"
        print(f"  {nm:12s} " + "  ".join(cells) + tag)
    print(f"  largest grid difference {worst:.3f} points")
    for g in ("channel", "pipe"):
        sel = [i for i, (nm, p) in enumerate([r for r in rows if r[1].Re_tau >= 500]) if p.geometry == g]
        print(f"  range {g:8s} (Re_tau >= 500, grid 1600): " + "  ".join(
            f"a {a:.3f}: {min(rng[a][i] for i in sel):+.2f} to {max(rng[a][i] for i in sel):+.2f}" for a in AS))
    print()
