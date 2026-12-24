"""SSG/LRR-omega, off-row: which unequal starting wall values does Couette-Poiseuille (CPQS definition) iterate from?

Run:  python validation/turbmom_b1d_ssglrr_cpqs_starts.py
Re 4500, P 0.0041 (not a row). The wall values enter the starting field only, not the equations. Lower wall 0.09,
upper wall taken in steps from 0.09 to 0.003; both starts; grids 100, 200, 400 along the SPEC sequence
(b1d_ssglrr_rows.solve_on, no setting changed). Each converged solution is compared with the 0.09/0.09 start x1
solution on the same grid: the largest relative difference of U, k and omega^(-1/2). At the end, the state the 0.09/0.01
start x1 reaches on 400 cells is carried to 800 and 1600.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_walls as walls  # noqa: E402

GRIDS = (100, 200, 400)


def fields(q):
    return np.stack([q[:, 0], 0.5 * q[:, 2:5].sum(1), q[:, m.S]], axis=1)


if __name__ == "__main__":
    np.seterr(all="ignore")
    m.check_not_a_row("couette_poiseuille", Re_Uw_h_over_nu=4500, P=0.0041)
    reference = {}
    with walls.installed() as base:
        for upper in (0.09, 0.06, 0.04, 0.02, 0.01, 0.003):
            case = dict(flow="cp_cpqs", Re=4500, P=0.0041, utau=0.09, utau_walls=[0.09, upper])
            for factor in (1, 10):
                q = n_from = None
                for n in GRIDS:
                    sol, out, ok = base.solve_on(base.build(case), n, factor, q, n_from)
                    text = "0.09/%-5g start x%-2d n %3d " % (upper, factor, n)
                    if not ok:
                        print(text + "no solution", flush=True)
                        continue
                    q, n_from = out, n
                    a = fields(out)
                    ref = reference.setdefault(n, a)
                    diff = np.max(np.abs(a - ref).max(0) / np.abs(ref).max(0))
                    v = base.outputs("cp_cpqs", sol, out)
                    print(text + "converged  Retau_fpg %.6g  difference from 0.09/0.09 %.1e" % (v["Retau_fpg"], diff),
                          flush=True)
        case = dict(flow="cp_cpqs", Re=4500, P=0.0041, utau=0.09, utau_walls=[0.09, 0.01])
        q = n_from = None
        for n in (400, 800, 1600):
            sol, out, ok = base.solve_on(base.build(case), n, 1, q, n_from)
            if not ok:
                print("carried n %4d no solution" % n, flush=True)
                continue
            q, n_from = out, n
            print("carried n %4d Retau_fpg %.6g  largest k/(omega nu) %.3g" % (
                n, base.outputs("cp_cpqs", sol, out)["Retau_fpg"], sol.k_omega_ratio(out)), flush=True)
