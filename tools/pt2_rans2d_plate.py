"""rans2d (src/turbmom/rans2d.py) with the closure PT2 (principle-pt2, D87) on the ZPG plate of the SU2 cross-check
(tools/su2_pt2_run.py, case zpg): the same mesh (SU2's nodes are rans2d's cell faces), the same inflow (the in-house
Re_theta 677 DNS profile, U_e = 1, nu = 1, v = 0), no-slip wall for the whole bottom, pressure outlets on the right and
the top. l is refreshed every --update iterations (route (a)'s analogue: l frozen between refreshes) and relaxed by
--relax; the run stops when the velocity and l changes are below 1e-8 (or --iters). Writes
reports/turbmom_ops/pt2_su2/pt2_rans2d_zpg_<grid>.csv (C_f at the nine stations) and _curve.csv.

    python tools/pt2_rans2d_plate.py --grid G1|G2 [--update 10] [--iters 3000]
"""
import argparse
import csv
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "src"))
import su2_pt2_run as T  # noqa: E402
from turbmom import rans2d as R  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--grid", choices=["G1", "G2"], required=True)
    ap.add_argument("--update", type=int, default=10)
    ap.add_argument("--iters", type=int, default=3000)
    ap.add_argument("--tol", type=float, default=1e-8)
    ap.add_argument("--out", default=T.OUT)
    a = ap.parse_args()
    xf, yf = T.plate_xy(a.grid)
    nx, ny = len(xf) - 1, len(yf) - 1
    yc = 0.5 * (yf[1:] + yf[:-1])
    uin = T.inflow_profile(yc)
    W = R.Side(np.full(ny, R.INLET, int), uin, np.zeros(ny), {})
    cl = R.PT2(update_every=a.update)
    s = R.Solver(xf, yf, 1.0, W=W, E=R.Side.uniform(ny, R.OUTLET), S=R.Side.uniform(nx, R.WALL),
                 N=R.Side.uniform(nx, R.OUTLET), closure=cl)
    t0 = time.time()
    it = s.solve(iters=a.iters, tol=a.tol, anderson=0, min_iters=3 * a.update,
                 verbose=10, monitor=None)
    ro_dt = time.time() - t0
    xc = 0.5 * (xf[1:] + xf[:-1])
    ue = s.cell_u()[:, -1]
    u = s.cell_u()
    th = np.array([np.trapezoid((u[i] / ue[i]) * (1 - u[i] / ue[i]), yc) for i in range(nx)])
    cf = 2 * s.wall_shear("S") / ue ** 2
    ok = xc > 0
    st = [float(np.interp(r, th[ok], cf[ok])) for r in T.ZPG_RT]
    os.makedirs(a.out, exist_ok=True)
    base = os.path.join(a.out, f"pt2_rans2d_zpg_{a.grid}")
    stop = "converged" if it < a.iters else f"NOT CONVERGED: {a.iters} iterations"
    with open(base + ".csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case", "grid", "cells", "iterations", "stop", "Re_theta", "cf", "theta_end", "wall_s", "constants"])
        for rt, c in zip(T.ZPG_RT, st):
            w.writerow(["zpg", a.grid, nx * ny, it, stop, rt, repr(c), repr(float(th[-1])), round(ro_dt, 1), T.CONSTANTS])
    with open(base + "_curve.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["x", "Re_theta", "cf"])
        for i in range(0, nx, 2):
            w.writerow([repr(float(xc[i])), repr(float(th[i])), repr(float(cf[i]))])
    print(f"DONE rans2d zpg {a.grid}: {stop} ({it} it); cf {[round(c, 7) for c in st]}", flush=True)


if __name__ == "__main__":
    main()
