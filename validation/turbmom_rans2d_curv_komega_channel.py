"""Curvilinear k-omega 2006 (rans2d_curv.KOmega2006) vs the Cartesian rans2d.KOmega2006: periodic channel,
Re_tau = 550, same Cartesian grid. Code-vs-code identity check of the port (2026-12-11, separated-flow scorecard
session), as validation/turbmom_rans2d_curv_channel.py does for SA.

Both solvers: 4 cells in x, both walls resolved, body force u_tau^2/h, k-omega cfl 1, Anderson depth 8 from outer
iteration ANDERSON_START = 400 (rans2d's channel settings, validation/turbmom_rans2d_channel.py, whose docstring gives the
reason: started at iteration 0, Anderson extrapolation of the full state proposes negative k and omega, which are
clipped, and the iteration wanders; both codes share this). With Anderson from iteration 0 (the settings until
2026-12-12) and the initial k and omega scaled by 1 + 1e-13 N(0,1), one of the first two 96-cell solves reached the 8000
cap in 2 of 3 seeds (rans2d_curv C_f 0.005271, -7.8%; rans2d C_f 0.005422, -5.2%). On a Cartesian grid the curvilinear gradients reduce to
rans2d's (module docstring of rans2d_curv), so the converged C_f = 2/U_b+^2 must agree to the iteration tolerance;
two tolerances show the difference falling with it. Only the pseudo-time rate differs between the two closures
(face mass fluxes vs |u|/dx), which changes the iteration path, not the fixed point.

The iteration counts are solver-path numbers (they change with the processor and BLAS build: 1723 here vs 1150 on a
GitHub runner for the same row, CI run 48892049463, with the same C_f), so they are printed inline after the word
`iters` at the end of each row, which tools/verify_logs.py does not compare (as in validation/turbmom_rans2d_curv_channel.py).
'stop test met' says whether each code met its stop test before the 8000-iteration cap; a row that misses it prints
'no' and is not converged, its C_f is not a result, and the log replay reports it as a difference.

The code-vs-code differences are set by where each iteration stops, so their size and the sign of the C_f difference
change with the rounding path. They are printed as magnitudes, and 'within bounds' checks all four against fixed
bounds (BOUNDS). With TURBMOM_PERTURB_SEED = 1-5 (the initial k and omega of each solver scaled by
1 + 1e-13 N(0,1)) and with two BLAS threads, all rows met the stop test, and |C_f rel diff| ranged 1.9e-10 to 4.4e-7,
max du/u 2.1e-10 to 4.9e-7, max dk/k 1.6e-9 to 3.1e-6 and max dw/w 4.9e-13 to 4.3e-11; the bounds sit at least 10
times above the largest of these. The two-thread run reproduced the single-thread log exactly.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import rans2d as R  # noqa: E402
from turbmom import rans2d_curv as C  # noqa: E402

RE = 550.0
CAP = 8000
ANDERSON_START = 400
# fixed bounds on the code-vs-code differences: |C_f rel diff|, max |du|/max u, max |dk|/max k, max |dw|/max w
BOUNDS = (1e-5, 1e-5, 1e-4, 1e-9)
PERTURB = int(os.environ.get("TURBMOM_PERTURB_SEED", "0"))   # 0 (default): no perturbation (rounding-path probe)


def _perturb(s, salt):
    if PERTURB:                   # initial closure state scaled by 1 + 1e-13 N(0,1)
        rng = np.random.default_rng([PERTURB, salt])
        for k in s.closure.names:
            s.st[k] = s.st[k] * (1 + 1e-13 * rng.standard_normal(s.st[k].shape))


def run(ny, y1p, tol):
    nx = 4
    yf = R.two_sided(-1, 1, ny, y1p / RE)
    xf = np.linspace(0, 0.4, nx + 1)
    a = R.Solver(xf, yf, nu=1 / RE, S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL), periodic_x=True,
                 fx=1.0, closure=R.KOmega2006(cfl=1.0))
    _perturb(a, 0)
    ita = a.solve(iters=CAP, tol=tol, anderson=8, anderson_start=ANDERSON_START)
    ua = a.cell_u()[1]
    X, Y = C.cartesian_vertices(xf, yf)
    b = C.Solver(X, Y, nu=1 / RE, S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.WALL), periodic_x=True,
                 fx=1.0, closure=C.KOmega2006(cfl=1.0))
    _perturb(b, 1)
    itb = b.solve(iters=CAP, tol=tol, anderson=8, anderson_start=ANDERSON_START)
    ub = b.u.reshape(nx, ny)[1]
    dy = np.diff(yf)
    cfa, cfb = 2 / (np.sum(ua * dy) / 2) ** 2, 2 / (np.sum(ub * dy) / 2) ** 2
    du = np.abs(ub - ua).max() / ua.max()
    dk = np.abs(b.st["k"][1] - a.st["k"][1]).max() / a.st["k"].max()
    dw = np.abs(b.st["w"][1] - a.st["w"][1]).max() / a.st["w"].max()
    return ita, itb, cfa, cfb, du, dk, dw


def main():
    print(f"rans2d_curv.KOmega2006 vs rans2d.KOmega2006: periodic channel Re_tau = {RE:g}, same Cartesian grid")
    print(f"  both: k-omega cfl 1, Anderson depth 8 from outer iteration {ANDERSON_START}, cap {CAP} iterations")
    if PERTURB:
        print(f"  initial closure state scaled by 1 + 1e-13 N(0,1), seed {PERTURB}")
    print("  within bounds: |C_f curv / C_f rans2d - 1| < {:.0e}, max |du|/u < {:.0e}, max |dk|/k < {:.0e},"
          " max |dw|/w < {:.0e} (all four)".format(*BOUNDS))
    print(f"  {'cells':>5} {'y1+':>4} {'tol':>6} {'C_f rans2d':>12} {'C_f curv':>12}"
          f" {'|rel diff|':>10} {'max du/u':>9} {'max dk/k':>9} {'max dw/w':>9}  stop test met  within bounds"
          "  iteration counts")
    for ny, y1 in ((96, 0.5), (160, 0.1)):
        for tol in (1e-8, 1e-10):
            ita, itb, cfa, cfb, du, dk, dw = run(ny, y1, tol)
            met = f"{'yes' if ita < CAP else 'no':>4}/{'yes' if itb < CAP else 'no':<3}"
            rd = abs(cfb / cfa - 1)
            ok = all(d < b for d, b in zip((rd, du, dk, dw), BOUNDS))
            print(f"  {ny:5d} {y1:4.2f} {tol:6.0e} {cfa:12.9f} {cfb:12.9f} {rd:10.1e}"
                  f" {du:9.1e} {dk:9.1e} {dw:9.1e}  {met}        " + ("yes" if ok else "NO ")
                  + f"            rans2d iters {ita}, curv iters {itb}")


if __name__ == "__main__":
    main()
