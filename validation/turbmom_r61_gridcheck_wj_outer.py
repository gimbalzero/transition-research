"""Result 61 grid check, part 3: the wall jet's outer wall-normal spacing to convergence (reports/turbmom_ops/r61_gridcheck.md).

Part 2 (turbmom_r61_gridcheck_wj_dy.log) shows that S moves with the spacing above y = 2000 only. This script keeps the
scorecard spacing below 2000 (274 geometric points) and doubles the points above 2000 five times (226 ... 7201; ratio
per cell 1.0343 ... 1.0011), at dx_frac 0.005, with dx_frac 0.0025 at 901, 1801 and 3601 as the step check, and one
x 2.4e6 march at 3601 for the fitting window on a resolved grid. Rule and constants unchanged
(validation/turbmom_r61_gridcheck_common.py).

    python validation/turbmom_r61_gridcheck_wj_outer.py > validation/turbmom_r61_gridcheck_wj_outer.log
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r61_gridcheck_common as C  # noqa: E402

NOUT = (226, 451, 901, 1801, 3601, 7201)
NOUT_D25 = (901, 1801, 3601)
WINDOWS = ((1.5e5, 3e5), (3e5, 6e5), (6e5, 1.2e6), (1.2e6, 2.4e6))


def run(dx, n_out, x_end):
    return C.wj(dx, 274, n_out, x_end)


if __name__ == "__main__":
    jobs = [(0.005, n, 6e5) for n in NOUT] + [(0.0025, n, 6e5) for n in NOUT_D25] + [(0.005, 3601, 2.4e6)]
    out = C.pool_map(run, sorted(jobs, key=lambda j: -j[1] * j[2] / j[0]), procs=3)
    R = {(r["dx"], r["n_out"], r["x_end"]): r for r in out}
    print(__doc__.split("\n\n")[0])
    print("bands: S 0.073-0.081, y_m/y_1/2 0.13-0.17; scorecard: 226 points above 2000, dx_frac 0.005 (primary) / 0.01 (coarse)")
    print()
    print("1. Points above y = 2000 (274 below), x_end 6e5")
    print("   n_out  cell ratio  S (dx 0.005)  S (dx 0.0025)  y_m/y_1/2 (dx 0.005)  de/y_1/2  u/U_m at 2.4 y_1/2")
    for n in NOUT:
        r = R[(0.005, n, 6e5)]; r2 = R.get((0.0025, n, 6e5))
        ratio = (C.YTOP / C.Y1) ** (1 / (n - 1))
        print(f"   {n:<5d}  {ratio:.5f}     {r['S']:.5f}       " + (f"{r2['S']:.5f}" if r2 else "  -    ")
              + f"        {r['ym']:.4f}                {r['de']:.3f}     {r['tail']:.5f}")
    S = [R[(0.005, n, 6e5)]["S"] for n in NOUT]
    Y = [R[(0.005, n, 6e5)]["ym"] for n in NOUT]
    print("   successive changes in S: " + ", ".join(f"{100 * (S[i + 1] / S[i] - 1):+.1f}%" for i in range(len(S) - 1)))
    print("   successive changes in y_m/y_1/2: " + ", ".join(f"{100 * (Y[i + 1] / Y[i] - 1):+.1f}%" for i in range(len(Y) - 1)))
    for name, v, fmt in (("S", S, ".5f"), ("y_m/y_1/2", Y, ".4f")):
        for i in range(len(v) - 2):
            rr = C.richardson(*v[i:i + 3])
            print(f"   {name} Richardson on n_out {NOUT[i]}/{NOUT[i + 1]}/{NOUT[i + 2]}: "
                  + (f"order {rr['p']:.2f}, extrapolated {rr['f_inf']:{fmt}}" if rr else "not monotone"))
    print("   step check (dx 0.005 vs 0.0025): " + "; ".join(
        f"n_out {n}: {100 * (R[(0.0025, n, 6e5)]['S'] / R[(0.005, n, 6e5)]['S'] - 1):+.1f}%" for n in NOUT_D25))
    print()
    print("2. Fitting window on the resolved grid (n_out 3601, dx 0.005, x_end 2.4e6)")
    r = R[(0.005, 3601, 2.4e6)]
    for lo, hi in WINDOWS:
        rem = np.interp([lo, hi], r["x"], r["Rem"])
        print(f"   x {lo:8.3g}-{hi:<8.3g}  S {C.window_S(r, lo, hi):.5f}   Re_m {rem[0]:7.0f}-{rem[1]:.0f}")
    x = np.array(r["x"]); Sl = np.gradient(np.array(r["yh"]), x)
    print("   local S / y_m/y_1/2 at x 3e5, 6e5, 1.2e6, 2.4e6: " + "; ".join(
        f"{np.interp(xx, x, Sl):.4f} / {np.interp(xx, x, r['ymh']):.3f}" for xx in (3e5, 6e5, 1.2e6, 2.4e6)))
    json.dump({f"{k[0]}_{k[1]}_{k[2]:g}": v for k, v in R.items()}, open(Path(__file__).with_suffix(".json"), "w"), indent=0)
