"""Held-out test of the stress input: Couette-Poiseuille flow with zero skin friction on one wall
(CP0; Coleman, Pirozzoli, Quadrio & Spalart 2017, three DNS codes; data/couette_poiseuille/).
Exact balance: tau(eta) = tau_w (1 - eta), eta = (y + h)/2h, zero AT the upper wall. Given Re = U_w h/nu,
predict the pressure gradient P = -(dP/dx) h/(rho U_w^2) at which the upper wall is frictionless:
tau_w = 2 h dP/dx -> u_tau/U_w = sqrt(2P);  the principle gives Delta U+ across the gap, = 2 U_w/u_tau.
Principle as for every parallel flow: tau/tau_w = 1 - eta (forcing-set), nearest-wall distance with
damping in local-stress units, constants frozen. Two readings of "nearest wall" are reported:
(a) nearest wall (the frictionless wall bounds the eddies like any wall),
(b) distance to the FPG wall only (the frictionless wall ignored except for no-slip).
    python validation/turbmom_couette_poiseuille.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import CONST
from turbmom.data import _numeric_rows

K, A, P_ = CONST["kappa"], CONST["A"], CONST["p"]


def dUplus(Re_tau, mode, n=20001):
    """Delta U+ across the gap for a given Re_tau = u_tau h / nu (gap = 2 Re_tau wall units)."""
    s = np.linspace(0, 1, n); eta = 0.5 * (1 - np.cos(np.pi * s))
    y = eta * 2 * Re_tau
    t = np.maximum(1 - eta, 1e-14)
    d = np.minimum(y, 2 * Re_tau - y) if mode == "a" else y
    l = K * d * (1 - np.exp(-d * np.sqrt(t) / A)) * t ** P_
    S = 2 * t / (1 + np.sqrt(1 + 4 * l**2 * t))
    return np.trapezoid(S, y)


T = _numeric_rows(Path(__file__).resolve().parents[1] / "data" / "couette_poiseuille" / "coleman2017_table1.dat")
# DNS pressure gradient for exactly zero APG stress: Re 3000: mean of codes; 6000: interpolate the C pair,
# and code A (exact zero); 12000: extrapolate the C pair
dns = {3000: [0.0044], 6000: [0.0037836, 0.0038240 + (0.0039440 - 0.0038240) * 3.4e-3 / (3.4e-3 + 1.5e-3)],
       12000: [0.0034514 + (0.0034514 - 0.0032894) * 1.6e-3 / (6.5e-3 - 1.6e-3)]}
lines = ["Re | P DNS (zero APG stress) | P model (a) nearest wall | err | P model (b) FPG wall only | err | Re_tau DNS model(a)"]
for Re, Pd in dns.items():
    out = []
    for mode in ("a", "b"):
        # Re = Re_tau * dU+/2 ; solve for Re_tau, then P = (u_tau/U_w)^2 / 2 = (Re_tau/Re)^2 / 2
        Rt = brentq(lambda R: R * dUplus(R, mode) / 2 - Re, 20, Re)
        out.append((0.5 * (Rt / Re) ** 2, Rt))
    pd = np.mean(Pd); rtd = np.sqrt(2 * pd) * Re
    lines.append(f"{Re} | {pd:.5f} (codes: {', '.join(f'{p:.5f}' for p in Pd)}) | {out[0][0]:.5f} | {100*(out[0][0]/pd-1):+.1f}% | "
                 f"{out[1][0]:.5f} | {100*(out[1][0]/pd-1):+.1f}% | {rtd:.0f} {out[0][1]:.0f}")
    print(lines[-1], flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
