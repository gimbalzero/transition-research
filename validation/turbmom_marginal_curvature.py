"""Marginal stability on destabilised sides, tested on streamline curvature.
Result 28 found that on the unstable side of a spanwise-rotating channel the turbulence holds
the mean absolute vorticity at zero (U' = 2 Omega). The curvature analogue (Bradshaw's analogy,
Omega <-> U/r) is zero absolute vorticity dU/dr + U/r = 0, i.e. constant angular momentum rU.
Constraint, no constant: on the concave (Rayleigh-unstable) side, between the zero-stress radius
and the concave wall, dU/dr <= -U/r, i.e. the strain g = dU/dr - U/r <= -2U/r.
Tested with and without the frozen Richardson factor (beta = 2.299) on
  A) Porpora et al. curved channels (20 cases, Result 17; beta was fitted on one of them),
  B) Orlandi, Soldati & Pirozzoli azimuthal annuli (18 cases, Result 26).
    python validation/turbmom_marginal_curvature.py -> .log
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import fsolve, least_squares
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.principle import CONST
from turbmom.data import _numeric_rows

R = Path(__file__).resolve().parents[1] / "data"
K, A, P = CONST["kappa"], CONST["A"], CONST["p"]
BETA = 2.299


INNER_TOL = 1e-8          # max |residual| of the inner solve (U at the outer wall, bulk velocity - 1)
STATUS = {}               # status of the last solve(): inner residual of the final iterate, outer convergence


def inner_solve(fun, x0):
    """The two-equation inner solve. fsolve as before; where it stalls (ier 5 at residuals up to 0.2, in 14 of 18 R1
    solves and 20 of 152 of this script's: reports/turbmom_ops/nightly_drift.md, P3), a trust-region least-squares
    solve in variables scaled by the previous iterate is tried and kept only if it meets INNER_TOL. Where neither
    does, the iterate is kept as before and the cell prints 'not converged' instead of numbers: with the concave-side cap taken from the
    previous iterate the two equations can have no root (a scan over both wall stresses finds none at Re_b 20000 and
    40000, r_c 1), so those numbers are not solutions of the stated problem."""
    x, info, ier, _ = fsolve(fun, x0, xtol=1e-12, full_output=True)
    res = float(np.max(np.abs(info["fvec"])))
    if res <= INNER_TOL:
        return x, res
    sc = np.where(np.abs(x0) > 0, np.abs(x0), 1.0)
    ls = least_squares(lambda q: fun(q * sc), np.ones_like(x0), xtol=1e-15, ftol=1e-15, gtol=1e-15)
    x2 = ls.x * sc
    res2 = float(np.max(np.abs(fun(x2))))
    return (x2, res2) if res2 <= INNER_TOL else (x, res)     # keep fsolve's iterate unless the fallback solves it


def cell(ei, eo):
    """The two wall errors of the last solve(), or, when it is not a converged solution (inner residual above
    INNER_TOL, or the outer loop at its cap), 'not converged': such numbers, and their residuals, are not solutions and
    depend on the machine's rounding (nightly_drift.md P3), so they are not printed."""
    if STATUS["res"] <= INNER_TOL and STATUS["outer_ok"]:
        return f"{ei:+6.1f} {eo:+6.1f}"
    return "not converged (" + ("inner residual above 1e-8" if STATUS["outer_ok"] else "outer cap") + ")"


def solve(Rc, Re_b, beta, marginal, n=2000, outer=300):
    nu = 1.0 / Re_b
    ri, ro = Rc - 0.5, Rc + 0.5
    y = 0.5 * (1 - np.cos(np.linspace(0, np.pi, n))); r = ri + y
    F = np.ones(n); cap = np.full(n, np.inf)

    def profile(a, b, F, cap):
        tau = a * r + b / r**2
        twi, two = abs(tau[0]), abs(tau[-1])
        j0 = np.argmin(np.abs(tau)); near_i = np.arange(n) <= j0
        d = np.where(near_i, y, 1 - y); tw = np.where(near_i, twi, two)
        t = np.maximum(np.abs(tau) / tw, 1e-12)
        l = K * d * (1 - np.exp(-d * np.sqrt(tw * t) / (nu * A))) * t**P * F
        g = 2 * tau / (nu + np.sqrt(nu**2 + 4 * l**2 * np.abs(tau)))
        g = np.where(~near_i, np.minimum(g, cap), g)                 # concave side: g <= -2U/r
        ur = np.concatenate([[0], np.cumsum(0.5 * (g[1:] / r[1:] + g[:-1] / r[:-1]) * np.diff(r))])
        return r * ur, tau, g

    M = np.array([[ri, 1 / ri**2], [ro, 1 / ro**2]])
    tw0 = 0.5 * 0.073 * (Re_b / 2) ** -0.25
    x = np.linalg.solve(M, [tw0, -tw0])
    outer_ok = False
    for it in range(outer):
        x, res = inner_solve(lambda z: np.array([profile(*z, F, cap)[0][-1], np.trapezoid(profile(*z, F, cap)[0], y) - 1]), x)
        U, tau, g = profile(*x, F, cap)
        if beta == 0 and not marginal:
            outer_ok = True
            break
        Fn = F
        if beta:
            Ri = 2 * (U / r) * (g + 2 * U / r) / np.maximum(g**2, 1e-30)
            Fn = np.clip(1 / np.maximum(1 + beta * Ri, 1e-3), 0.2, 3.0)
            Fn = np.where(1 + beta * Ri <= 0, 3.0, Fn)
        capn = -2 * U / r if marginal else cap
        ch = max(np.max(np.abs(Fn - F)), np.max(np.abs(np.where(np.isfinite(capn), capn, 0) - np.where(np.isfinite(cap), cap, 0))))
        if ch < 1e-7 and it > 2:
            outer_ok = True
            break
        F = 0.7 * F + 0.3 * Fn
        cap = capn if not np.all(np.isfinite(cap)) else 0.7 * cap + 0.3 * capn
    STATUS.update(res=res, outer_ok=outer_ok)
    return abs(tau[0]), abs(tau[-1])


VAR = [("beta=0", 0.0, False), ("Ri", BETA, False), ("marginal", 0.0, True), ("Ri+marginal", BETA, True)]
lines = ["Error in wall friction (convex / concave) for each variant: " + ", ".join(v[0] for v in VAR)]
lines.append("A) Porpora et al. curved channels, Re_b = U_b H / nu, H = gap")
summ = {v[0]: [] for v in VAR}
for Rn in (40, 20, 10, 6, 3):
    for Re in (10000, 20000, 40000, 87000):
        a = _numeric_rows(R / "curved_channel_dns" / f"R{Rn}_Re{Re}_stats_out.dat")
        Rc = 40.5 if Rn == 40 else float(Rn)
        ti, to = abs(a[0, 9]) / Re, abs(a[-1, 9]) / Re
        s = f"{Rc:5.1f} {Re:6d} |"
        for name, b, m in VAR:
            i1, o1 = solve(Rc, Re, b, m)
            ei, eo = 100 * (i1 / ti - 1), 100 * (o1 / to - 1)
            summ[name].append((Rc, ei, eo)); s += f" {name}: {cell(ei, eo)} |"
        lines.append(s); print(s, flush=True)
lines.append("B) Orlandi et al. azimuthal annuli, R_b = u_b gap / nu ~ 5000 (Cf = 2 tau_w)")
T = _numeric_rows(R / "annulus_dns" / "orlandi2025_azimuthal.dat")
for ri, al, Rb, Ci, Co in T:
    s = f"{ri + 0.5:7.3f} {Rb:5.0f} |"
    for name, b, m in VAR:
        try:
            i1, o1 = solve(ri + 0.5, Rb, b, m)
            s += f" {name}: {cell(100*(2*i1/Ci-1), 100*(2*o1/Co-1))} |"
        except Exception:
            s += f" {name}: failed |"
    lines.append(s); print(s, flush=True)
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
