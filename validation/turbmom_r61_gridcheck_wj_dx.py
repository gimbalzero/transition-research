"""Result 61 grid check, part 1: the wall jet's streamwise step and fitting window (reports/turbmom_ops/r61_gridcheck.md).

The scorecard_k_r61 grid check found wall jet S 0.0671 (wj_dx 0.005) against 0.0789 (wj_dx 0.01). This script marches
the scorecard's Result 61 wall jet (validation/turbmom_r61_gridcheck_common.py; rule and constants unchanged) on the
scorecard's wall-normal grid at dx_frac 0.01, 0.0085, 0.0075, 0.005, 0.0025, 0.00125, prints S, y_m/y_1/2, the 1% edge
de/y_1/2 and the outer tail u/U_m at 2.4 y_1/2, then marches dx 0.005 and 0.0025 four times further (x 2.4e6) to give
S over other downstream windows and the local S against Re_m = U_m y_1/2 / nu.

    python validation/turbmom_r61_gridcheck_wj_dx.py > validation/turbmom_r61_gridcheck_wj_dx.log
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r61_gridcheck_common as C  # noqa: E402


# Rounding floor for an observed order (nightly_drift.md, P7): this march's values move by up to about 1e-4 in S
# between AVX-512 and AVX2 machines, so an order computed from differences that small flips sign. Below 0.5% of the
# value a difference is reported but no order or Richardson value is derived from it.
def richardson_or_floor(vals, fmt):
    d1, d2 = vals[1] - vals[0], vals[2] - vals[1]
    if min(abs(d1), abs(d2)) < 0.005 * abs(vals[2]):
        return "; a difference is below the rounding floor (0.5% of the value): no observed order"
    rr = C.richardson(*vals)
    return f"; observed order {rr['p']:.2f}, Richardson {fmt.format(rr['f_inf'])}" if rr else "; not monotone"

DXS = (0.01, 0.0085, 0.0075, 0.005, 0.0025, 0.00125)
LONG = (0.005, 0.0025)
WINDOWS = ((1.5e5, 3e5), (3e5, 6e5), (6e5, 1.2e6), (1.2e6, 2.4e6))

if __name__ == "__main__":
    jobs = [(d, None, None, 6e5) for d in DXS] + [(d, None, None, 2.4e6) for d in LONG]
    R = C.pool_map(C.wj, sorted(jobs, key=lambda j: -j[3] / j[0]), procs=3)
    R = {(r["dx"], r["x_end"]): r for r in R}
    print(__doc__.split("\n\n")[0])
    print("model r61:", C.M61)
    print("bands: S 0.073-0.081, y_m/y_1/2 0.13-0.17; scorecard primary wj_dx 0.005, coarse 0.01; x_end 6e5, fit x > x_end/2")
    print()
    print("1. Streamwise step on the scorecard grid (501 points), x_end 6e5")
    print("   dx_frac   S        y_m/y_1/2  de/y_1/2  u/U_m at 2.4 y_1/2  lam_E/W  momentum monotone")
    for d in DXS:
        r = R[(d, 6e5)]
        print(f"   {d:<8g}  {r['S']:.5f}  {r['ym']:.4f}     {r['de']:.3f}     {r['tail']:.4f}              {r['lamW']:.3f}    {r['ok']}")
    s = [R[(d, 6e5)]["S"] for d in (0.005, 0.0025, 0.00125)]
    print(f"   finest three (0.005, 0.0025, 0.00125): differences {s[1] - s[0]:+.5f}, {s[2] - s[1]:+.5f}"
          + richardson_or_floor(s, "S {:.5f}"))
    ym = [R[(d, 6e5)]["ym"] for d in (0.005, 0.0025, 0.00125)]
    print(f"   y_m/y_1/2 finest three: {ym[0]:.4f} {ym[1]:.4f} {ym[2]:.4f}" + richardson_or_floor(ym, "{:.4f}"))
    print()
    print("2. Downstream fitting window (records of the x_end 2.4e6 marches; the scorecard window is (3e5, 6e5])")
    print("   window x          " + "   ".join(f"dx {d:<6g}" for d in LONG) + "   Re_m at window ends")
    for lo, hi in WINDOWS:
        r0 = R[(LONG[0], 2.4e6)]
        rem = np.interp([lo, hi], r0["x"], r0["Rem"])
        print(f"   {lo:8.3g}-{hi:<8.3g} " + "   ".join(f"{C.window_S(R[(d, 2.4e6)], lo, hi):.5f}  " for d in LONG)
              + f"   {rem[0]:7.0f}-{rem[1]:.0f}")
    print("   at the end (x 2.4e6): " + "; ".join(f"dx {d:g}: y_m/y_1/2 {R[(d, 2.4e6)]['ym']:.4f}, de/y_1/2 "
                                               f"{R[(d, 2.4e6)]['de']:.3f}" for d in LONG))
    print()
    print("3. Local S = dy_1/2/dx against Re_m (dx 0.0025, x_end 2.4e6; every 8th record)")
    r = R[(0.0025, 2.4e6)]; x = np.array(r["x"]); Sl = np.gradient(np.array(r["yh"]), x)
    for i in range(0, len(x), 8):
        print(f"   x {x[i]:10.0f}  Re_m {r['Rem'][i]:7.0f}  S_local {Sl[i]:.4f}  y_m/y_1/2 {r['ymh'][i]:.3f}  de/y_1/2 {r['deh'][i]:.3f}")
    print()
    print("4. The dx 0.01 outlier: 1% edge de/y_1/2 along the march (every 10th record)")
    for d in (0.01, 0.005):
        r = R[(d, 6e5)]
        print(f"   dx {d:<6g}" + " ".join(f"{v:.2f}" for v in r["deh"][::10]))
    out = {f"{k[0]}_{k[1]:g}": {kk: v for kk, v in r.items()} for k, r in R.items()}
    json.dump(out, open(Path(__file__).with_suffix(".json"), "w"), indent=0)
