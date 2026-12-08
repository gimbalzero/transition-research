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


# --- the same test for Spalart-Allmaras (standard constants, d = distance to the nearest wall, as published)
from scipy.linalg import solve_banded
from turbmom import sa as SA


def sa_dUplus(Re_tau, n=801, iters=60000):
    s = np.linspace(0, 1, n); y = Re_tau * (1 - np.cos(np.pi * s))           # 0 .. 2 Re_tau, both walls
    eta = y / (2 * Re_tau); tau = 1 - eta
    d = np.maximum(np.minimum(y, 2 * Re_tau - y), 1e-12)
    dyf = np.diff(y); vol = np.empty(n); vol[1:-1] = 0.5 * (y[2:] - y[:-2]); vol[0] = vol[-1] = 1.0
    nu = SA.KAP * d * np.maximum(tau, 0) + 1e-3; nu[0] = nu[-1] = 0.0
    for it in range(iters):
        fv1 = SA._fv1(nu); nut = nu * fv1
        S = tau / (1 + nut); Sa = np.abs(S)
        fv2 = 1 - nu / (1 + nu * fv1)
        St = np.maximum(Sa + nu / (SA.KAP**2 * d**2) * fv2, 0.3 * Sa)
        r = np.minimum(nu / (np.maximum(St, 1e-12) * SA.KAP**2 * d**2), 10.0)
        gg = r + SA.CW2 * (r**6 - r); fw = gg * ((1 + SA.CW3**6) / (gg**6 + SA.CW3**6)) ** (1 / 6)
        P = SA.CB1 * St * nu; Dc = SA.CW1 * fw * nu / d**2
        C = SA.CB2 / SA.SIG * np.gradient(nu, y) ** 2
        kf = (1 + 0.5 * (nu[1:] + nu[:-1])) / SA.SIG / dyf
        dtl = 0.2 / (St + 1e-8)
        aw = np.zeros(n); ae = np.zeros(n); aw[1:-1] = kf[:-1] / vol[1:-1]; ae[1:-1] = kf[1:] / vol[1:-1]
        ab = np.zeros((3, n)); ab[1] = 1 / dtl + aw + ae + Dc; ab[2, :-1] = -aw[1:]; ab[0, 1:] = -ae[:-1]
        rhs = nu / dtl + P + C
        ab[1, 0] = 1; ab[0, 1] = 0; rhs[0] = 0; ab[1, -1] = 1; ab[2, -2] = 0; rhs[-1] = 0
        new = np.maximum(solve_banded((1, 1), ab, rhs), 0)
        if np.max(np.abs(new - nu) / (1 + nu)) < 1e-11:
            nu = new; break
        nu = new
    S = tau / (1 + nu * SA._fv1(nu))
    return np.trapezoid(S, y)


lines.append("Spalart-Allmaras (standard, nearest-wall distance): P model, err")
for Re, Pd in dns.items():
    Rt = brentq(lambda R: R * sa_dUplus(R) / 2 - Re, 0.6 * np.sqrt(2 * np.mean(Pd)) * Re, 1.3 * np.sqrt(2 * np.mean(Pd)) * Re, xtol=0.2)
    pm = 0.5 * (Rt / Re) ** 2
    lines.append(f"{Re} | SA {pm:.5f} | {100*(pm/np.mean(Pd)-1):+.1f}%")
    print(lines[-1], flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
