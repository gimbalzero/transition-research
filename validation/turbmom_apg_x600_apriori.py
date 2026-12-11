"""Assumption test (data only): is the APG x = 600 C_f failure local near-wall physics or inflow/history?

blame.json labelled the five APG x = 600 rows "inflow/history" (every closure fails there after the x = 347 inflow).
This evaluates the principle's near-wall length a priori on the LES profile at each station itself (no march, no
inflow): S from l and the LES total stress, integrated deficit of U+ over y+ <= 100, as a drag proxy -2 dU+/Ue+.
Same F0 (principle) and F1 (Kays-Crawford A/(1 + 20.59 p+)) forms as validation/turbmom_apg_damping_apriori_r81.py,
extended to stations from x = 347. If the proxy at x = 600 equals the marched principle error there
(validation/turbmom_scorecard_k.log), the failure is local, not inflow memory.

    python validation/turbmom_apg_x600_apriori.py
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.principle import CONST as K  # noqa: E402


def l_form(yp, tau, eta, pp, kc):
    t = np.maximum(tau, 1e-12); A = K["A"] / (1 + 20.59 * max(pp, 0)) if kc else K["A"]
    F = np.minimum(t ** K["p"], np.maximum(1 - eta / K["c"], 0))
    return K["kappa"] * yp * (1 - np.exp(-yp * np.sqrt(t) / A)) * F


def S_of_l(l, t):
    t = np.maximum(t, 0); return 2 * t / (1 + np.sqrt(1 + 4 * l**2 * t))


print("K:", {k: K[k] for k in ("kappa", "A", "p", "c")})
for c in ["b1n", "b2n", "m13n", "m16n", "m18n"]:
    d = np.load(ROOT / f"data/apg_bl_dns/bobke2017_{c}.npz")
    x = d["x"].astype(float); nu = float(d["nu"][0]); ut = d["ut"].astype(float); Ue = d["Ue"].astype(float)
    pp = -nu * Ue * np.gradient(Ue, x) / ut**3
    line = c + ":"
    for j, i in enumerate(d["idx"]):
        X = x[i]
        if not any(abs(X - t) < 8 for t in (347, 400, 450, 500, 550, 600, 650, 700, 800, 900, 1000, 1200, 1500, 1800, 2100, 2300)):
            continue
        y = d["y"][j].astype(float); u = d["U"][j].astype(float); uv = d["uv"][j].astype(float)
        yp = y * ut[i] / nu; Up = u / ut[i]; uvp = uv / ut[i] ** 2; Sp = np.gradient(Up, yp); tau = Sp - uvp
        Re = d["delta99"][i] * ut[i] / nu; m = (yp > 0) & (yp <= 1.3 * Re)
        yp, Up, uvp, Sp, tau = yp[m], Up[m], uvp[m], Sp[m], tau[m]; eta = yp / Re
        ue = float(np.interp(d["delta99"][i], y, u)) / ut[i]; w = yp <= 100
        out = []
        for kc in (0, 1):
            l = l_form(yp, tau, eta, pp[i], kc); dU = np.trapezoid((S_of_l(l, tau) - Sp)[w], yp[w]); out.append(-200 * dU / ue)
        line += (f"\n   x={X:6.0f} p+={pp[i]:.4f} Ret={Re:4.0f} beta={d['beta'][i]:.2f}"
                 f"  drag proxy F0 {out[0]:+6.1f}%  F1(KC) {out[1]:+6.1f}%")
    print(line)
