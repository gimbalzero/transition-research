"""SSG/LRR-omega: two codes at off-row rotation strong enough to suppress the shear stress on one side.

Run:  python validation/turbmom_b1d_ssglrr_rotation.py
None is a benchmark row (checked). First code (b1d_ssglrr) and the second code written from the TMR text, both on 400
and 800 cells; pass line 0.1% (SPEC section 8). Both laminar measures are printed: k/(omega nu), which decides
(SPEC section 4), and |shear stress|/(nu |strain|).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_rows as rows  # noqa: E402
from turbmom.b1d_ssglrr_tmr import Case  # noqa: E402

CASES = (("rotating_channel", {"Re_b": 40000, "Ro": 1.6}, 0.04, 3.8),
         ("rotating_channel", {"Re_b": 40000, "Ro": 2.0}, 0.038, 3.8),
         ("rotating_pipe", {"Re_b": 150000, "N": 1.4}, 0.03, 4.0))


def first(flow, inputs, ut):
    case = dict(flow=flow, utau=ut, **inputs)
    q = n_from = None
    out = {}
    for n in (100, 200, 400, 800):
        sol, qn, ok = rows.solve_on(rows.build(case), n, 1, q, n_from)
        if ok:
            q, n_from = qn, n
            out[n] = (rows.outputs(flow, sol, qn), sol.k_omega_ratio(qn), sol.max_nut_ratio(qn))
    return out


def second(flow, inputs, ut, beta):
    out, q = {}, None
    for n in (400, 800):
        c = Case(flow, n, beta=beta, utau=ut, **inputs)
        q = c.solve(maxit=3000)
        out[n] = c.outputs(q)
    return out


if __name__ == "__main__":
    np.seterr(all="ignore")
    worst = 0.0
    for flow, inputs, ut, beta in CASES:
        m.check_not_a_row(flow, **inputs)
        a, b = first(flow, inputs, ut), second(flow, inputs, ut, beta)
        print("%-16s %s" % (flow, inputs))
        diff = 0.0
        for n in (400, 800):
            v, kw, shear = a[n]
            diff = max(diff, max(abs(v[key] / b[n][key] - 1) for key in b[n] if key in v))
            print("    %3d  first %s  second %s  k/(omega nu) %.3g  shear ratio %.3g" % (
                n, " ".join("%s %.6g" % (key, v[key]) for key in v),
                " ".join("%s %.6g" % (key, b[n][key]) for key in v), kw, shear))
        worst = max(worst, diff)
        print("    largest difference %.1e  %s" % (diff, "PASS" if diff <= 1e-3 else "FAIL"), flush=True)
    print("all three:", "PASS" if worst <= 1e-3 else "FAIL", "largest %.1e" % worst)
