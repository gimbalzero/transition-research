"""Launder-Sharma against a published solution off-row, and the size of the one open choice in r (the form of E).

1. Fully developed channel at Re_tau = 300 (no frozen row).  Hunsaker, Phillips & Spall, arXiv:1907.13045, section 4:
   with the Launder-Sharma model and a fixed pressure gradient giving y+ = 300 at the centre, the channel Reynolds number
   (full width, mean velocity) is 10009, 10653, 10832, 10878 on 26, 51, 101, 201 nodes and 10889 on 401 nodes.  Their grid
   is not ours, so only the limit is compared.  Re_b = 2 Re_tau U_b+.
2. On the verification cases in r: E with the normal second derivative (the model, baseline_ke.md section 3) against all
   second derivatives, 1600 intervals.
"""
import numpy as np

from turbmom_b1d_ke_common import CASES, not_a_row, tag
from turbmom import b1d_ke
from turbmom import b1d


def sequence(case, grids, mult=1.0):
    sol, out = None, []
    for n in grids:
        sol = b1d.solve(b1d.setup(case), "ke", n, mult, 1e-8, guess=sol)
        if not sol.converged:
            raise SystemExit(f"{case}: no solution on {n} intervals")
        out.append(b1d.outputs(case, sol))
    return out


def main():
    np.seterr(all="ignore")
    print("Launder-Sharma: published channel solution (off-row) and the E form in r" + tag())
    case = dict(flow="channel", Re_tau=300, utau=1.0)
    not_a_row(case)
    grids = (200, 400, 800, 1600, 3200)
    u = [o["Ub_plus"] for o in sequence(case, grids)]
    for n, v in zip(grids, u):
        print(f"channel Re_tau 300  n {n:5d}  Ub+ {v:.6f}  Re_b {600 * v:.1f}")
    limit = u[-1] + (u[-1] - u[-2]) / 3
    print(f"channel Re_tau 300  limit (second order) Ub+ {limit:.6f}  Re_b {600 * limit:.1f}")
    print(f"Hunsaker et al. 401 nodes Re_b 10889: difference of ours at the limit {100 * (600 * limit / 10889 - 1):+.3f} %")
    small = {"annulus 0.05": dict(flow="annulus", alpha=0.05, R_b=5000, utau=0.06),
             "annulus 0.12": dict(flow="annulus", alpha=0.12, R_b=8000, utau=0.06)}       # the judge's off-row cases
    for name in ("pipe", "pipe_high", "annulus", "annulus 0.05", "annulus 0.12", "rotating_pipe", "curved_channel",
                 "compressible_pipe"):
        case = small.get(name) or CASES[name]
        not_a_row(case)
        a = sequence(case, (200, 400, 800, 1600))[-1]
        b1d_ke.KEProblem.e_form = "tensor"
        try:
            b = sequence(case, (200, 400, 800, 1600))[-1]
        finally:
            b1d_ke.KEProblem.e_form = "normal"
        for q in a:
            print(f"E form {name:18s} {q:11s} normal {a[q]:.7g}  tensor {b[q]:.7g}  difference {100 * (b[q] / a[q] - 1):+.4f} %")


if __name__ == "__main__":
    main()
