"""Curved channel with one curvature term added to the principle: Bradshaw's (1969)
gradient Richardson number for streamline curvature,
    Ri = 2 (U/r) (dU/dr + U/r) / (dU/dr - U/r)^2    (> 0 stable, < 0 unstable: Rayleigh)
    l -> l * F(Ri),  F = 1/(1 + beta Ri)  (clipped to [0.2, 3])
beta is fitted on ONE case (Rc/H = 10, Re_b = 40000, both walls) and frozen for the other 19.
    python validation/turbmom_curved_channel_ri.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import fsolve, minimize_scalar
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import CONST
from turbmom.data import _numeric_rows

D = Path(__file__).resolve().parents[1] / "data" / "curved_channel_dns"
K, A, P = CONST["kappa"], CONST["A"], CONST["p"]


def solve(Rc, Re_b, beta, n=2000, outer=60):
    nu = 1.0 / Re_b
    ri, ro = Rc - 0.5, Rc + 0.5
    y = 0.5 * (1 - np.cos(np.linspace(0, np.pi, n))); r = ri + y
    F = np.ones(n)

    def profile(a, b, F):
        tau = a * r + b / r**2
        twi, two = abs(tau[0]), abs(tau[-1])
        j0 = np.argmin(np.abs(tau))
        near_i = np.arange(n) <= j0
        d = np.where(near_i, y, 1 - y); tw = np.where(near_i, twi, two)
        t = np.maximum(np.abs(tau) / tw, 1e-12)
        l = K * d * (1 - np.exp(-d * np.sqrt(tw * t) / (nu * A))) * t**P * F
        g = 2 * tau / (nu + np.sqrt(nu**2 + 4 * l**2 * np.abs(tau)))
        ur = np.concatenate([[0], np.cumsum(0.5 * (g[1:] / r[1:] + g[:-1] / r[:-1]) * np.diff(r))])
        return r * ur, tau, g

    M = np.array([[ri, 1 / ri**2], [ro, 1 / ro**2]])
    tw0 = 0.5 * 0.073 * (Re_b / 2) ** -0.25
    x = np.linalg.solve(M, [tw0, -tw0])
    for it in range(outer):
        x = fsolve(lambda z: [profile(*z, F)[0][-1], np.trapezoid(profile(*z, F)[0], y) - 1], x, xtol=1e-12)
        U, tau, g = profile(*x, F)
        if beta == 0:
            break
        Ri = 2 * (U / r) * (g + 2 * U / r) / np.maximum(g**2, 1e-30)   # dU/dr + U/r = g + 2U/r
        Fn = np.clip(1 / np.maximum(1 + beta * Ri, 1e-3), 0.2, 3.0)
        Fn = np.where(1 + beta * Ri <= 0, 3.0, Fn)
        if np.max(np.abs(Fn - F)) < 1e-6:
            break
        F = 0.7 * F + 0.3 * Fn
    return abs(tau[0]), abs(tau[-1])


def dns(R, Re):
    a = _numeric_rows(D / f"R{R}_Re{Re}_stats_out.dat")
    return abs(a[0, 9]) / Re, abs(a[-1, 9]) / Re


Rc = lambda R: 40.5 if R == 40 else float(R)
ti, to = dns(10, 40000)
cost = lambda b: sum(np.log(m / d) ** 2 for m, d in zip(solve(10.0, 40000, b), (ti, to)))
beta = minimize_scalar(cost, bounds=(0, 20), method="bounded", options=dict(xatol=1e-3)).x
lines = [f"beta fitted on Rc/H=10, Re_b=40000: {beta:.3f}",
         "Rc/H  Re_b   | convex err (beta=0 -> fitted) | concave err | concave/convex DNS model"]
print(lines[0], flush=True)
for R in (40, 20, 10, 6, 3):
    for Re in (10000, 20000, 40000, 87000):
        di, do = dns(R, Re)
        i0, o0 = solve(Rc(R), Re, 0.0)
        i1, o1 = solve(Rc(R), Re, beta)
        lines.append(f"{Rc(R):5.1f} {Re:6d} | {100*(i0/di-1):+6.1f}% -> {100*(i1/di-1):+6.1f}% | "
                     f"{100*(o0/do-1):+6.1f}% -> {100*(o1/do-1):+6.1f}% | {do/di:.2f} {o1/i1:.2f}")
        print(lines[-1], flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
