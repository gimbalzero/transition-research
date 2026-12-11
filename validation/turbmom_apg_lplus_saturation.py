"""Assumption test (data only): does the near-wall mixing length saturate with the pressure-gradient parameter p+?

Planner item apg-saturation-law asked for a saturating p+ damping of the near-wall length. Diagnostic for that
assumption, not evidence for any law. From the Bobke et al. 2017 APG LES profiles (data/apg_bl_dns), l+ =
sqrt(-uv+)/(dU+/dy+) at y+ 10 and 20, the van Driest A_eff that reproduces it (kappa 0.41), and the implied linear
constant B = (25.2/A_eff - 1)/p+, binned by p+ and split at x = 1100 (upstream / scored stations).
A saturating damping needs B to FALL with p+. Plain van Driest (no sqrt(tau) factor); see R81 for the model-relative
screen.

    python validation/turbmom_apg_lplus_saturation.py
"""
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1] / "data/apg_bl_dns"
K = 0.41; A0 = 25.2
rows = []
for c in ["b1n", "b2n", "m13n", "m16n", "m18n"]:
    d = np.load(ROOT / f"bobke2017_{c}.npz")
    x = d["x"]; Ue = d["Ue"]; ut = d["ut"]; nu = d["nu"]
    pp = -nu * Ue * np.gradient(Ue, x) / ut**3
    for j, i in enumerate(d["idx"]):
        if x[i] < 500:
            continue
        y = d["y"][j].astype(float); yp = y * ut[i] / nu[i]
        Up = d["U"][j] / ut[i]; uvp = d["uv"][j] / ut[i] ** 2
        with np.errstate(all="ignore"):
            lp = np.sqrt(np.clip(-uvp, 0, None)) / np.gradient(Up, yp)
        for yq in (10, 20):
            r = np.interp(yq, yp, lp) / (K * yq)
            A = -yq / np.log(1 - r)
            rows.append((x[i], pp[i], yq, A, (A0 / A - 1) / pp[i] if pp[i] > 0 else np.nan))
r = np.array(rows)
print("Bobke et al. 2017 APG LES, stations x >= 500; B = (25.2/A_eff - 1)/p+ (Kays-Crawford: 20.59)")
for yq in (10, 20):
    print("y+", yq)
    for lo, hi in [(0, .006), (.006, .010), (.010, .015), (.015, .020), (.020, .026), (.026, .04)]:
        for xr, lab in [((500, 1100), "x<1100"), ((1100, 2400), "x>=1100")]:
            m = (r[:, 2] == yq) & (r[:, 1] >= lo) & (r[:, 1] < hi) & (r[:, 0] >= xr[0]) & (r[:, 0] < xr[1])
            if m.sum():
                print(f"  p+ {lo:.3f}-{hi:.3f} {lab:8s} n={m.sum():2d} A_eff {r[m, 3].mean():5.1f}"
                      f"  B {np.nanmean(r[m, 4]):5.1f} [{np.nanmin(r[m, 4]):5.1f},{np.nanmax(r[m, 4]):5.1f}]")
