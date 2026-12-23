"""Exact-limit check for P2 (reports/turbmom_ops/ideas/v2_p2_frame.md, section 4): the ring law l_pipe/l_channel - 1 = -(1/2) y/R against
the elliptic-blending stress model's own pipe and channel at equal Re_tau, published constants, very high Re_tau.  No data, no row.
The law is first order in y/R and holds for y+ large: the slope is read at y/R 0.0003 to 0.08 and should approach -0.5 as y/R falls."""
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_rsm as M  # noqa: E402

ETA = np.array([0.0003, 0.0006, 0.00125, 0.0025, 0.005, 0.01, 0.02, 0.04, 0.08])


def length(job):
    """ln l at distance ETA (radius or half gap 1), from tau - S/Re."""
    kind, Rt, n = job
    case = getattr(M, kind)(Rt)
    case.stretch = M.stretch_for(Rt, n=n, y1p=0.4)
    s = M.Solver(case, n)
    q, info = s.solve(s.start(1.0), tol=1e-9, max_iter=400)
    comp, stress = (0, 5) if kind == "channel" else (1, 6)
    d = s.yc if kind == "channel" else 1 - s.yc
    o = np.argsort(d)
    d, U, uv = d[o], q[o, comp], np.abs(q[o, stress])
    S = CubicSpline(np.r_[0, d], np.r_[0, U])(d, 1)
    k = (q[o, 2] + q[o, 3] + q[o, 4]) / 2
    f = [CubicSpline(np.log(d), v) for v in (np.log(np.sqrt(uv) / S), np.log(k), np.log(q[o, 8]))]
    balance = float(np.max(np.abs(uv + S / Rt - (1 - d))[5:-5]))
    return job, bool(info["converged"]), balance, [g(np.log(ETA)) for g in f]


if __name__ == "__main__":
    jobs = [(kind, Rt, n) for Rt, ns in ((20000.0, (200, 400)), (80000.0, (400,)), (1e6, (400, 800)), (4e6, (800,))) for n in ns for kind in ("channel", "pipe")]
    with Pool(3) as pool:
        out = {j: r for j, *r in pool.map(length, jobs, chunksize=1)}
    print("y/R                       ", *(f"{e:8.4f}" for e in ETA))
    for Rt, n in sorted({(j[1], j[2]) for j in jobs}):
        a, b = out[("channel", Rt, n)], out[("pipe", Rt, n)]
        print(f"Re_tau {Rt:.0f}, {n} cells: converged {a[0]} {b[0]}; stress balance off by {a[1]:.1e}, {b[1]:.1e} of tau_w")
        for name, i in (("l", 0), ("k", 1), ("eps", 2)):
            print(f"  (ln {name:3s} pipe - channel)/(y/R)", *(f"{v:8.3f}" for v in (b[2][i] - a[2][i]) / ETA))
