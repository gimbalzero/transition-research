"""2-D RANS solver, laminar verification (src/turbmom/rans2d.py, closure Laminar).

1. Plane Poiseuille flow, exact: (a) periodic channel driven by a body force on a stretched grid,
   (b) parabolic inlet + pressure outlet on a uniform grid (developed profile, wall shear, dp/dx).
   Error at three or two grids and the observed order.
2. Laminar backward-facing step, Gartling (1990) benchmark: expansion ratio 2, channel height
   H = 1 on -0.5 < y < 0.5, step height h = H/2, parabolic inlet u = 24 y (0.5 - y) on 0 < y < 0.5
   (mean 1), Re = U_mean H / nu = 800, outlet at x = 30. Separation/reattachment points from the
   sign changes of the wall shear, at two grids.
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import rans2d as R  # noqa: E402


def zeros(x, f):
    i = np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]
    return [float(x[k] - f[k] * (x[k + 1] - x[k]) / (f[k + 1] - f[k])) for k in i]


def poiseuille_periodic(ny):
    nx = 4
    s = R.Solver(np.linspace(0, 1, nx + 1), R.two_sided(0, 1, ny, 0.4 / ny), nu=0.1,
                 S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL), periodic_x=True, fx=1.0)
    s.solve(iters=50, tol=1e-12)
    yc = s.yce[1:-1]
    ex = yc * (1 - yc) / (2 * 0.1)
    return np.max(np.abs(s.cell_u()[2] - ex)) / ex.max()


def poiseuille_inout(ny):
    nx = 8 * ny // 4
    yf = np.linspace(0, 1, ny + 1)
    yc = 0.5 * (yf[1:] + yf[:-1])
    W = R.Side(np.full(ny, R.INLET), 6 * yc * (1 - yc), np.zeros(ny))
    nu = 0.01
    s = R.Solver(np.linspace(0, 4, nx + 1), yf, nu=nu, W=W, E=R.Side.uniform(ny, R.OUTLET),
                 S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL))
    s.solve(iters=300, tol=1e-11, anderson=5)
    i = int(0.75 * nx)
    err = np.max(np.abs(s.cell_u()[i] - 6 * yc * (1 - yc))) / 1.5
    p = s.p.reshape(nx, ny)
    dpdx = (p[i + 1, ny // 2] - p[i - 1, ny // 2]) / (s.xce[i + 2] - s.xce[i])
    return err, dpdx / (-12 * nu) - 1


def bfs(nx, ny, ds):
    xf = R.geometric(0, 30, nx, ds)
    yf = np.linspace(-0.5, 0.5, ny + 1)
    yc = 0.5 * (yf[1:] + yf[:-1])
    W = R.Side(np.where(yc > 0, R.INLET, R.WALL), np.where(yc > 0, 24 * yc * (0.5 - yc), 0.0), np.zeros(ny))
    s = R.Solver(xf, yf, nu=1 / 800, W=W, E=R.Side.uniform(ny, R.OUTLET),
                 S=R.Side.uniform(nx, R.WALL), N=R.Side.uniform(nx, R.WALL))
    t = time.time()
    it = s.solve(iters=1000, tol=1e-10, anderson=5)
    print(f"[bfs {nx}x{ny}] {it} iterations {time.time() - t:.0f} s", file=sys.stderr)
    xc = s.xce[1:-1]
    lo = [z for z in zeros(xc, s.wall_shear("S")) if z > 0.5]     # skip the corner eddy at the step
    up = zeros(xc, s.wall_shear("N"))
    return dict(n=f"{nx}x{ny}", it=it, xr=lo[0], xs_up=up[0], xr_up=up[1], res=s.history[-1][0])


def main():
    print("rans2d laminar verification")
    print("1a. periodic plane Poiseuille, stretched grid, max |u - exact| / u_max")
    e = {ny: poiseuille_periodic(ny) for ny in (10, 20, 40)}
    for ny, v in e.items():
        print(f"   ny {ny:3d}: {v:.3e}")
    print(f"   observed order (20->40): {np.log2(e[20] / e[40]):.2f}")
    print("1b. inlet/outlet plane Poiseuille, uniform grid: max |u - exact| / u_max at x = 3, rel. error of dp/dx")
    for ny in (10, 20):
        err, edp = poiseuille_inout(ny)
        print(f"   ny {ny:3d}: u error {err:.3e}, dp/dx error {edp:+.3e}")
    print("2. laminar backward-facing step, Re = 800 (U_mean H / nu), lengths in H (= 2 step heights)")
    print("   reference Gartling (1990): see data/gartling_bfs/README.md")
    rows = [bfs(150, 40, 0.02), bfs(300, 80, 0.01), bfs(450, 120, 0.02 / 3)]
    print(f"   {'grid':>8} {'iters':>5} {'x_r lower':>9} {'x_s upper':>9} {'x_r upper':>9} {'final dvel':>10}")
    for r in rows:
        print(f"   {r['n']:>8} {r['it']:5d} {r['xr']:9.3f} {r['xs_up']:9.3f} {r['xr_up']:9.3f} {r['res']:10.1e}")
    a, b = rows[-2:]
    print(f"   grid change (two finest): x_r lower {b['xr'] / a['xr'] - 1:+.4f}, x_s upper {b['xs_up'] / a['xs_up'] - 1:+.4f},"
          f" x_r upper {b['xr_up'] / a['xr_up'] - 1:+.4f}")
    print(f"   lower reattachment in step heights (finest grid): x_r/h = {2 * b['xr']:.2f};"
          f" upper bubble length {b['xr_up'] - b['xs_up']:.3f} H = {2 * (b['xr_up'] - b['xs_up']):.2f} h")
    x = [r["xr"] for r in rows]
    p = np.log((x[1] - x[0]) / (x[2] - x[1])) / np.log(1.5) if (x[2] - x[1]) * (x[1] - x[0]) > 0 else float("nan")
    print(f"   x_r lower: observed order (approx., grid ratios 2 and 1.5) {p:.2f}")


if __name__ == "__main__":
    main()
