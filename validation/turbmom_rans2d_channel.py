"""2-D RANS solver vs the project's 1-D solvers: fully developed channel, Re_tau = 550.

The 2-D solver (src/turbmom/rans2d.py) runs a periodic channel (4 cells in x, both walls resolved, body
force = u_tau^2 / h) with SA (noft2) and Wilcox k-omega 2006 (stress limiter on; it is inactive in this
flow). C_f = 2 / U_b+^2 is compared with sa.py / komega.py (model "2006") on
  (a) their default grids (and a finer one, to show they are converged), and
  (b) exactly the 2-D grid's wall-normal cell centres (same points), which isolates the 2-D
      discretisation from the grid sensitivity of the closure's wall boundary condition: Wilcox's
      omega = 6 nu / (beta y1^2) at the first point makes the discrete solution depend on the first
      point's height in BOTH codes.

Solver settings and convergence (infra fix of 2026-12-12, reports/turbmom_ops/infra_rans2d_channel_ci.md). Both
closures run cfl 1 with Anderson depth 8 started at outer iteration ANDERSON_START = 400 (rans2d.Solver.solve's
anderson_start option; the solver's defaults are unchanged), with a cap of 4000 iterations and stop tolerance 1e-9.
Until this fix Anderson mixing started at iteration 0, from the uniform initial state (u = 0, k = 1e-4, omega = 1). Far
from the fixed point the Anderson extrapolation of the full state proposes negative k and omega (from outer iteration 4,
in up to several hundred cells), which set_state clips to their floors (1e-20, 1e-12); omega then jumps by up to 13
orders of magnitude in the next step (dturb = 1), the accelerated map is no longer smooth, and the iteration wanders
for about 2000 iterations. Whether it then converges depends on the rounding path: on a GitHub runner (CI run
48892049463) the 192- and 240-cell k-omega rows reached the 4000 cap with C_f 0.000760 and 0.005190. Here, with the
initial k and omega scaled by 1 + 1e-13 N(0,1), the old settings reached the cap in 3 of 3 192-cell runs (C_f 0.00497,
0.00404, 0.00482), 1 of 3 240-cell runs (0.00171) and 1 of 3 96-cell runs (0.00542); SA converged in all 6 but took
883 to 3924 of its 4000 iterations. Without Anderson the same map converges monotonically (192 cells: 4078 iterations,
the same in two seeds, same C_f to 7 digits), and with Anderson from iteration 400 (where the plain residual is about
4e-3) no state is ever clipped and every one of 36 runs (6 grids x 6 seeds, incl. the unperturbed one) converged in
554 to 733 iterations to the same C_f to 7 digits. TURBMOM_PERTURB_SEED=n reruns the script with that perturbation
(seed n); the results of seeds 1-5 are in reports/turbmom_ops/infra_rans2d_channel_ci.md. The column 'stop test met'
says whether the solve met its stop test before the cap; a row that prints NO is not converged, its C_f is not a
result, and the log replay reports it as a difference.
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
ANDERSON_START = 400          # outer iteration at which Anderson mixing starts (see the docstring)
CAP = 4000
PERTURB = int(os.environ.get("TURBMOM_PERTURB_SEED", "0"))   # 0 (default): no perturbation


def run2d(model, ny, y1p):
    nx = 4
    yf = R.two_sided(-1, 1, ny, y1p / RE)
    cl = R.SA(cfl=1.0) if model == "sa" else R.KOmega2006(cfl=1.0)
    s = R.Solver(np.linspace(0, 0.4, nx + 1), yf, nu=1 / RE, S=R.Side.uniform(nx, R.WALL),
                 N=R.Side.uniform(nx, R.WALL), periodic_x=True, fx=1.0, closure=cl)
    if PERTURB:                   # rounding-path probe: initial closure state scaled by 1 + 1e-13 N(0,1)
        rng = np.random.default_rng(PERTURB)
        for k in s.closure.names:
            s.st[k] = s.st[k] * (1 + 1e-13 * rng.standard_normal(s.st[k].shape))
    t = time.time()
    it = s.solve(iters=CAP, tol=1e-9, anderson=8, anderson_start=ANDERSON_START)
    print(f"[{model} {ny} {y1p}] {it} it {time.time() - t:.0f} s", file=sys.stderr)
    Ub = np.sum(s.cell_u()[1] * s.dy) / 2
    yc = 0.5 * (yf[1:] + yf[:-1])
    pts = np.concatenate([[0.0], (yc[yc < 0] + 1) * RE, [RE]])
    return 2 / Ub**2, it, s.history[-1], pts, it < CAP


def run1d(model, yp=None):
    r = sa.solve("channel", RE, yp=yp) if model == "sa" else komega.solve("channel", RE, model="2006", yp=yp)
    return 2 / r["Ub"] ** 2


def main():
    print(f"2-D RANS (rans2d.py) vs 1-D solvers, periodic channel Re_tau = {RE:g}, C_f = 2/U_b+^2")
    print(f"  2-D solves: cfl 1, Anderson depth 8 from outer iteration {ANDERSON_START}, stop tol 1e-9, cap {CAP}"
          " iterations")
    if PERTURB:
        print(f"  initial closure state scaled by 1 + 1e-13 N(0,1), seed {PERTURB}")
    cases = {"sa": [(96, 0.5), (192, 0.25)], "kw": [(96, 0.5), (192, 0.25), (160, 0.1), (240, 0.1)]}
    for model, grids in cases.items():
        d0 = run1d(model)
        d1 = run1d(model, grid(RE, n=800, yp_first=0.025))
        name = "SA (sa.py)" if model == "sa" else "k-omega 2006 (komega.py)"
        print(f"\n{name}: 1-D default grid C_f = {d0:.6f}; 1-D finer grid (n 800, y1+ 0.025) = {d1:.6f}"
              f" ({d1 / d0 - 1:+.4f})")
        print(f"  {'2-D cells':>9} {'y1+':>5} {'iters':>5} {'C_f 2-D':>9} {'vs 1-D default':>14}"
              f" {'C_f 1-D same pts':>16} {'2-D vs same pts':>15} {'final dvel':>10} {'dturb':>8}  stop test met")
        for ny, y1 in grids:
            c2, it, res, pts, ok = run2d(model, ny, y1)
            cs = run1d(model, pts)
            print(f"  {ny:9d} {y1:5.2f} {it:5d} {c2:9.6f} {c2 / d0 - 1:+14.4f} {cs:16.6f} {c2 / cs - 1:+15.4f}"
                  f" {res[0]:10.1e} {res[1]:8.1e}  " + ("yes" if ok else "NO (iteration cap)"))


if __name__ == "__main__":
    main()
