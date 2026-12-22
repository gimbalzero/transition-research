"""EB-RSM (Manceau 2015, as published) on the smooth plane channel against published 1-D values, then the pipe.

Run:  python validation/turbmom_b1d_rsm_channel.py
Expected values and pass line: reports/turbmom_ops/b1d/rsm_reproduction.md (committed before these runs).
Grids are cells across the half channel or the radius; the tanh stretching is chosen so that the first face is at
y+ = 0.4 on 100 cells and is kept while doubling. Starts: nu_t = factor x min(0.41 u_tau d, 0.09 u_tau L).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm as m  # noqa: E402

PUBLISHED = {178.1: (7.98, 18.41), 392.2: (6.34, 20.20), 587.2: (5.70, 21.19)}
PIPE = [180.0, 360.0, 1000.0]
GRIDS = (100, 200, 400)


def centre(s, q, comp, at):
    """Value on a plane of symmetry or the axis, by a parabola with zero slope there."""
    i, j = (-1, -2) if at > s.yc[-1] else (0, 1)
    d1, d2 = (at - s.yc[i])**2, (at - s.yc[j])**2
    return q[i, comp] + (q[i, comp] - q[j, comp]) * d1 / (d2 - d1)


def solve(case, n, factor=1.0, tol=1e-9):
    s = m.Solver(case, n)
    q, info = s.solve(s.start(factor), tol=tol, max_iter=300)
    return s, q, info


def one(kind, re):
    case = m.channel(re) if kind == "channel" else m.pipe(re)
    case.stretch = m.stretch_for(re)
    comp = 0 if kind == "channel" else 1
    print("\n%s Re_tau %.1f  (stretch %.4f)" % (kind, re, case.stretch))
    print("     n  start  tol      Ub+        Cf x 1e3   Uc+      max nu_t/nu   converged  iters")
    out = {}
    for n, factor, tol in [(g, 1.0, 1e-9) for g in GRIDS] + [(200, 10.0, 1e-9), (200, 1.0, 1e-10)]:
        s, q, info = solve(case, n, factor, tol)
        ub = s.bulk(q, comp)
        uc = centre(s, q, comp, 1.0 if kind == "channel" else 0.0)
        out[(n, factor, tol)] = (ub, 2e3 / ub**2, uc)
        print("  %4d  %5.0f  %.0e  %.6f  %.6f  %.5f  %9.2f     %s       iters %d"
              % (n, factor, tol, ub, 2e3 / ub**2, uc, s.max_nut_ratio(q), info["converged"], info["iters"]))
    a, b = out[(200, 1.0, 1e-9)], out[(400, 1.0, 1e-9)]
    print("  grid 200 -> 400: Cf %.4f%%, Uc+ %.4f%%" % (100 * (b[1] / a[1] - 1), 100 * (b[2] / a[2] - 1)))
    two = out[(200, 10.0, 1e-9)]
    print("  second start against first (200): Cf %.2e%%; tighter tolerance: Cf %.2e%%"
          % (100 * (two[1] / a[1] - 1), 100 * (out[(200, 1.0, 1e-10)][1] / a[1] - 1)))
    return b


if __name__ == "__main__":
    verdicts = []
    for re, (cf_pub, uc_pub) in PUBLISHED.items():
        ub, cf, uc = one("channel", re)
        dcf, duc = 100 * (cf / cf_pub - 1), 100 * (uc / uc_pub - 1)
        ok = abs(dcf) <= 1.0 and abs(duc) <= 0.5
        verdicts.append(ok)
        print("  published Cf %.2f, Uc+ %.2f; ours %.4f, %.3f; difference %+.2f%%, %+.2f%%  -> %s"
              % (cf_pub, uc_pub, cf, uc, dcf, duc, "PASS" if ok else "MISS"))
    print("\nchannel points within the pass line: %d of %d" % (sum(verdicts), len(verdicts)))
    for re in PIPE:
        ub, cf, uc = one("pipe", re)
        print("  pipe Re_tau %.0f: Ub+ %.4f, lambda %.6f, Re_b %.0f" % (re, ub, 8 / ub**2, 2 * re * ub))
