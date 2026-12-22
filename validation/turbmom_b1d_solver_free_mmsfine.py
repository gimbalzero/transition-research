"""B1D free shear: are the manufactured order failures solver faults or test-design limits?  Information, no pass mark.

The sets that miss the order criterion, continued to n = 12800: k-omega "high" and "partial" (limiter switching in the
coupled equations) and SST "high" on the plane wake.  An error that keeps falling, with no plateau, says the discrete
equations have the right limit.  "diverged": Newton did not converge from the exact fields on that grid.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_b1d_solver_free_mms_limiters as B  # noqa: E402
import turbmom_b1d_solver_free_mms2 as C  # noqa: E402
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_tag import tag  # noqa: E402

NS = (800, 1600, 3200, 6400, 12800)
CASES = ([("kw", "high", f) for f in ("plane_wake", "round_wake", "round_jet", "mixing_r03", "mixing_r0")]
         + [("kw", "partial", f) for f in ("plane_jet", "round_jet", "plane_wake")] + [("sst", "high", "plane_wake")])


def main():
    np.seterr(all="ignore")
    print("errors at n = " + " ".join(map(str, NS)) + "; mean order = over the converged grids from 800 to the last one" + tag())
    for model, fieldset, form in CASES:
        ev = B.evaluator(C.partial(form) if fieldset == "partial" else B.fields(form, fieldset))
        res = [B.solve(form, model, fieldset, n, ev) for n in NS]
        print(f"{form} {model} {fieldset}")
        last = max((i for i, r in enumerate(res) if r[1]), default=0)
        for name in res[0][0]:
            mean = np.log2(res[0][0][name] / res[last][0][name]) / last if last and res[0][1] else float("nan")
            print(f"   {name:3s} err " + B.shown(res, name) + f"  mean order {mean:5.2f} to n={NS[last]}", flush=True)


if __name__ == "__main__":
    main()
