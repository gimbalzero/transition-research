"""Curvilinear k-omega 2006 (rans2d_curv.KOmega2006) vs the Cartesian rans2d.KOmega2006: periodic channel,
Re_tau = 550, same Cartesian grid. Code-vs-code identity check of the port (2026-12-11, separated-flow scorecard
session), as validation/turbmom_rans2d_curv_channel.py does for SA.

Both solvers: 4 cells in x, both walls resolved, body force u_tau^2/h, k-omega cfl 1, Anderson depth 8 (rans2d's
channel settings, validation/turbmom_rans2d_channel.py). On a Cartesian grid the curvilinear gradients reduce to
rans2d's (module docstring of rans2d_curv), so the converged C_f = 2/U_b+^2 must agree to the iteration tolerance;
two tolerances show the difference falling with it. Only the pseudo-time rate differs between the two closures
(face mass fluxes vs |u|/dx), which changes the iteration path, not the fixed point.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import rans2d as R  # noqa: E402
from turbmom import rans2d_curv as C  # noqa: E402

RE = 550.0


def run(ny, y1p, tol):
    nx = 4
    yf = R.two_sided(-1, 1, ny, y1p / RE)
    xf = np.linspace(0, 0.4, nx + 1)
    a = R.Solver(xf, yf, nu=1 / RE, S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL), periodic_x=True,
                 fx=1.0, closure=R.KOmega2006(cfl=1.0))
    ita = a.solve(iters=8000, tol=tol, anderson=8)
    ua = a.cell_u()[1]
    X, Y = C.cartesian_vertices(xf, yf)
    b = C.Solver(X, Y, nu=1 / RE, S=C.CSide.uniform(nx, C.WALL), N=C.CSide.uniform(nx, C.WALL), periodic_x=True,
                 fx=1.0, closure=C.KOmega2006(cfl=1.0))
    itb = b.solve(iters=8000, tol=tol, anderson=8)
    ub = b.u.reshape(nx, ny)[1]
    dy = np.diff(yf)
    cfa, cfb = 2 / (np.sum(ua * dy) / 2) ** 2, 2 / (np.sum(ub * dy) / 2) ** 2
    du = np.abs(ub - ua).max() / ua.max()
    dk = np.abs(b.st["k"][1] - a.st["k"][1]).max() / a.st["k"].max()
    dw = np.abs(b.st["w"][1] - a.st["w"][1]).max() / a.st["w"].max()
    return ita, itb, cfa, cfb, du, dk, dw


def main():
    print(f"rans2d_curv.KOmega2006 vs rans2d.KOmega2006: periodic channel Re_tau = {RE:g}, same Cartesian grid")
    print(f"  {'cells':>5} {'y1+':>4} {'tol':>6} {'it 2d':>5} {'it curv':>7} {'C_f rans2d':>12} {'C_f curv':>12}"
          f" {'rel diff':>9} {'max du/u':>9} {'max dk/k':>9} {'max dw/w':>9}")
    for ny, y1 in ((96, 0.5), (160, 0.1)):
        for tol in (1e-8, 1e-10):
            ita, itb, cfa, cfb, du, dk, dw = run(ny, y1, tol)
            print(f"  {ny:5d} {y1:4.2f} {tol:6.0e} {ita:5d} {itb:7d} {cfa:12.9f} {cfb:12.9f} {cfb / cfa - 1:9.1e}"
                  f" {du:9.1e} {dk:9.1e} {dw:9.1e}")


if __name__ == "__main__":
    main()
