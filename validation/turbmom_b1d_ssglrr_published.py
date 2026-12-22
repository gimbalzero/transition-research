"""SSG/LRR-omega: published numbers (baseline_rsm.md section 8). No benchmark row is solved.

Run:  python validation/turbmom_b1d_ssglrr_published.py
1. Plane channel against Yin (2026), arXiv:2612.09393, Table 1, row "SSG/LRR-omega" (a 1-D finite-volume code, 400 cells,
   first cell y+ = 0.12, C2^LRR = 0.52, Daly-Harlow diffusion). Pass line: C_f within 1%, U_c+ within 0.5%.
2. TMR flat plate, this model, CFL3D 545x385, u+(y+) near Re_theta = 10000 (file ssglrrrsm-upyp_cfl3d.dat on
   https://tmbwg.github.io/turbmodels/flatplate_val_ssglrrrsm.html; values below interpolated in log y+) against a
   channel at Re_tau 3000. Reported, no pass line: a boundary layer is not a channel.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402

YIN = {178.1: (8.80, 17.55), 392.2: (6.69, 19.53), 587.2: (5.93, 20.52)}          # Cf x 1e3, Uc+
TMR = [(1, 1.0), (2, 1.9978), (5, 4.8526), (10, 8.2719), (20, 11.3165), (30, 12.75), (50, 14.3415), (100, 16.287),
       (200, 18.1097)]


def solved(re_tau):
    m.check_not_a_row("channel", Re_tau=re_tau)
    case = m.channel(re_tau)
    seq = m.grid_sequence(case, 1, (200, 400, 800))
    assert all(s[3]["converged"] for s in seq)
    return [(n, sol, q) for n, sol, q, _, _ in seq]


if __name__ == "__main__":
    ok = 0
    for re_tau, (cf_p, uc_p) in YIN.items():
        vals = []
        for n, sol, q in solved(re_tau):
            _, _, ends = sol.extended(q)
            vals.append((2 / sol.bulk(q)**2 * 1e3, ends["hi"][0]))
        cf, uc = vals[-1]
        conv = abs(vals[-2][0] / cf - 1)
        passed = abs(cf / cf_p - 1) <= 0.01 and abs(uc / uc_p - 1) <= 0.005
        ok += passed
        print("Re_tau %6.1f  Cf x1e3 %.4f (published %.2f, %+.2f%%)  Uc+ %.4f (published %.2f, %+.2f%%)  400/800 %.1e  %s"
              % (re_tau, cf, cf_p, 100 * (cf / cf_p - 1), uc, uc_p, 100 * (uc / uc_p - 1), conv,
                 "PASS" if passed else "MISS"))
    print("published channel points inside the pass line: %d of %d" % (ok, len(YIN)))
    n, sol, q = solved(3000.0)[-1]
    yp, up = sol.yc * 3000.0, q[:, 0]
    for y, t in TMR:
        c = float(np.interp(np.log10(y), np.log10(yp), up))
        print("y+ %4d  TMR flat plate u+ %7.3f  channel %7.3f  %+.2f%%" % (y, t, c, 100 * (c / t - 1)))
