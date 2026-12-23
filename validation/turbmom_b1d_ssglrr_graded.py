"""SSG/LRR-omega, off-row: the grid graded at each wall by its own value, for unequal CPQS walls.

Run:  python validation/turbmom_b1d_ssglrr_graded.py
Couette-Poiseuille (CPQS definition), Re 4500, P 0.0041 (not a row); lower wall 0.09, upper 0.003 and 0.007; both
starts; three grids: one-wall (graded by 0.09 at both walls), rms (by the rms of the two) and two-wall; grids 100 to 3200 along the SPEC sequence. For each grid: status, Retau_fpg, the largest scaled residual
(turbmom_b1d_ssglrr_residual.terms), the held correction (b1d_ssglrr_rows.correction) and, at the end, the difference
from the value on the one-wall grid (graded by 0.09 at both walls) from the tenfold start on the same number of cells.
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
import turbmom_b1d_ssglrr_residual as residual  # noqa: E402
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_graded as graded  # noqa: E402

RE, P, GRIDS = 4500, 0.0041, (100, 200, 400, 800, 1600, 3200)


def sequence(base, case, factor, label):
    out_values, q, n_from = {}, None, None
    for n in GRIDS:
        sol, out, ok = base.solve_on(base.build(case), n, factor, q, n_from)
        if not ok:
            print("%s n %4d no solution" % (label, n), flush=True)
            continue
        q, n_from = out, n
        res, big = residual.terms(sol, out)
        with np.errstate(all="ignore"):
            rel = np.where(big > 1e-12 * big.max(axis=0), np.abs(res) / big, 0.0)
        rel[:, big.max(axis=0) == 0] = 0.0
        out_values[n] = base.outputs("cp_cpqs", sol, out)["Retau_fpg"]
        print("%s n %4d converged  Retau_fpg %.6f  residual %.1e  correction %.1e" % (
            label, n, out_values[n], rel.max(), base.correction(sol, out)[0]), flush=True)
    return out_values


def main():
    np.seterr(all="ignore")
    m.check_not_a_row("couette_poiseuille", Re_Uw_h_over_nu=RE, P=P)
    largest = 0.0
    with graded.installed() as base:
        for upper in (0.003, 0.007):
            case = dict(flow="cp_cpqs", Re=RE, P=P, utau=0.09, utau_walls=[0.09, upper])
            one = sequence(base, case, 10, "0.09/%g one-wall grid, start x10" % upper)
            sequence(base, case, 1, "0.09/%g one-wall grid, start x1 " % upper)
            rms = dict(case, utau=float(np.sqrt(0.5 * (0.09**2 + upper**2))))       # as the 24-case run grades
            for factor in (1, 10):
                sequence(base, rms, factor, "0.09/%g rms grid, start x%-2d" % (upper, factor))
            g = [m.stretch_for(0.09 * RE, n=200), m.stretch_for(upper * RE, n=200)]
            for factor in (1, 10):
                two = sequence(base, dict(case, stretch_walls=g), factor,
                               "0.09/%g two-wall grid, start x%-2d" % (upper, factor))
                for n in set(one) & set(two):
                    if n >= 800:
                        largest = max(largest, abs(two[n] / one[n] - 1))
    print("largest difference between the two grids, 800 cells and up: %.1e" % largest)


if __name__ == "__main__":
    main()
