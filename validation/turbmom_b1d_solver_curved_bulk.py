"""Why the curved verification case's C_f moved between the logs made before and after the bulk mean changed: the same
case solved with the plain gap mean (bulk="gap") on today's solver, beside the r-weighted mean of SPEC section 4.  The
old compare log (commit e3c08b7) printed, first code: S-A 0.0055765 / 0.0053631, k-omega 0.0049413 / 0.0059018
(convex / concave).  Not a row.
"""
import json

import numpy as np

from turbmom_b1d_solver_common import ROOT, solver_tag
from turbmom import b1d

OLD = dict(sa=(0.0055765, 0.0053631), kw=(0.0049413, 0.0059018))


def main():
    np.seterr(all="ignore")
    case = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]["curved_channel"]
    print("B1D curved verification case, n = 800: plain gap mean against the old log, and against the r-weighted mean"
          + solver_tag())
    for model, old in OLD.items():
        out = {}
        for bulk in ("gap", ""):
            run = b1d.CaseRun(dict(case, bulk=bulk), model)
            for n in (200, 400, 800):
                got = run.level(n)
            out[bulk] = got
        for q, was in zip(("Cf_convex", "Cf_concave"), old):
            print(f"{model:3s} {q:10s} old log {was:.7f}  gap mean now {out['gap'][q]:.7f}  r-weighted {out[''][q]:.7f}  "
                  f"r-weighted/gap {out[''][q] / out['gap'][q] - 1:+.2%}")


if __name__ == "__main__":
    main()
