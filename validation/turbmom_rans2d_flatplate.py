"""2-D RANS verification: NASA TMR zero-pressure-gradient flat plate, SA (noft2) model.

Solver-vs-solver check of src/turbmom/rans2d.py against the TMR reference solutions
(data/tmr_flatplate/README.md): skin friction at x = 0.97 and plate drag
C_D = (1/2) int_0^2 C_f dx (reference length 2). Grids: the TMR 69x49 and 137x97 grids
(exact coordinates) and the 137x97 grid bisected in both directions (273x193-equivalent).
Incompressible, Re = 5e6 per unit length, velocity inlet u = 1 with nu~ = 3 nu, pressure
outlet at x = 2 and at y = 1, symmetry on y = 0 for x < 0, no-slip plate for 0 < x < 2.

Usage: python validation/turbmom_rans2d_flatplate.py [grid ...]   (grids: 69, 137, 273; default 69 137 273)
"""
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import rans2d as R  # noqa: E402

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "tmr_flatplate")
RE = 5e6
X97 = 0.970084071


def grid(level):
    if level in ("69", "137"):
        n = {"69": "69x49", "137": "137x97"}[level]
        return (np.loadtxt(os.path.join(DATA, f"grid_{n}_x.txt")), np.loadtxt(os.path.join(DATA, f"grid_{n}_y.txt")))
    x, y = grid("137")
    bis = lambda a: np.sort(np.concatenate([a, 0.5 * (a[1:] + a[:-1])]))
    return bis(x), bis(y)


def run(level):
    xf, yf = grid(level)
    nu = 1.0 / RE
    nx, ny = len(xf) - 1, len(yf) - 1
    xc = 0.5 * (xf[1:] + xf[:-1])
    S = R.Side(np.where(xc > 0, R.WALL, R.SYM), np.zeros(nx), np.zeros(nx))
    W = R.Side.uniform(ny, R.INLET, un=1.0, nut=3 * nu)
    s = R.Solver(xf, yf, nu, W=W, E=R.Side.uniform(ny, R.OUTLET), S=S, N=R.Side.uniform(nx, R.OUTLET),
                 closure=R.SA(cfl=1.0))
    t = time.time()
    it = s.solve(iters=3000, tol=1e-9, anderson=8)
    cf = 2 * s.wall_shear("S")
    m = xc > 0
    cd = 0.5 * np.sum(cf[m] * np.diff(xf)[m])
    # C_f at x = 0.97 by linear interpolation between the bracketing cell centres
    cf97 = float(np.interp(X97, xc, cf))
    print(f"[{level}] {it} iterations, {time.time() - t:.0f} s", file=sys.stderr)
    return dict(n=f"{nx}x{ny}", it=it, cf97=cf97, cd=cd, res=s.history[-1], nutmax=float(s.nut.max() / nu))


def main():
    levels = sys.argv[1:] or ["69", "137", "273"]
    ref = np.loadtxt(os.path.join(DATA, "cf_incomp_results_sa.dat"), comments=("#", "v", "z"), max_rows=5)
    cf_inc = ref[0, 3]
    print("TMR flat plate, SA-noft2, Re = 5e6/unit length, incompressible 2-D RANS (rans2d.py)")
    print(f"reference C_f(0.97): FUN3D incompressible, 545x385 grid = {cf_inc:.6f};"
          f" CFL3D compressible M=0.2, 545x385 = 0.002706")
    print("reference C_D (compressible M=0.2, 545x385): CFL3D 0.002860, FUN3D 0.002852")
    rows = [run(lv) for lv in levels]
    print(f"{'grid (cells)':>14} {'iters':>6} {'C_f(0.97)':>10} {'err vs inc':>10} {'C_D':>9} {'err vs CFL3D':>12}"
          f" {'nut/nu max':>10} {'final dvel':>10} {'final dturb':>11}")
    for r in rows:
        print(f"{r['n']:>14} {r['it']:6d} {r['cf97']:10.6f} {r['cf97'] / cf_inc - 1:+10.4f} {r['cd']:9.6f}"
              f" {r['cd'] / 0.002860 - 1:+12.4f} {r['nutmax']:10.1f} {r['res'][0]:10.1e} {r['res'][1]:11.1e}")
    if len(rows) >= 2:
        a, b = rows[-2], rows[-1]
        print(f"two finest grids: C_f(0.97) differ {b['cf97'] / a['cf97'] - 1:+.4f}, C_D differ {b['cd'] / a['cd'] - 1:+.4f}")


if __name__ == "__main__":
    main()
