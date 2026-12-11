"""Fast checks of the 2-D RANS solver (src/turbmom/rans2d.py); about 40 s in total."""
import os

import numpy as np

from turbmom import rans2d as R
from turbmom import sa

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "tmr_flatplate")


def test_poiseuille_periodic_second_order():
    errs = []
    for ny in (10, 20):
        nx = 4
        s = R.Solver(np.linspace(0, 1, nx + 1), R.two_sided(0, 1, ny, 0.4 / ny), nu=0.1,
                     S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL), periodic_x=True, fx=1.0)
        s.solve(iters=50, tol=1e-12)
        yc = s.yce[1:-1]
        ex = yc * (1 - yc) / 0.2
        errs.append(np.max(np.abs(s.cell_u()[1] - ex)) / ex.max())
        assert abs(s.wall_shear("S")[0] - 0.5) < 1e-8          # force balance is exact
    assert errs[1] < 0.012 and errs[0] / errs[1] > 3.5          # second order


def test_poiseuille_inlet_outlet():
    ny, nx, nu = 10, 20, 0.01
    yf = np.linspace(0, 1, ny + 1)
    yc = 0.5 * (yf[1:] + yf[:-1])
    W = R.Side(np.full(ny, R.INLET), 6 * yc * (1 - yc), np.zeros(ny))
    s = R.Solver(np.linspace(0, 4, nx + 1), yf, nu=nu, W=W, E=R.Side.uniform(ny, R.OUTLET),
                 S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL))
    s.solve(iters=200, tol=1e-11, anderson=5)
    assert np.max(np.abs(s.cell_u()[15] - 6 * yc * (1 - yc))) < 0.02
    # continuity: outflow = inflow
    U = s.U()
    assert abs(np.sum(U[nx + 1, 1:-1] * s.dy) - np.sum(U[1, 1:-1] * s.dy)) < 1e-10


def test_sa_channel_matches_1d():
    Re, nx, ny = 550.0, 4, 96
    s = R.Solver(np.linspace(0, 0.4, nx + 1), R.two_sided(-1, 1, ny, 0.5 / Re), nu=1 / Re,
                 S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL), periodic_x=True, fx=1.0,
                 closure=R.SA(cfl=1.0))
    s.solve(iters=3000, tol=1e-8, anderson=8)
    Ub = np.sum(s.cell_u()[1] * s.dy) / 2
    r = sa.solve("channel", Re)
    assert abs((r["Ub"] / Ub) ** 2 - 1) < 0.006                # C_f within 0.6% (0.37% at this grid)


def test_tmr_flat_plate_sa_coarse():
    xf, yf = np.loadtxt(os.path.join(DATA, "grid_69x49_x.txt")), np.loadtxt(os.path.join(DATA, "grid_69x49_y.txt"))
    nu = 2e-7
    nx, ny = len(xf) - 1, len(yf) - 1
    xc = 0.5 * (xf[1:] + xf[:-1])
    s = R.Solver(xf, yf, nu, W=R.Side.uniform(ny, R.INLET, un=1.0, nut=3 * nu), E=R.Side.uniform(ny, R.OUTLET),
                 S=R.Side(np.where(xc > 0, R.WALL, R.SYM), np.zeros(nx), np.zeros(nx)),
                 N=R.Side.uniform(nx, R.OUTLET), closure=R.SA(cfl=1.0))
    s.solve(iters=600, tol=1e-7, anderson=8)
    cf97 = np.interp(0.970084071, xc, 2 * s.wall_shear("S"))
    assert abs(cf97 / 2.720381e-3 - 1) < 0.01                  # FUN3D incompressible, same TMR grid
