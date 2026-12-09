"""Held-out: Couette-Poiseuille with zero skin friction on one wall (Cheng, Pullin, Samtaney & Luo 2023, Table 1),
Re = 4000 ... 10^10. Wall ownership (Result 32): the frictionless wall owns nothing; the stressed wall owns the whole
gap 2h with tau = 1 - y/(2h). In the stressed wall's frame the other wall moves at 2 Uc. Given Re_tau,t the principle
(constants frozen) gives U+(y+); then Re_c = Re_tau,t * dU+/2, Re_M = -Re_c + (1/2) int U+ dy+, Re = |(Re_c, Re_M)|,
theta = atan(Re_M/Re_c). Solve Re_tau,t for each tabulated Re; compare Re_tau,t and theta_c. Run from repo root."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import length

T = np.loadtxt(Path(__file__).resolve().parents[1] / "data/couette_poiseuille_cheng2023/cheng2023_table1.dat",
               dtype=str, comments="#")


def model(Rt, n=40001):
    L = 2 * Rt
    y = np.concatenate([[0.0], np.geomspace(1e-3, L, n)])
    tau = np.maximum(1 - y / L, 0.0)
    l = length(y, tau)
    S = 2 * tau / (1 + np.sqrt(1 + 4 * l**2 * tau))
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
    Rec = Rt * U[-1] / 2
    ReM = -Rec + 0.5 * np.trapezoid(U, y)
    return np.hypot(Rec, ReM), np.degrees(np.arctan2(ReM, Rec))


lines = ["Re | method | Re_tau,t ref model err | theta_c ref model diff(deg)"]
for Re, meth, Rtr, thr in T:
    Re, Rtr, thr = float(Re), float(Rtr), float(thr)
    if Re < 4000:
        continue                                    # laminar / incipient (Re <= 1000): outside a turbulence model
    Rt = brentq(lambda R: model(R)[0] - Re, 0.3 * Rtr, 3 * Rtr, xtol=1e-6 * Rtr)
    th = model(Rt)[1]
    lines.append(f"{Re:.0e} | {meth} | {Rtr:.4g} {Rt:.4g} {100*(Rt/Rtr-1):+.1f}% | {thr:.1f} {th:.2f} {th-thr:+.2f}")
    print(lines[-1], flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
