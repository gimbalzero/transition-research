"""A two-constant curvature law, F = (1 + beta Ri)^(-m), calibrated on TWO curved-channel cases
(r_c/H = 40.5 and 10, Re_b = 40000; both walls) and then frozen for the other 18 curved-channel
cases and the 29 rotating-pipe cases. Result 17/20 showed the linear law (m = 1) is too weak at
small Ri (weak curvature) and too strong at large Ri (fast rotation).
    python validation/turbmom_curvature_law.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import fsolve, minimize
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import CONST
from turbmom.data import _numeric_rows
from turbmom import rans1d
from turbmom.principle import length
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
K, A, P = CONST["kappa"], CONST["A"], CONST["p"]


def Fcurv(Ri, beta, m):
    return np.clip(np.maximum(1 + beta * Ri, 0.05) ** (-m), 1e-3, 3.0)


def curved(Rc, Re_b, beta, m, n=1500, outer=80):
    nu = 1.0 / Re_b; ri, ro = Rc - 0.5, Rc + 0.5
    y = 0.5 * (1 - np.cos(np.linspace(0, np.pi, n))); r = ri + y; F = np.ones(n)
    def profile(a, b, F):
        tau = a * r + b / r**2; twi, two = abs(tau[0]), abs(tau[-1])
        j0 = np.argmin(np.abs(tau)); near_i = np.arange(n) <= j0
        d = np.where(near_i, y, 1 - y); tw = np.where(near_i, twi, two)
        t = np.maximum(np.abs(tau) / tw, 1e-12)
        l = K * d * (1 - np.exp(-d * np.sqrt(tw * t) / (nu * A))) * t**P * F
        g = 2 * tau / (nu + np.sqrt(nu**2 + 4 * l**2 * np.abs(tau)))
        ur = np.concatenate([[0], np.cumsum(0.5 * (g[1:] / r[1:] + g[:-1] / r[:-1]) * np.diff(r))])
        return r * ur, tau, g
    M = np.array([[ri, 1 / ri**2], [ro, 1 / ro**2]]); tw0 = 0.5 * 0.073 * (Re_b / 2) ** -0.25
    x = np.linalg.solve(M, [tw0, -tw0])
    for it in range(outer):
        x = fsolve(lambda z: [profile(*z, F)[0][-1], np.trapezoid(profile(*z, F)[0], y) - 1], x, xtol=1e-12)
        U, tau, g = profile(*x, F)
        Ri = 2 * (U / r) * (g + 2 * U / r) / np.maximum(g**2, 1e-30)
        Fn = Fcurv(Ri, beta, m)
        if np.max(np.abs(Fn - F)) < 1e-6:
            break
        F = 0.7 * F + 0.3 * Fn
    return abs(tau[0]), abs(tau[-1])


def cc_dns(R, Re):
    a = _numeric_rows(ROOT / "data/curved_channel_dns" / f"R{R}_Re{Re}_stats_out.dat")
    return abs(a[0, 9]) / Re, abs(a[-1, 9]) / Re


UB_SWEEPS = 40       # swirl/bulk-velocity sweeps (6 before 2026-12-19: every swirl call ended there unconverged)
PIPE_TOL = 1e-8      # residual of the final rans1d solve, max |tau/(1 + nu_t) - S|


def pipe(Reb, N, beta, m, Q=0.352):
    """Friction factor and whether it is a converged solution: the final bulk-velocity fixed point met its 1e-6 test
    and the final rans1d solve its equation to PIPE_TOL. With the swirl factor, rans1d.solve does not converge at
    N 0.25-1 (it cycles; residual 0.02-0.55), so those friction factors are not solutions and depend on the
    machine's rounding (reports/turbmom_ops/nightly_drift.md, P4)."""
    sw = (lambda r: N * r) if N > 0 else None
    def ub(Re):
        u = 0.5 * Reb / Re
        fp_ok = False
        for _ in range(UB_SWEEPS):
            def cl(yp, eta, S, ctx, u=u):
                l = length(yp, ctx["tau"], "pipe", eta, None, dict(q=Q))
                if sw is not None:
                    rr = np.maximum(1 - eta, 1e-6); r = rr * Re; V = sw(rr) * u
                    dV = np.gradient(V, r)
                    Ri = 2 * (V / r**2) * (V + r * dV) / (S**2 + (dV - V / r) ** 2 + 1e-30)
                    l = l * Fcurv(Ri, beta, m)
                return l**2 * np.abs(S)
            s = rans1d.solve(cl, "pipe", Re, yp=rans1d.grid(Re, n=300))
            if abs(s["Ub"] - u) < 1e-6 * s["Ub"]:
                fp_ok = True
                break
            u = s["Ub"]
        s["ok"] = fp_ok and float(np.max(np.abs(s["tau"] / (1 + s["nut"]) - s["S"]))) < PIPE_TOL
        return s
    Re = brentq(lambda R: 2 * R * ub(R)["Ub"] - Reb, 40, Reb / 20, xtol=1e-5)
    s = ub(Re)
    return 8 / s["Ub"] ** 2, s["ok"]


Rc = lambda R: 40.5 if R == 40 else float(R)
cal = [(40, 40000), (10, 40000)]
def cost(p):
    beta, m = np.exp(p[0]), np.exp(p[1])
    c = 0
    for R, Re in cal:
        di, do = cc_dns(R, Re); mi, mo = curved(Rc(R), Re, beta, m)
        c += np.log(mi / di) ** 2 + np.log(mo / do) ** 2
    return c
opt = minimize(cost, [np.log(4.0), np.log(0.6)], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-6, maxiter=200))
beta, m = np.exp(opt.x)
lines = [f"calibrated on curved channel r_c/H = 40.5 and 10 at Re_b = 40000: beta = {beta:.3f}, m = {m:.3f} (cost {opt.fun:.2e})",
         "\nCurved channel (held out except the two calibration cases): convex err, concave err, ratio DNS/model"]
print(lines[0], flush=True)
for R in (40, 20, 10, 6, 3):
    for Re in (10000, 20000, 40000, 87000):
        di, do = cc_dns(R, Re); mi, mo = curved(Rc(R), Re, beta, m)
        tag = "  (calibration)" if (R, Re) in cal else ""
        lines.append(f"{Rc(R):5.1f} {Re:6d}  {100*(mi/di-1):+6.1f}%  {100*(mo/do-1):+6.1f}%   {do/di:.2f} {mo/mi:.2f}{tag}")
        print(lines[-1], flush=True)
lines.append("\nRotating pipe (all held out): friction-factor error and drag reduction, solid swirl")
summ = {}
for row in _numeric_rows(ROOT / "data/rotating_pipe_dns/summary_all_cases.dat"):
    summ.setdefault((round(row[1]), row[2]), row)
base = {}
for key in sorted(summ):
    Rt0, N = key
    if Rt0 not in (180, 495, 1137, 1979, 3020):
        continue
    row = summ[key]; Reb, lam_d = row[8], row[11] * 1e-3
    if Rt0 not in base:
        base[Rt0] = pipe(Reb, 0.0, beta, m)
    lam, ok = pipe(Reb, N, beta, m)
    if ok and base[Rt0][1]:
        lines.append(f"{Rt0:5d} N={N:4.2f}  DNS DR {row[13]:5.1f}%  model DR {100*(1-lam/base[Rt0][0]):5.1f}%  lambda err {100*(lam/lam_d-1):+6.1f}%")
    else:
        lines.append(f"{Rt0:5d} N={N:4.2f}  DNS DR {row[13]:5.1f}%  model: not converged")
    print(lines[-1], flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
