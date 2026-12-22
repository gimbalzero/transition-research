"""B1D: newton_correction with central differences against the same measure with one-sided differences.  Off-row only.

At a limiter's switch the one-sided Jacobian takes one side's slope and can overstate the correction.  The solver's
iteration keeps its own (one-sided) Jacobian; only this diagnostic changed.  Cases: a pipe state with one node bumped by
1e-4; the states flagged earlier (rough_trans sweep case 8, SST, 3200 intervals, smooth and rough); SST channel at
Re_tau 514 and 887.
"""
import json

import numpy as np
from scipy.sparse.linalg import splu

from turbmom_b1d_solver_common import ROOT, solver_tag
from turbmom import b1d


def one_sided(sol):
    P = sol.prob
    F, g = {k: v.copy() for k, v in sol.F.items()}, dict(sol.g)
    R = P.residual(F, g)
    J, cons = P.jacobian(F, g, R, list(range(P.nv)))
    delta = splu((-J).tocsc()).solve(np.r_[R.ravel(), cons])
    diag, worst = J.diagonal(), 0.0
    for v, name in enumerate(P.names):
        value = np.where(diag[v: P.n * P.nv: P.nv] != -1.0,
                         np.abs(delta[v: P.n * P.nv: P.nv]) / b1d.node_scale(P, F, name), 0.0)
        worst = max(worst, float(value.max()))
    return worst


def line(label, sol):
    print(f"{label:44s} converged {sol.converged!s:5s} one-sided {one_sided(sol):8.1e}  central "
          f"{b1d.newton_correction(sol):8.1e}", flush=True)


def main():
    np.seterr(all="ignore")
    print("B1D newton_correction, one-sided against central differences" + solver_tag())
    sol = b1d.refine(b1d.setup(dict(flow="pipe", Re_b=40000, utau=0.05)), "sa", 200)
    line("pipe Re_b 40000 sa n=200", sol)
    sol.F["nt"][100] *= 1 + 1e-4
    line("pipe Re_b 40000 sa n=200, one node bumped 1e-4", sol)
    case = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_sweep_cases.json").read_text())["flows"]["rough_trans"][8]
    run = b1d.CaseRun(case, "sst", 1.0, 1e-7)
    for n in (200, 400, 800, 1600, 3200):
        run.level(n)
    line("rough_trans 8 sst n=3200 rough", run.sol)
    line("rough_trans 8 sst n=3200 smooth", run.smooth)
    for re_tau in (514, 887):
        run = b1d.CaseRun(dict(flow="channel", Re_tau=re_tau, utau=1.0), "sst", 1.0, 1e-7)
        for n in (200, 400, 800, 1600, 3200):
            run.level(n)
            line(f"channel Re_tau {re_tau} sst n={n}", run.sol)


if __name__ == "__main__":
    main()
