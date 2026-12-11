"""Curvilinear 2-D RANS solver vs the Cartesian rans2d.py: fully developed channel, Re_tau = 550, SA.

Both solvers run the same periodic channel (4 cells in x, both walls resolved, body force u_tau^2/h, SA-noft2,
rans2d's settings: SA cfl 1, Anderson depth 8) on the same Cartesian grid. On this grid and flow the
curvilinear discretisation reduces to rans2d's discrete equations (see the module docstring), so the converged
C_f = 2/U_b+^2 must agree to the iteration tolerance. Two tolerances are run to show that the difference
falls with the tolerance (code-vs-code identity, not a discretisation agreement).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import rans2d as R  # noqa: E402
from turbmom import rans2d_curv as C  # noqa: E402

RE = 550.0


def run(ny, y1p, tol, lin):
    nx = 4
    yf = R.two_sided(-1, 1, ny, y1p / RE)
    xf = np.linspace(0, 0.4, nx + 1)
    a = R.Solver(xf, yf, nu=1 / RE, S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL), periodic_x=True,
                 fx=1.0, closure=R.SA(cfl=1.0))
    ita = a.solve(iters=6000, tol=tol, anderson=8)
    ua = a.cell_u()[1]
    X, Y = C.cartesian_vertices(xf, yf)
    b = C.Solver(X, Y, nu=1 / RE, S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.WALL), periodic_x=True,
                 fx=1.0, closure=C.SA(cfl=1.0, linearize=lin))
    itb = b.solve(iters=8000, tol=tol, anderson=8)
    ub = b.u.reshape(nx, ny)[1]
    dy = np.diff(yf)
    cfa, cfb = 2 / (np.sum(ua * dy) / 2) ** 2, 2 / (np.sum(ub * dy) / 2) ** 2
    du = np.abs(ub - ua).max() / ua.max()
    dn = np.abs(b.st["nut"][1] - a.st["nut"][1]).max() / a.st["nut"].max()
    return ita, itb, cfa, cfb, du, dn, np.abs(b.v).max()


def main():
    print(f"rans2d_curv vs rans2d: periodic channel Re_tau = {RE:g}, SA-noft2, same Cartesian grid")
    print("  SA stepping in rans2d_curv: 'destruction' = rans2d's linearisation; 'full' = the module default")
    print(f"  {'cells':>5} {'y1+':>4} {'stepping':>11} {'tol':>6} {'it 2d':>5} {'it curv':>7} {'C_f rans2d':>12} {'C_f curv':>12}"
          f" {'rel diff':>9} {'max du/u':>9} {'max dnu~':>9} {'max|v|':>8}")
    for ny, y1 in ((96, 0.5), (192, 0.25)):
        for lin, tol in (("destruction", 1e-8), ("destruction", 1e-10), ("full", 1e-10)):
            ita, itb, cfa, cfb, du, dn, vm = run(ny, y1, tol, lin)
            print(f"  {ny:5d} {y1:4.2f} {lin:>11} {tol:6.0e} {ita:5d} {itb:7d} {cfa:12.9f} {cfb:12.9f} {cfb / cfa - 1:9.1e}"
                  f" {du:9.1e} {dn:9.1e} {vm:8.1e}")


if __name__ == "__main__":
    main()
