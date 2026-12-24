"""SSG/LRR-omega: the off-row Couette-Poiseuille case with one wall near zero stress, from each wall's own starts.

Run:  python validation/turbmom_b1d_ssglrr_walls_near_zero.py
cp_kkh, Re_w 2200, P 0.0012 (not a row). The starting friction velocities are the converged ones of the two codes'
comparison (turbmom_b1d_ssglrr_more.log), standing in for "reference" values off-row. Both starts, grids 100 to 6400
along the SPEC sequence (b1d_ssglrr_rows.solve_on); no setting is changed.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_walls as walls  # noqa: E402

RE_W, P = 2200, 0.0012
UT = [109.05 / RE_W, 16.63 / RE_W]          # fixed (y = 0) and moving wall

if __name__ == "__main__":
    np.seterr(all="ignore")
    m.check_not_a_row("couette_poiseuille", Uw_delta_over_nu=RE_W, minus_dP_dx_delta_over_rhoUw2=P)
    with walls.installed() as base:
        for factor in (1, 10):
            q = n_from = None
            for n in (100, 200, 400, 800, 1600, 3200, 6400):
                case = base.build(dict(flow="cp_kkh", Re_w=RE_W, P=P, utau=UT, utau_walls=UT))
                sol, out, ok = base.solve_on(case, n, factor, q, n_from)
                if ok:
                    q, n_from = out, n
                v = base.outputs("cp_kkh", sol, out)
                print("start x%-2d n %4d %s  Retau_fixed %.7g  Retau_moving %.7g" % (
                    factor, n, "converged" if ok else "FAILED   ", v["Retau_fixed"], v["Retau_moving"]), flush=True)
