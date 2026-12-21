"""rans2d (src/turbmom/rans2d.py) with the closure PT2 (principle-pt2, D87) on the ZPG plate of the SU2 cross-check
(tools/su2_pt2_run.py, case zpg): the same mesh (SU2's nodes are rans2d's cell faces), the same inflow (the in-house
Re_theta 677 DNS profile, U_e = 1, nu = 1, v = 0), no-slip wall for the whole bottom, pressure outlets on the right and
the top. l is refreshed every --update iterations (route (a)'s analogue: l frozen between refreshes) and relaxed by
--relax (0.3: the port plan's first remedy against the iteration chattering at the rule's discontinuities; with relax 1
the wall shear of a coarse run swung by 4-8 % between blocks, with 0.3 by 0.6 %). The run does a fixed budget of --iters
outer iterations in blocks of 50 and reports C_f at the nine stations as the mean over the last 5 blocks, with the
spread (max - min over those blocks) as the numerical uncertainty of the number. Grids: G1 = the SU2 plate's G1 mesh
(192 x 96); G0 = every second node of it (96 x 48); G2 = the SU2 plate's G2 mesh (384 x 192). Writes reports/turbmom_ops/pt2_su2/pt2_rans2d_zpg_<grid>.csv
(C_f at the nine stations, spread) and _curve.csv (last block).

    python tools/pt2_rans2d_plate.py --grid G0|G1 [--update 10] [--relax 0.3] [--iters 600]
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
    ap.add_argument("--grid", choices=["G0", "G1", "G2"], required=True)
    ap.add_argument("--update", type=int, default=10)
    ap.add_argument("--relax", type=float, default=0.3)
    ap.add_argument("--iters", type=int, default=600)
    ap.add_argument("--out", default=T.OUT)
    ap.add_argument("--stop-tol", type=float, default=0.0, help="0: fixed budget --iters. >0: stop when the nine C_f stations changed by less than this (relative, each) over 3 consecutive blocks of 50, else at --iters")
    ap.add_argument("--top", choices=["outlet", "lid"], default="outlet", help="outlet: pressure outlet (default); lid: v = 0, u = U_e = 1 imposed on the top (a diagnostic of the free-stream distortion; SU2 has MARKER_FAR there)")
    ap.add_argument("--tag", default="", help="suffix of the output names")
    ap.add_argument("--dump", default=None, help="npz with cell-centre x, y, u, v, p and l at the end (for the station diff against SU2)")
    a = ap.parse_args()
    xf, yf = T.plate_xy("G2" if a.grid == "G2" else "G1")
    if a.grid == "G0":
        xf, yf = xf[::2], yf[::2]
    nx, ny = len(xf) - 1, len(yf) - 1
    yc = 0.5 * (yf[1:] + yf[:-1])
    uin = T.inflow_profile(yc)
    W = R.Side(np.full(ny, R.INLET, int), uin, np.zeros(ny), {})
    cl = R.PT2(update_every=a.update, relax=a.relax)
    s = R.Solver(xf, yf, 1.0, W=W, E=R.Side.uniform(ny, R.OUTLET), S=R.Side.uniform(nx, R.WALL),
                 N=R.Side.uniform(nx, R.OUTLET) if a.top == "outlet" else R.Side.uniform(nx, R.INLET, un=0.0, ut=1.0), closure=cl)
    t0 = time.time()
    xc = 0.5 * (xf[1:] + xf[:-1])
    blocks = []
    for b in range(a.iters // 50):
        s.solve(iters=50, tol=0.0, anderson=0, min_iters=50)
        ue = s.cell_u()[:, -1]; u = s.cell_u()
        th = np.array([np.trapezoid((u[i] / ue[i]) * (1 - u[i] / ue[i]), yc) for i in range(nx)])
        cf = 2 * s.wall_shear("S") / ue ** 2
        ok = xc > 0
        blocks.append((th, cf, [float(np.interp(r, th[ok], cf[ok])) for r in T.ZPG_RT]))
        stopped = None
        if a.stop_tol > 0 and len(blocks) >= 4:
            ch = [np.max(np.abs(np.array(blocks[-k][2]) / np.array(blocks[-k - 1][2]) - 1.0)) for k in (1, 2, 3)]
            if max(ch) < a.stop_tol:
                stopped = f"stop test: nine C_f stations changed < {a.stop_tol:g} over 3 consecutive blocks of 50 (max {max(ch):.1e})"
        print(f"block {b} cf(4061) {blocks[-1][2][-1]:.7f} theta_end {th[-1]:.1f} dvel {s.history[-1][0]:.2e} ({time.time() - t0:.0f} s)",
              file=sys.stderr, flush=True)
        if stopped:
            break
    last = np.array([b[2] for b in blocks[-5:]])
    st = list(last.mean(axis=0)); spread = list((last.max(axis=0) - last.min(axis=0)) / last.mean(axis=0))
    th, cf = blocks[-1][0], blocks[-1][1]
    ro_dt = time.time() - t0
    it = 50 * len(blocks)
    os.makedirs(a.out, exist_ok=True)
    base = os.path.join(a.out, f"pt2_rans2d_zpg_{a.grid}{a.tag}")
    stop = stopped or (f"fixed budget {it} iterations (mean of the last 5 blocks of 50)" if a.stop_tol <= 0 else
                       f"NOT CONVERGED: stop test not met in {it} iterations (mean of the last 5 blocks of 50)")
    with open(base + ".csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case", "grid", "cells", "iterations", "stop", "Re_theta", "cf", "spread", "theta_end", "relax", "wall_s", "constants"])
        for rt, c, sp in zip(T.ZPG_RT, st, spread):
            w.writerow(["zpg", a.grid, nx * ny, it, stop, rt, repr(c), repr(sp), repr(float(th[-1])), a.relax, round(ro_dt, 1), T.CONSTANTS])
    with open(base + "_curve.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["x", "Re_theta", "cf"])
        for i in range(0, nx, 2):
            w.writerow([repr(float(xc[i])), repr(float(th[i])), repr(float(cf[i]))])
    if a.dump:
        np.savez(a.dump, x=xc, y=yc, u=s.cell_u(), p=s.p, l=s.st["l"], theta=th, cf=cf)
    print(f"DONE rans2d zpg {a.grid}: {stop}; cf {[round(c, 7) for c in st]}; spread {max(spread):.2e}", flush=True)


if __name__ == "__main__":
    main()
