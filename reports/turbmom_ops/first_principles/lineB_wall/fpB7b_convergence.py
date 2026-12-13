"""fpB7b: convergence diagnostic for LOOPB7, run AFTER its verdict (S3 failed: 9% change of the ratio between
N = 200, 10 x 12 directions and N = 300, 14 x 16). Separates the collocation size from the direction count.
Does not change the LOOPB7 verdict. Owner sandbox, line B, 2026-12-13. Screen-grade."""
import os
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fpB7_home_rate as b7                                                         # noqa: E402

if __name__ == "__main__":
    print("   N   directions   ratio ww/uu   slope uu   slope ww")
    with ProcessPoolExecutor(4) as ex:
        for N, nt, nph in ((200, 10, 12), (300, 10, 12), (200, 14, 16), (200, 20, 24), (300, 20, 24), (200, 28, 32)):
            win, Z, _, _ = b7.foot_home(ex, N, nt, nph, 1.648, 0.5, 0.5)
            print(f"  {N:3d}   {nt:2d} x {nph:2d}       {win[2]/win[0]:.4f}      {-win[0]/Z:.3f}     {-win[2]/Z:.3f}", flush=True)
