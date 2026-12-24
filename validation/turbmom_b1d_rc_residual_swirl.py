"""Written after turbmom_b1d_rc_residual.py printed FAIL; it changes neither that criterion nor its verdict.  Every
solve above it there is in `w` of the rotating pipe.  In the rotating frame of the column an eddy-viscosity model's
exact swirl is zero (solid-body rotation), so here: the size of `w` against the axial velocity at each converged pipe
solve, and the largest `rel` and `glob` of the other unknowns.  Off the rows."""
import numpy as np

import turbmom_b1d_rc_residual as R                    # sets the path; puts the correction's term into common.terms
import turbmom_b1d_residual_common as common
from turbmom import b1d, b1d_rc
from turbmom_b1d_solver_common import solver_tag


def main():
    print("S-A-RC / SST-VRC, rotating pipe off the rows: size of the relative swirl" + solver_tag("b1d_rc"))
    for model in b1d_rc.MODELS:
        for mult in (1.0, 10.0):
            with b1d_rc.corrected():
                run = b1d.CaseRun(R.MINE["pipe"], model, mult, 1e-7)
                for n in R.GRIDS:
                    out = run.level(n)
                    if not run.ok or out is None:
                        print(f"{model:3s} x{mult:<4g} n {n:5d} not converged")
                        continue
                    sol = run.sol
                    res = common.local_residual(sol)
                    others = [v for k, v in res.items() if k not in ("constraint", "w")]
                    print(f"{model:3s} x{mult:<4g} n {n:5d} max|w|/max|u| "
                          f"{np.max(np.abs(sol.F['w'])) / np.max(np.abs(sol.F['u'])):8.1e}  others: rel "
                          f"{max(v[0] for v in others):8.1e} glob {max(v[4] for v in others):8.1e}  constraint "
                          f"{res['constraint']:.1e}", flush=True)


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
