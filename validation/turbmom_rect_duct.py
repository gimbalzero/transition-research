"""Rectangular ducts (held out): Vinuesa et al. DNS as tabulated in Fornari, Vinuesa et al.
(arXiv:1612.01108, Table II): Re_b = u_b h/nu (h = half-height) and perimeter-averaged Re_tau.
    AR = 1: Re_b 5693, Re_tau 342;  AR = 3: Re_b 5817, Re_tau 336;  channel: Re_b 6240, Re_tau 360.
Principle with the laminar stress field of the same forcing (Result 19), constants frozen.
Predicted Re_tau from Re_b (Re_b = Re_tau U_b+).
    python validation/turbmom_rect_duct.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.duct import solve_rect

CASES = [(1.0, 5693, 342), (3.0, 5817, 336)]
lines = ["AR | Re_b | Re_tau DNS | model | err | Cf err | grid ny"]
for AR, Reb, Rt in CASES:
    for ny in (80, 110):
        f = lambda R: R * solve_rect(R, AR, ny=ny)["Ub"] - Reb
        R = brentq(f, 0.85 * Rt, 1.15 * Rt, xtol=0.05)
        lines.append(f"{AR:.0f} | {Reb} | {Rt} | {R:.1f} | {100*(R/Rt-1):+.1f}% | {100*((R/Rt)**2-1):+.1f}% | {ny}")
        print(lines[-1], flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
