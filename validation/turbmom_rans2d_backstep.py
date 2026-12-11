"""2-D RANS verification: NASA TMR backward-facing step (Driver & Seegmiller), SA (noft2) model.

Solver-vs-solver comparison of the reattachment length x_r/H with the TMR SA reference (CFL3D, FUN3D, WIND:
"near x/H = 6.1"; data/tmr_backstep/README.md). Not a validation against the experiment.

Set-up (Cartesian version of the TMR case): step height H = 1 at x = 0, upstream channel 1 < y < 9, downstream
0 < y < 9, outlet at x = 50, Re_H = 36,000 (inflow velocity 1). The step is a block of solid cells
(x < 0, y < 1). TMR's grid starts at x = -130 with a symmetry stretch on both walls up to x = -110; here the
inflow (u = 1, v = 0, nu~ = 3 nu) is placed at x = -110 where both no-slip walls begin, so the boundary layers
start at the same place. Tensor-product grid from the TMR grid lines (data/tmr_backstep/grid_*levdn_*.txt:
the x lines of all zones and the wall-normal distribution of zone 3 at x = 0). Incompressible (TMR: M = 0.128).

Usage: python validation/turbmom_rans2d_backstep.py [level ...]   (TMR levels 4 = coarsest, 3, 2; default 4 3)
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import rans2d as R  # noqa: E402

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "tmr_backstep")
RE = 36000.0
X0 = -110.0


def zeros(x, f):
    i = np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]
    return [float(x[k] - f[k] * (x[k + 1] - x[k]) / (f[k + 1] - f[k])) for k in i]


def run(level, fast=None, verbose=False, cfl=50.0):
    """fast: None (default, direct SuperLU every iteration) or a dict of rans2d_fast.install options;
    cfl: momentum pseudo-time CFL (an iteration-path parameter; the converged state does not depend on it)."""
    xf = np.loadtxt(os.path.join(DATA, f"grid_{level}levdn_x.txt"))
    yf = np.loadtxt(os.path.join(DATA, f"grid_{level}levdn_y.txt"))
    xf = xf[np.searchsorted(xf, X0 - 1e-9):]
    nu = 1.0 / RE
    nx, ny = len(xf) - 1, len(yf) - 1
    xc, yc = 0.5 * (xf[1:] + xf[:-1]), 0.5 * (yf[1:] + yf[:-1])
    solid = (xc[:, None] < 0) & (yc[None, :] < 1)
    W = R.Side(np.where(yc > 1, R.INLET, R.WALL), np.where(yc > 1, 1.0, 0.0), np.zeros(ny),
               {"nut": np.full(ny, 3 * nu)})
    s = R.Solver(xf, yf, nu, W=W, E=R.Side.uniform(ny, R.OUTLET), S=R.Side.uniform(nx, R.WALL),
                 N=R.Side.uniform(nx, R.WALL), solid=solid, closure=R.SA(cfl=3.0), nut_relax=0.3)
    hook = None
    if fast is not None:
        from turbmom import rans2d_fast
        hook = rans2d_fast.install(s, **fast)
    t = time.time()
    it = s.solve(iters=4000, tol=1e-8, anderson=8, cfl=cfl, verbose=verbose)
    wall = time.time() - t
    print(f"[level {level}] {nx}x{ny} cells, {it} iterations, {wall:.0f} s", file=sys.stderr)
    # bottom-wall shear: downstream floor (S side, x > 0) and upstream floor (top of the step block, y = 1)
    cf = 2 * s.wall_shear("S")
    m = xc > 0
    z = [x for x in zeros(xc[m], cf[m])]
    # reattachment: the last change of sign from negative to positive in 0 < x < 30
    xr = [x for x, k in zip(z, range(len(z))) if 0.5 < x < 30]
    xr = max(xr) if xr else float("nan")
    U = s.U()
    j1 = int(np.searchsorted(yf, 1.0))                  # first fluid row above the step top
    ut = 0.5 * (U[1:nx + 1, j1 + 1] + U[2:nx + 2, j1 + 1])
    cf_up = 2 * nu * ut / (yc[j1] - 1.0)
    cfm4 = float(np.interp(-4.0, xc, cf_up))
    uc = s.cell_u()
    i4 = int(np.argmin(np.abs(xc + 4.0)))
    ucore = float(np.interp(5.0, yc, uc[i4]))           # channel-centre velocity at x/H = -4 (upstream 1 < y < 9)
    return dict(n=f"{nx}x{ny}", it=it, xr=xr, zeros=z, cfm4=cfm4, ucore=ucore, res=s.history[-1],
                cfmin=float(cf[m & (xc < 10)].min()), wall=wall, stats=hook.stats() if hook else None)


def main():
    levels = sys.argv[1:] or ["4", "3"]
    ref = np.loadtxt(os.path.join(DATA, "backstep_cfl3d_cf_sa.dat"), comments=("#", "v", "z"))
    xr_c = zeros(ref[:, 0], ref[:, 1])
    xr_c = max(x for x in xr_c if 0.5 < x < 30)
    cf_c4 = float(np.interp(-4.0, ref[:, 0], ref[:, 1]))
    print("TMR backward-facing step, SA-noft2, Re_H = 36000, incompressible 2-D RANS (rans2d.py)")
    print(f"reference SA: TMR page 'near x/H = 6.1'; CFL3D C_f file (second-finest grid): x_r/H = {xr_c:.3f},"
          f" C_f(x/H = -4) = {cf_c4:.6f}")
    rows = [run(lv) for lv in levels]
    print("C_f(-4): upstream floor at x/H = -4, by the inflow velocity; U_c(-4): channel-centre velocity there;")
    print("C_f/U_c^2: the same C_f referred to the local centre velocity (TMR sets the back pressure so that the")
    print("upstream Mach number, not the inflow velocity, takes the reference value)")
    print(f"{'TMR level':>9} {'cells':>8} {'iters':>5} {'x_r/H':>7} {'vs CFL3D':>8} {'C_f(-4)':>9} {'vs CFL3D':>8}"
          f" {'U_c(-4)':>7} {'C_f/U_c^2':>9} {'vs CFL3D':>8} {'min C_f':>9} {'final dvel':>10} {'dturb':>8}")
    for lv, r in zip(levels, rows):
        cfl = r['cfm4'] / r['ucore'] ** 2
        print(f"{lv:>9} {r['n']:>8} {r['it']:5d} {r['xr']:7.3f} {r['xr'] / xr_c - 1:+8.4f} {r['cfm4']:9.6f}"
              f" {r['cfm4'] / cf_c4 - 1:+8.4f} {r['ucore']:7.4f} {cfl:9.6f} {cfl / cf_c4 - 1:+8.4f}"
              f" {r['cfmin']:9.6f} {r['res'][0]:10.1e} {r['res'][1]:8.1e}")
        print(f"          wall-shear sign changes on the floor (x/H): {', '.join(f'{z:.3f}' for z in r['zeros'][:6])}")
    if len(rows) >= 2:
        a, b = rows[-2], rows[-1]
        print(f"two finest grids: x_r differ {b['xr'] / a['xr'] - 1:+.4f}, C_f(-4) differ {b['cfm4'] / a['cfm4'] - 1:+.4f}")


if __name__ == "__main__":
    main()
