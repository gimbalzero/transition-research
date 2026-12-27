"""Held-out rotation test: plane channel with spanwise system rotation (Brethouwer 2017, JFM,
arXiv:1612.00254, Table I; data/rotating_channel_dns/brethouwer2017_table1.dat), 37 cases,
Re_b = U_b h/nu = 3000-31600, Ro = 2 Omega h/U_b = 0-2.7.
Parallel flow: the total stress is linear, tau = tau_u - (tau_u + tau_s) y / 2 (unstable wall y = 0,
stable wall y = 2), whatever the rotation. Principle on each side of tau = 0 (Result 17 solver),
times Bradshaw's rotation factor 1/(1 + beta Ri), Ri = -2 Omega (U' - 2 Omega)/U'^2, with
beta = 2.299 frozen from the curved channel (Result 17b). Without the factor the model is
symmetric (Re_tau^u = Re_tau^s).
    python validation/turbmom_rotating_channel.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import fsolve, least_squares
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import CONST
from turbmom.data import _numeric_rows

K, A, P = CONST["kappa"], CONST["A"], CONST["p"]
BETA = 2.299


def solve(Re_b, Ro, beta, n=2000, outer=200, marginal=False):
    nu = 1.0 / Re_b; Om = 0.5 * Ro
    y = 1 - np.cos(np.linspace(0, np.pi, n))                    # 0..2
    F = np.ones(n)

    def profile(tu, ts, F):
        tau = tu - (tu + ts) * y / 2
        j0 = np.argmin(np.abs(tau)); near_u = np.arange(n) <= j0
        d = np.where(near_u, y, 2 - y); tw = np.where(near_u, tu, ts)
        t = np.maximum(np.abs(tau) / np.maximum(tw, 1e-30), 1e-12)
        l = K * d * (1 - np.exp(-d * np.sqrt(np.maximum(tw, 0) * t) / (nu * A))) * t**P * F
        g = 2 * tau / (nu + np.sqrt(nu**2 + 4 * l**2 * np.abs(tau)))
        if marginal:      # unstable side (tau > 0, same sign as Omega): shear never below 2 Omega
            g = np.where(tau > 0, np.maximum(g, 2 * Om), g)
        U = np.concatenate([[0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(y))])
        return U, g

    tw0 = (0.09 * (2 * Re_b) ** 0.88 / Re_b) ** 2
    x = np.array([tw0, tw0])
    for it in range(outer):
        res = lambda z: [profile(*z, F)[0][-1] * 10, np.trapezoid(profile(*z, F)[0], y) / 2 - 1]
        x = fsolve(res, x, xtol=1e-12)
        if np.max(np.abs(res(x))) > 1e-8:     # fsolve stalled: try scaled least squares, keep it only if it meets 1e-8
            x0 = np.maximum(np.abs(x), 1e-12)
            z = least_squares(lambda q: res(q * x0), np.ones(2), xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400).x * x0
            if np.max(np.abs(res(z))) <= 1e-8:
                x = z
        U, g = profile(*x, F)
        if beta == 0 or Ro == 0:
            break
        Ri = -2 * Om * (g - 2 * Om) / np.maximum(g**2, 1e-30)
        Fn = np.where(1 + beta * Ri <= 1 / 3, 3.0, np.clip(1 / np.maximum(1 + beta * Ri, 1e-3), 0.2, 3.0))
        if np.max(np.abs(Fn - F)) < 1e-6:
            break
        F = 0.8 * F + 0.2 * Fn
    if np.max(np.abs(res(x))) > 1e-8:          # the two conditions are not met: no number is printed
        return np.nan, np.nan, it + 1
    return np.sqrt(abs(x[0])) * Re_b, np.sqrt(abs(x[1])) * Re_b, it + 1


T = _numeric_rows(Path(__file__).resolve().parents[1] / "data" / "rotating_channel_dns" / "brethouwer2017_table1.dat")
VARIANTS = {"Ri": dict(beta=BETA), "Ri+marginal": dict(beta=BETA, marginal=True), "marginal": dict(beta=0.0, marginal=True)}
lines = ["Re_b   Ro   | Re_tau_u DNS  model err | Re_tau_s DNS  model err | Re_tau DNS model err | u_tau,u/u_tau,s DNS model | (beta = 0: Re_tau model err)"]
for Reb, Ro, Rt, Ru, Rs in T:
    u, s, its = solve(Reb, Ro, BETA)
    u0, s0, _ = solve(Reb, Ro, 0.0)
    rt = np.sqrt(0.5 * (u**2 + s**2)); rt0 = np.sqrt(0.5 * (u0**2 + s0**2))
    extra = ""
    for k_, kw in list(VARIANTS.items())[1:]:
        a_, b_, _ = solve(Reb, Ro, **kw)
        extra += f" | {k_}: not converged" if np.isnan(a_) else f" | {k_}: u {100*(a_/Ru-1):+6.1f}% s {100*(b_/Rs-1):+6.1f}% ratio {a_/b_:.2f}"
    lines.append(f"{Reb:6.0f} {Ro:4.2f} | {Ru:5.0f} {u:7.1f} {100*(u/Ru-1):+6.1f}% | {Rs:5.0f} {s:7.1f} {100*(s/Rs-1):+6.1f}% | "
                 f"{Rt:5.0f} {rt:7.1f} {100*(rt/Rt-1):+6.1f}% | {Ru/Rs:.2f} {u/s:.2f} | {100*(rt0/Rt-1):+6.1f}%" + (" (F not converged)" if its >= 200 else "") + extra)
    print(lines[-1], flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
