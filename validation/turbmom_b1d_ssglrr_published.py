"""SSG/LRR-omega: published numbers (baseline_rsm.md section 8). No benchmark row is solved.

Run:  python validation/turbmom_b1d_ssglrr_published.py
1. Plane channel against Yin (2026), arXiv:2612.09393, Table 1, row "SSG/LRR-omega" (1-D finite volumes, 400 cells per
   half channel, first cell centre y1+ = 0.12, omega set there to 6 nu/(beta y1^2)). His numbers are not the grid limit, so
   the comparison is made two ways (judge ruling): (a) with his wall cell and y1+, against his numbers; pass line C_f
   within 1%, U_c+ within 0.5% (the line fixed on the page before the first solve); (b) the fine-grid wall limit (this
   solver's s = 0 wall), against the independent second code (turbmom_b1d_ssglrr_tmr.py), printed here.
2. His friction Reynolds number at Re_b = 31600 without rotation (section 4.3): 1523.
3. TMR flat plate, this model, CFL3D 545x385, u+(y+) near Re_theta = 10000 (file ssglrrrsm-upyp_cfl3d.dat on
   https://tmbwg.github.io/turbmodels/flatplate_val_ssglrrrsm.html; values below interpolated in log y+) against a
   channel at Re_tau 3000. Reported, no pass line: a boundary layer is not a channel.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402

# C_f x 1e3, U_c+, peak R11+, peak R22+
YIN = {178.1: (8.80, 17.55, 2.13, 1.01), 392.2: (6.69, 19.53, 2.43, 1.16), 587.2: (5.93, 20.52, 2.54, 1.22)}
TMR = [(1, 1.0), (2, 1.9978), (5, 4.8526), (10, 8.2719), (20, 11.3165), (30, 12.75), (50, 14.3415), (100, 16.287),
       (200, 18.1097)]


def solved(re_tau, levels=(200, 400, 800), **kw):
    m.check_not_a_row("channel", Re_tau=re_tau)
    case = m.channel(re_tau, **kw)
    seq = m.grid_sequence(case, 1, levels)
    assert all(s[3]["converged"] for s in seq)
    return [(n, sol, q) for n, sol, q, _, _ in seq]


def numbers(sol, q):
    _, _, ends = sol.extended(q)
    return 2 / sol.bulk(q)**2 * 1e3, ends["hi"][0], q[:, 2].max(), q[:, 3].max()


if __name__ == "__main__":
    ok = 0
    print("(a) Yin's wall cell, 400 cells, y1+ = 0.12")
    for re_tau, (cf_p, uc_p, r11_p, r22_p) in YIN.items():
        (n, sol, q), = solved(re_tau, (400,), wall_omega="first_cell", stretch=m.stretch_for(re_tau, 400, 0.24))
        cf, uc, r11, r22 = numbers(sol, q)
        passed = abs(cf / cf_p - 1) <= 0.01 and abs(uc / uc_p - 1) <= 0.005
        ok += passed
        print("Re_tau %6.1f y1+ %.3f  Cf x1e3 %.4f (%.2f, %+.2f%%)  Uc+ %.4f (%.2f, %+.2f%%)  R11max %.3f (%.2f)  "
              "R22max %.3f (%.2f)  %s" % (re_tau, sol.yc[0] * re_tau, cf, cf_p, 100 * (cf / cf_p - 1), uc, uc_p,
                                        100 * (uc / uc_p - 1), r11, r11_p, r22, r22_p, "PASS" if passed else "MISS"))
    print("published channel points inside the pass line: %d of %d" % (ok, len(YIN)))
    print("(b) fine-grid wall limit (to be matched by the second code)")
    for re_tau in YIN:
        vals = [numbers(sol, q) for _, sol, q in solved(re_tau, (200, 400, 800, 1600))]
        print("Re_tau %6.1f  Cf x1e3 %.5f  Uc+ %.5f  800/1600 %.1e" % (
            re_tau, vals[-1][0], vals[-1][1], abs(vals[-2][0] / vals[-1][0] - 1)))
    m.check_not_a_row("rotating_channel", Re_b=31600.0, Ro=0.0)
    for mode, levels in (("first_cell", (800,)), ("exact", (200, 400, 800))):
        extra = {"wall_omega": mode}
        if mode == "first_cell":
            extra["stretch"] = m.stretch_for(1500.0, 400, 0.24)
        case = m.rotating_channel(31600.0, 0.0, 0.048, **extra)
        seq = m.grid_sequence(case, 1, levels)
        n, sol, q, info, _ = seq[-1]
        re = m.output(sol, q, "rotating_channel")
        print("Re_b 31600, Ro 0, %-10s converged %s  Re_tau %.1f %.1f (Yin 1523)" % (mode, info["converged"], *re))
    n, sol, q = solved(3000.0)[-1]
    yp, up = sol.yc * 3000.0, q[:, 0]
    for y, t in TMR:
        c = float(np.interp(np.log10(y), np.log10(yp), up))
        print("y+ %4d  TMR flat plate u+ %7.3f  channel %7.3f  %+.2f%%" % (y, t, c, 100 * (c / t - 1)))
