"""Curvilinear 2-D RANS solver vs the Cartesian rans2d.py: fully developed channel, Re_tau = 550, SA.

Both solvers run the same periodic channel (4 cells in x, both walls resolved, body force u_tau^2/h, SA-noft2,
rans2d's settings: SA cfl 1, Anderson depth 8) on the same Cartesian grid. On this grid and flow the
curvilinear discretisation reduces to rans2d's discrete equations (see the module docstring), so the converged
C_f = 2/U_b+^2 must agree to the iteration tolerance (code-vs-code identity, not a discretisation agreement).

The log states only what reproduces across machines: C_f of both codes, and a pass/fail check of the code-vs-code
differences against fixed bounds (BOUNDS). The iteration counts are printed inline after the word `iters` at the end of
each row (solver-path numbers that tools/verify_logs.py does not compare; inline so that a change in their width
does not change the line's layout). The size of the differences themselves is set by where each iteration
stops and changes with the rounding path: across a GitHub runner, this container and runs with the initial SA state
scaled by 1 + 1e-13 N(0,1), |C_f rel diff| ranged 8e-11 to 8e-8, max du/u 2e-10 to 7e-8, max dnu~ 9e-10 to 9e-7 and
max |v| 1e-12 to 5e-10, and the 1e-10 rows were not always below the 1e-8 rows. The bounds sit at least 10 times
above the largest of these. 'stop test met' says whether each code met its stop test before the iteration cap
(6000 rans2d, 8000 rans2d_curv); a row that misses it is not converged and its C_f is not a result. On some rounding
paths the rans2d SA iteration at cfl 1 with Anderson depth 8 does not converge on the 96-cell grid: with numpy's
AVX-512 kernels disabled (NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR") it reached the 6000 cap at C_f
0.005773 (2.4% low), and rans2d's divergence guard (solve(guard={})) raised FloatingPointError at iteration 347;
with the initial SA state scaled by 1 + 1e-13 N(0,1) (seeds 1-4, 12 solves per code on that grid), rans2d reached
its cap in 2 (C_f 0.005307, 0.000062) and rans2d_curv in 2 (C_f 0.005622, 0.005161). Every 192-cell solve
converged in these runs. A run that
misses the stop test prints 'no' and 'NO' here, and the log replay reports it as a difference.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import rans2d as R  # noqa: E402
from turbmom import rans2d_curv as C  # noqa: E402

RE = 550.0
# fixed bounds on the code-vs-code differences: |C_f rel diff|, max |du|/max u, max |dnu~|/max nu~, max |v|
BOUNDS = (1e-6, 1e-6, 1e-5, 1e-8)


def run(ny, y1p, tol, lin):
    nx = 4
    yf = R.two_sided(-1, 1, ny, y1p / RE)
    xf = np.linspace(0, 0.4, nx + 1)
    a = R.Solver(xf, yf, nu=1 / RE, S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL), periodic_x=True,
                 fx=1.0, closure=R.SA(cfl=1.0))
    ita = a.solve(iters=6000, tol=tol, anderson=8)
    oka = ita < 6000
    ua = a.cell_u()[1]
    X, Y = C.cartesian_vertices(xf, yf)
    b = C.Solver(X, Y, nu=1 / RE, S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.WALL), periodic_x=True,
                 fx=1.0, closure=C.SA(cfl=1.0, linearize=lin))
    itb = b.solve(iters=8000, tol=tol, anderson=8)
    okb = itb < 8000
    ub = b.u.reshape(nx, ny)[1]
    dy = np.diff(yf)
    cfa, cfb = 2 / (np.sum(ua * dy) / 2) ** 2, 2 / (np.sum(ub * dy) / 2) ** 2
    du = np.abs(ub - ua).max() / ua.max()
    dn = np.abs(b.st["nut"][1] - a.st["nut"][1]).max() / a.st["nut"].max()
    return ita, itb, cfa, cfb, du, dn, np.abs(b.v).max(), oka, okb


def main():
    print(f"rans2d_curv vs rans2d: periodic channel Re_tau = {RE:g}, SA-noft2, same Cartesian grid")
    print("  SA stepping in rans2d_curv: 'destruction' = rans2d's linearisation; 'full' = the module default")
    print("  within bounds: |C_f curv / C_f rans2d - 1| < {:.0e}, max |du|/u < {:.0e}, max |dnu~|/nu~ < {:.0e},"
          " max |v| < {:.0e} (all four)".format(*BOUNDS))
    print(f"  {'cells':>5} {'y1+':>4} {'stepping':>11} {'tol':>6} {'C_f rans2d':>12} {'C_f curv':>12}  stop test met"
          "  within bounds  iteration counts")
    for ny, y1 in ((96, 0.5), (192, 0.25)):
        for lin, tol in (("destruction", 1e-8), ("destruction", 1e-10), ("full", 1e-10)):
            ita, itb, cfa, cfb, du, dn, vm, oka, okb = run(ny, y1, tol, lin)
            ok = all(abs(d) < b for d, b in zip((cfb / cfa - 1, du, dn, vm), BOUNDS))
            print(f"  {ny:5d} {y1:4.2f} {lin:>11} {tol:6.0e} {cfa:12.9f} {cfb:12.9f}  "
                  + f"{'yes' if oka else 'no':>4}/{'yes' if okb else 'no':<3}       " + ("yes" if ok else "NO ")
                  + f"            rans2d iters {ita}, curv iters {itb}")
            print(f"  ({ny} {lin} {tol:.0e}: rel diff {cfb / cfa - 1:.1e}, du {du:.1e}, dnu~ {dn:.1e}, |v| {vm:.1e})",
                  file=sys.stderr)


if __name__ == "__main__":
    main()
