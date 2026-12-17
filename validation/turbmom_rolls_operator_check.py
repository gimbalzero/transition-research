"""Operator check for src/turbmom/rolls.py (solver infrastructure for D81; no turbulence model is tested here).

    python validation/turbmom_rolls_operator_check.py     # -> turbmom_rolls_operator_check.log

1. Laminar plane Couette (nu = 1, half-width h = 1), streamwise-invariant modes: the spectrum is exact.
   u modes: lambda = -(beta^2 + (n pi / 2)^2); roll (psi) modes: lambda = -(beta^2 + p^2) with
   beta tanh(beta) + p tan(p) = 0 (even) or beta coth(beta) - p cot(p) = 0 (odd).  (Lift-up couples u to psi only,
   so the operator is block-triangular and the spectrum is the union.)  Checked on the two stretched grids of the
   D81 test (rolls.half_grid with 150 and 300 cells, first cell y+ 0.2 and 0.1 at Re_tau 500, scaled to h = 1, mirrored), at beta h = 1, 3, 10:
   the 10 rightmost eigenvalues, relative error, and its ratio between grids (second order: about 4).
2. Laminar channel (Poiseuille): newton_base from U = 0 must reach the exact quadratic profile.
3. On a synthetic nonlinear stress relation ('test') with smooth synthetic k and om profiles: the coloured Jacobian
   equals the uncoloured one, and halving the finite-difference step changes L by less than 1e-6 of max|L|.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
from turbmom import rolls  # noqa: E402


def exact_couette(beta, m=10):
    lam = [-(beta**2 + (n * np.pi / 2) ** 2) for n in range(1, 40)]
    fe = lambda p: beta * np.tanh(beta) + p * np.tan(p)
    fo = lambda p: beta / np.tanh(beta) - p / np.tan(p)
    for f in (fe, fo):
        grid = np.linspace(1e-6, 60, 600001)
        val = f(grid)
        for i in np.flatnonzero(np.sign(val[:-1]) != np.sign(val[1:])):
            a, b = grid[i], grid[i + 1]
            if abs(val[i]) < 50 and abs(val[i + 1]) < 50:          # skip the poles of tan / cot
                p = brentq(f, a, b)
                lam.append(-(beta**2 + p**2))
    return np.sort(np.array(lam))[::-1][:m]


def grids():
    out = []
    for n, y1 in ((150, 0.2), (300, 0.1)):
        yh = rolls.half_grid(1.0, n, y1 / 500.0)
        out.append((f"n {n}, y1+ {y1} at Re_tau 500 (h = 1: y1 = {y1 / 500:.0e})", rolls.full_gap(yh)))
    return out


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    P("Operator check for src/turbmom/rolls.py (infrastructure; no turbulence model is tested).")
    P("")
    P("1. Laminar plane Couette, streamwise-invariant spectrum (h = 1, nu = 1, walls U = 0 and 2):")
    P("| beta h | grid | max rel. error of 10 rightmost eigenvalues | rightmost: computed / exact |")
    P("|---|---|---|---|")
    errs = {}
    for beta in (1.0, 3.0, 10.0):
        ex = exact_couette(beta)
        for gi, (lab, y) in enumerate(grids()):
            g = rolls.Grid(y, nz=8)
            pr = rolls.Problem(g, "laminar", walls=(0.0, 2.0))
            q0 = np.zeros((3, g.ny)); q0[0] = y
            lam, V, X = pr.eigs(q0, beta)
            lam = np.sort(lam.real)[::-1][:10]
            e = np.max(np.abs(lam - ex) / np.abs(ex))
            errs[(beta, gi)] = e
            P(f"| {beta:g} | {lab} | {e:.2e} | {lam[0]:.6f} / {ex[0]:.6f} |")
    P("error ratio grid 1 / grid 2: " + ", ".join(f"beta h {b:g}: {errs[(b, 0)] / errs[(b, 1)]:.2f}" for b in (1.0, 3.0, 10.0)))
    ok1 = all(errs[(b, 1)] < 1e-3 for b in (1.0, 3.0, 10.0))
    P(f"CHECK 1 (grid 2 error < 1e-3 at every beta): {'PASS' if ok1 else 'FAIL'}")
    P("")
    P("2. Laminar channel, newton_base from rest (G = 2, exact U = y (2 - y)):")
    lab, y = grids()[0]
    g = rolls.Grid(y, nz=8)
    pr = rolls.Problem(g, "laminar", walls=(0.0, 0.0), G=2.0)
    q, it, hist = pr.newton_base(np.zeros((3, g.ny)))
    e2 = np.max(np.abs(q[0] - y * (2 - y)))
    ok2 = e2 < 1e-9
    P(f"   iterations {it}; max |U - exact| = {e2:.2e}; CHECK 2: {'PASS' if ok2 else 'FAIL'}")
    P("")
    P("3. Jacobian construction on a synthetic nonlinear relation ('test'), smooth synthetic base, ny 61:")
    y = rolls.full_gap(rolls.half_grid(1.0, 30, 0.005))
    g = rolls.Grid(y, nz=8)
    clos = dict(a=0.5, b=0.1, bs=0.1, s=1.0, ss=1.0)
    pr = rolls.Problem(g, "test", walls=(0.0, 3.0), closure=clos)
    q0 = np.zeros((5, g.ny))
    q0[0] = 3 * (y / 2) + 0.3 * np.sin(np.pi * y)
    q0[3] = 0.05 * (y * (2 - y)) ** 2 + 0.01 * (y * (2 - y)) ** 3
    q0[4] = 2.0 + 30 * np.exp(-y / 0.05) + 30 * np.exp(-(2 - y) / 0.05)
    q0[4, [0, 1, -2, -1]] = pr.w_wall
    worst_c = worst_h = 0.0
    for beta in (1.0, 4.0):
        Lc = pr.jacobian(q0, beta)
        Lu = pr.jacobian(q0, beta, colour=False)
        Lh = pr.jacobian(q0, beta, eps_rel=rolls.EPS_REL / 2)
        sc = np.max(np.abs(Lu))
        dc = np.max(np.abs(Lc - Lu)) / sc; dh = np.max(np.abs(Lc - Lh)) / sc
        worst_c, worst_h = max(worst_c, dc), max(worst_h, dh)
        P(f"   beta {beta:g}: max|L_colour - L_plain| / max|L| = {dc:.2e};  max|L_eps - L_eps/2| / max|L| = {dh:.2e}")
    ok3 = worst_c < 1e-10 and worst_h < 1e-6
    P(f"CHECK 3 (colouring < 1e-10, step halving < 1e-6): {'PASS' if ok3 else 'FAIL'}")
    P("")
    P(f"OPERATOR CHECK: {'PASS' if (ok1 and ok2 and ok3) else 'FAIL'}")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
