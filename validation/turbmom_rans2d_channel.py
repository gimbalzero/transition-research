"""2-D RANS solver vs the project's 1-D solvers: fully developed channel, Re_tau = 550.

The 2-D solver (src/turbmom/rans2d.py) runs a periodic channel (4 cells in x, both walls resolved, body
force = u_tau^2 / h) with SA (noft2) and Wilcox k-omega 2006 (stress limiter on; it is inactive in this
flow). C_f = 2 / U_b+^2 is compared with sa.py / komega.py (model "2006") on
  (a) their default grids (and a finer one, to show they are converged), and
  (b) exactly the 2-D grid's wall-normal cell centres (same points), which isolates the 2-D
      discretisation from the grid sensitivity of the closure's wall boundary condition: Wilcox's
      omega = 6 nu / (beta y1^2) at the first point makes the discrete solution depend on the first
      point's height in BOTH codes.
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import komega, sa  # noqa: E402
from turbmom import rans2d as R  # noqa: E402
from turbmom.rans1d import grid  # noqa: E402

RE = 550.0


def run2d(model, ny, y1p):
    nx = 4
    yf = R.two_sided(-1, 1, ny, y1p / RE)
    cl = R.SA(cfl=1.0) if model == "sa" else R.KOmega2006(cfl=1.0)
    s = R.Solver(np.linspace(0, 0.4, nx + 1), yf, nu=1 / RE, S=R.Side.uniform(nx, R.WALL),
                 N=R.Side.uniform(nx, R.WALL), periodic_x=True, fx=1.0, closure=cl)
    t = time.time()
    it = s.solve(iters=4000, tol=1e-9, anderson=8)
    print(f"[{model} {ny} {y1p}] {it} it {time.time() - t:.0f} s", file=sys.stderr)
    Ub = np.sum(s.cell_u()[1] * s.dy) / 2
    yc = 0.5 * (yf[1:] + yf[:-1])
    pts = np.concatenate([[0.0], (yc[yc < 0] + 1) * RE, [RE]])
    return 2 / Ub**2, it, s.history[-1], pts


def run1d(model, yp=None):
    r = sa.solve("channel", RE, yp=yp) if model == "sa" else komega.solve("channel", RE, model="2006", yp=yp)
    return 2 / r["Ub"] ** 2


def main():
    print(f"2-D RANS (rans2d.py) vs 1-D solvers, periodic channel Re_tau = {RE:g}, C_f = 2/U_b+^2")
    cases = {"sa": [(96, 0.5), (192, 0.25)], "kw": [(96, 0.5), (192, 0.25), (160, 0.1), (240, 0.1)]}
    for model, grids in cases.items():
        d0 = run1d(model)
        d1 = run1d(model, grid(RE, n=800, yp_first=0.025))
        name = "SA (sa.py)" if model == "sa" else "k-omega 2006 (komega.py)"
        print(f"\n{name}: 1-D default grid C_f = {d0:.6f}; 1-D finer grid (n 800, y1+ 0.025) = {d1:.6f}"
              f" ({d1 / d0 - 1:+.4f})")
        print(f"  {'2-D cells':>9} {'y1+':>5} {'iters':>5} {'C_f 2-D':>9} {'vs 1-D default':>14}"
              f" {'C_f 1-D same pts':>16} {'2-D vs same pts':>15} {'final dvel':>10} {'dturb':>8}")
        for ny, y1 in grids:
            c2, it, res, pts = run2d(model, ny, y1)
            cs = run1d(model, pts)
            print(f"  {ny:9d} {y1:5.2f} {it:5d} {c2:9.6f} {c2 / d0 - 1:+14.4f} {cs:16.6f} {c2 / cs - 1:+15.4f}"
                  f" {res[0]:10.1e} {res[1]:8.1e}")


if __name__ == "__main__":
    main()
