"""Held-out: Couette-Poiseuille with an interior zero-stress plane and friction on both walls
(Kuroda, Kasagi & Hirata DNS, data/couette_poiseuille_kkh). Forcing only: U_w delta/nu and
a = -(delta/(rho U_w^2)) dP/dx. Unknown fixed-wall stress tau_f solved so that U(2 delta) = U_w.
Local principle (wall ownership, Result 32) vs imported stress (Result 35, C frozen = 2.578).
Also the Wang-Zhang-Zhao 2026 annuli are NOT here (see turbmom_annulus*). Run from repo root."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import nonlocal_stress as NL

C_IMP = 2.578
CASES = {"CP1": (1800, 4.34e-3, 148, 79.0), "CP2": (2640, 1.86e-3, 152, 49.0), "CP3": (3000, 1.33e-3, 154, 17.7)}
s = np.linspace(0, 1, 6001); y = 1 - np.cos(np.pi * s)          # 0..2 (delta = 1), clustered at both walls


def Utop(tf, Re, a, C):
    r = NL.two_wall(y, tf - a * y, 1.0 / Re, C)
    return r["U"][-1], r


lines = ["case | Re_tau fixed: DNS local import | Re_tau moving: DNS local import | y(tau=0)/delta DNS model"]
for name, (Re, a, Rf, Rm) in CASES.items():
    out = []
    for C in (0.0, C_IMP):
        tf = brentq(lambda t: Utop(t, Re, a, C)[0] - 1.0, a * 1.001, 0.05, xtol=1e-12)
        _, r = Utop(tf, Re, a, C)
        out.append((np.sqrt(tf) * Re, np.sqrt(abs(tf - 2 * a)) * Re, tf / a))
    e = lambda m, d: f"{m:6.1f} ({100*(m/d-1):+5.1f}%)"
    lines.append(f"{name} | {Rf} {e(out[0][0], Rf)} {e(out[1][0], Rf)} | {Rm} {e(out[0][1], Rm)} {e(out[1][1], Rm)} | "
                 f"{ {'CP1':1.556,'CP2':1.813,'CP3':1.974}[name]} {out[0][2]:.3f}/{out[1][2]:.3f}")
    print(lines[-1], flush=True)
lines.append("(Re_tau ~ 150: the principle's known low-Re bias is about +5% in Re_tau, Result 23.)")
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
