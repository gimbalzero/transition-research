"""S-A-RC / SST-RC, check (a) of SPEC section 8: laminar exact solutions of the three F3 flows through the corrected
solver's set-up (the rotating channel on its full width).  n = 400.  Pass: |computed / exact - 1| <= 1e-4; errors are
printed in units of 1e-4."""
import math

import numpy as np

from turbmom_b1d_rc_common import CASES
from turbmom_b1d_solver_common import solver_tag
from turbmom_b1d_solver_laminar import curved
from turbmom import b1d, b1d_rc


def exact(c):
    if c["flow"] == "rotating_channel":                       # parabola on 0..2h: the same stress at both walls
        v = math.sqrt(3 * c["Re_b"])
        return {"Retau_unstable": v, "Retau_stable": v}
    if c["flow"] == "rotating_pipe":
        return {"lambda": 64 / c["Re_b"]}
    return curved(c)


def main():
    print("S-A-RC / SST-RC laminar: error in units of 1e-4 (pass <= 1.000)" + solver_tag("b1d_rc"))
    bad = 0
    for name, c in CASES.items():
        with b1d_rc.corrected():
            sol = b1d.refine(b1d.setup(c), "lam", 400, n0=200)
            out = b1d.outputs(c, sol)
        for k, v in exact(c).items():
            err = abs(out[k] / v - 1) / 1e-4
            ok = sol.converged and err <= 1
            bad += not ok
            print(f"{name:22s} {k:16s} {err:8.3f} {'PASS' if ok else 'FAIL'}")
    print(f"failed: {bad}")


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
