"""Rough-wall option of our rule, first code (src/turbmom/b1d_rough.py): the 16 agreement cases of
reports/turbmom_ops/b1d/rough_equations.md section 4, at two grids and from two starts.  No benchmark row, no data."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_rough as R  # noqa: E402
from turbmom import b1d_v1 as V  # noqa: E402

C, P, T, K, N = "rough_channel", "rough_pipe", "two_walls", "rough_couette", "rough_annulus"
CASES = [
    dict(flow=C, Re_tau=500, ks=0.03), dict(flow=C, Re_tau=2500, ks=0.01), dict(flow=C, Re_tau=300, ks=0.4),
    dict(flow=P, Re_b=5e4, ks=0.01), dict(flow=P, Re_b=3e5, ks=0.05), dict(flow=P, Re_b=2e6, ks=0.02),
    dict(flow=T, Re_star=1000, ks=(0.05, 0)), dict(flow=T, Re_star=5000, ks=(0.04, 0)),
    dict(flow=T, Re_star=600, ks=(0.02, 0.1)),
    dict(flow=K, Re_c=12000, ks=(0.05, 0.05)), dict(flow=K, Re_c=20000, ks=(0.1, 0)), dict(flow=K, Re_c=5000, ks=(0.03, 0)),
    dict(flow=N, alpha=0.5, R_b=4e4, ks=(0.03, 0)), dict(flow=N, alpha=0.2, R_b=1e5, ks=(0.05, 0.05)),
    dict(flow=N, alpha=0.8, R_b=2.5e4, ks=(0, 0.04)),
    dict(flow=C, Re_tau=500, ks=0.0)]

if __name__ == "__main__":
    y, U, B0 = R.canonical()
    print(f"B0 {B0:.6f}  onset k_s+ {np.exp(V.KAPPA * (R.BS - B0)):.5f}")
    print("case, output, value on 6400 intervals, change from 3200, change with the second start (relative)")
    worst = 0.0
    for i, case in enumerate(CASES, 1):
        screen = dict(case, row_flow="screen")
        fine, coarse = R.solve(screen, 6400, law=R.sand, form="shift")[0], R.solve(screen, 3200, law=R.sand, form="shift")[0]
        other = R.solve(screen, 6400, start=2, law=R.sand, form="shift")[0]
        for q, v in fine.items():
            worst = max(worst, abs(coarse[q] / v - 1))
            print(f"{i:3d} {case['flow']:14s} {q:10s} {v:.8g}  {coarse[q] / v - 1:+.1e}  {other[q] / v - 1:+.1e}")
    print(f"largest grid change {worst:.1e} (limit 5e-5): {'ok' if worst < 5e-5 else 'NOT CONVERGED'}")
    print("the same cases with the fully rough law (k_s only through its definition), 6400 intervals")
    for i, case in enumerate(CASES[:-1], 1):
        print(f"{i:3d} " + "  ".join(f"{q} {v:.8g}" for q, v in R.solve(dict(case, row_flow="rough_wall"), 6400, form="shift")[0].items()))
    same = R.solve(CASES[-1], 3200)[0]["Ub_plus"] == V.solve(dict(flow="channel", Re_tau=500), 3200)[0]["Ub_plus"]
    print(f"case 16, k_s = 0 equals version 1 bit for bit: {same}")
