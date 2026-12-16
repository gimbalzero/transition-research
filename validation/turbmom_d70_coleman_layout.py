"""Exposure record (D73 rev 3, judge report 3 finding 1): reproduces the ad-hoc, uncommitted layout prints this line made
during D70 rev 1 row choice and rev 3 (2026-12-15; print 1 declared in words at D70 rev 1 §8, cd8419f) on the Coleman, Rumsey & Spalart (2018) surface files, Cases A, B and C.
SURFACE LAYOUT ONLY: x, delta99.5, Re_theta (U_inf-based), U~e, dU~e/dx (np.gradient on the surface grid, edge_order 1,
as printed then) and, for Case C, Lambda = -(delta*/U~e) dU~e/dx with its 6-delta rise and the distance int dx/delta99.5
from the inflow.  No C_f, no column profile, no model quantity.  The original prints were tool calls in the session,
not committed; this script recomputes the same numbers so that the exposure is on the record.
    python validation/turbmom_d70_coleman_layout.py   -> .log
"""
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "data" / "separation_bubble_coleman2018"))
import read_crs  # noqa: E402

print("Print 1 (D70 rev 1, row choice): x, delta99.5, Re_theta, U~e, dU~e/dx")
for c in "ABC":
    s = read_crs.surface(c); x = s["x"]; dU = np.gradient(s["Ue"], x)
    print(f"{c} x range {x.min():.2f} {x.max():.2f}")
    for xt in (-8, -6, -5, -4, -3, -2.5, -2, 0.5, 1, 1.5, 2, 3, 4):
        if x.min() <= xt <= x.max():
            i = int(np.argmin(abs(x - xt)))
            print(f"  x {xt:5.1f} d995 {s['d995'][i]:.4f} Rth {s['Rtheta'][i]:6.0f} Ue {s['Ue'][i]:.4f} dUe/dx {dU[i]:+.4f}")
print("Print 2 (D70 rev 3, Case C only): Lambda, its 6-delta rise, d995, Re_theta, distance from the inflow")
s = read_crs.surface("C"); x = s["x"]; L = -(s["dstar"] / s["Ue"]) * np.gradient(s["Ue"], x); d = s["d995"]
dist = np.concatenate([[0], np.cumsum(np.diff(x) / (0.5 * (d[1:] + d[:-1])))])
for xt in (-4.0, -3.0, -2.0, -1.636):
    i = int(np.argmin(abs(x - xt))); xb = x[i] - 6 * d[i]
    print(f"  x {x[i]:.3f} Lambda {L[i]:.4f} dLambda6 {L[i] - np.interp(xb, x, L):+.4f} d995 {d[i]:.3f} Rth {s['Rtheta'][i]:.0f} dist {dist[i]:.1f}")
