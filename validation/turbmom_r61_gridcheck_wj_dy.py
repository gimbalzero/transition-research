"""Result 61 grid check, part 2: the wall jet's wall-normal grid, whole-grid and split (reports/turbmom_ops/r61_gridcheck.md).

Both scorecard configurations (primary and coarse) march the wall jet on the same wall-normal grid (geomspace(0.2, 4e6,
499) plus the wall), so the scorecard's grid check never refines it. This script refines it (rule and constants
unchanged; validation/turbmom_r61_gridcheck_common.py):
  (a) the whole grid, 499 / 999 / 1999 geometric points, at dx_frac 0.0025;
  (b) split at y = 2000 (the inner layer: y_m is 800-6000 along the march): the scorecard spacing (274 + 226 points),
      twice the points below 2000 only, twice the points above 2000 only, at dx_frac 0.005.

    python validation/turbmom_r61_gridcheck_wj_dy.py > validation/turbmom_r61_gridcheck_wj_dy.log
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r61_gridcheck_common as C  # noqa: E402


def whole(n, dx):
    return C.wj(dx, n_whole=n)


def split(n_in, n_out, dx):
    return C.wj(dx, n_in, n_out)


if __name__ == "__main__":
    A = C.pool_map(whole, [(n, 0.0025) for n in (1999, 999, 499)], procs=3)[::-1]
    B = C.pool_map(split, [(274, 226, 0.005), (547, 226, 0.005), (274, 451, 0.005)], procs=3)
    print(__doc__.split("\n\n")[0])
    print("bands: S 0.073-0.081, y_m/y_1/2 0.13-0.17")
    print()
    print("(a) whole grid refined, dx_frac 0.0025, x_end 6e5")
    print("   points   S        y_m/y_1/2  de/y_1/2")
    for r in A:
        print(f"   {r['n_whole']:<7d}  {r['S']:.5f}  {r['ym']:.4f}     {r['de']:.3f}")
    s = [r["S"] for r in A]; rr = C.richardson(*s)
    print(f"   differences {s[1] - s[0]:+.5f}, {s[2] - s[1]:+.5f}"
          + (f"; observed order {rr['p']:.2f}, Richardson S {rr['f_inf']:.5f}" if rr else "; not monotone"))
    print()
    print("(b) split at y = 2000, dx_frac 0.005, x_end 6e5")
    print("   points below / above 2000   S        y_m/y_1/2  de/y_1/2  change in S vs scorecard spacing")
    for r in B:
        print(f"   {r['n_in']:>4d} / {r['n_out']:<4d}                {r['S']:.5f}  {r['ym']:.4f}     {r['de']:.3f}     "
              f"{100 * (r['S'] / B[0]['S'] - 1):+.1f}%")
