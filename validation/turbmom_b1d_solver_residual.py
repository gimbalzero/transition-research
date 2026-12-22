"""B1D 1-D solver: do the accepted states satisfy the discrete equations at every node?  Off-row cases only.

For each case, model and start the record procedure runs as usual (grid doubling, 0.1 % relative); then, on both grids
of the accepted pair, every node and every unknown of the converged fields is tested.

  newton  the full Newton correction J^-1 R from the accepted state: no damping, no clipping, no pseudo-time term.  It
          is what the state is still off by.  Given relative to the local value (k, nu~ with a floor of 1e-6 of the
          field's maximum, omega and omega^(-1/2) with no floor, u, w and theta against the field's maximum).
  bare    the same for k and nu~ with no floor at all (near-zero k regions), wall values left out.
  jacobi  |R_i / J_ii| on the same scale: the residual of the node's own equation.

Printed: the largest of each over all nodes, the unknown, the node's position x, and the node value over the field's
maximum.  A state is flagged if newton exceeds 1e-5.
"""
import json
import sys
from multiprocessing import Pool

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu

from turbmom_b1d_solver_common import ROOT, solver_tag
from turbmom import b1d

FLAG = 1e-5
NAMES = dict(channel=["Ub_plus"], pipe=["Ub_plus"], open_channel=["Ub_plus"], couette=["Cf"], annulus=["Cf_inner"],
             cp_kkh=["Retau_fixed"], cp_flowrate=["Retau_fixed"], cp_cpqs=["Retau_fpg"], cp_cheng=["Retau_top"],
             injection=["Cf_blown"], rough_pipe=["lambda"], rough_channel=["dUplus"], rough_trans=["dUplus"],
             rotating_channel=["Retau_unstable", "Retau_stable"], rotating_pipe=["lambda"],
             curved_channel=["Cf_convex", "Cf_concave"], compressible_channel=["Cf"], compressible_pipe=["Cf"],
             sink=["Re_theta", "H"])
# flow: cases of solver_sweep_cases.json.  All of the flows with a free edge or a near-zero k region that are cheap, a
# sample of the others.  rough_pipe case 2 is a benchmark row and is left out.
PICK = dict(curved_channel=range(12), rotating_channel=[0, 3, 6, 9, 11], rotating_pipe=[0, 3, 6, 9, 11],
            compressible_channel=[0, 4, 8, 11], compressible_pipe=[0, 4, 8, 11], rough_trans=[0, 4, 8, 11],
            rough_channel=[0, 6], rough_pipe=[0, 5, 9], sink=[0, 2], channel=[0, 6], pipe=[0, 11],
            open_channel=[0], annulus=[0], couette=[0, 11], cp_kkh=[0], cp_flowrate=[0], cp_cpqs=[0], cp_cheng=[0],
            injection=[0])


def node_test(sol):
    """(newton, bare, jacobi) each (value, unknown, x, value over the field maximum) for one converged solution."""
    P, F, g = sol.prob, sol.F, sol.g
    n, nv = P.n, P.nv
    F = {k: v.copy() for k, v in F.items()}
    g = dict(g)
    R = P.residual(F, g)
    J, cons = P.jacobian(F, g, R, list(range(nv)))
    delta = splu((-J).tocsc()).solve(np.r_[R.ravel(), cons])
    diag = J.diagonal()
    worst = dict(newton=(0.0, "-", 0.0, 0.0), bare=(0.0, "-", 0.0, 0.0), jacobi=(0.0, "-", 0.0, 0.0))
    for v, name in enumerate(P.names):
        f = F[name]
        top = np.max(np.abs(f)) + 1e-30
        if name == "w":
            top = max(top, np.max(np.abs(F.get("u", f))))
        free = diag[v: n * nv: nv] != -1.0
        d = np.abs(delta[v: n * nv: nv])
        with np.errstate(divide="ignore", invalid="ignore"):
            j = np.abs(R[:, v] / diag[v: n * nv: nv])
        if name in ("k", "nt"):
            scale = np.abs(f) + 1e-6 * top
        elif name == "p":
            scale = np.abs(f) + 1e-300
        else:
            scale = np.full(n, top)
        tests = [("newton", d / scale), ("jacobi", j / scale)]
        if name in ("k", "nt"):
            tests.append(("bare", d / (np.abs(f) + 1e-300)))
        for key, value in tests:
            value = np.where(free, value, 0.0)
            i = int(np.nanargmax(value))
            if value[i] > worst[key][0]:
                worst[key] = (float(value[i]), name, float(P.x[i]), float(f[i] / top))
    return worst


def job(args):
    flow, index, model, case = args
    np.seterr(all="ignore")
    runs = []

    class Keeping(b1d.CaseRun):
        def __init__(self, *a, **kw):
            super().__init__(*a, **kw)
            self.kept = {}
            runs.append(self)

        def level(self, n):
            out = super().level(n)
            if self.ok and out is not None:
                self.kept[n] = [("main", self.sol)] + ([("smooth", self.smooth)] if self.smooth is not None else [])
            return out

    original = b1d.CaseRun
    b1d.CaseRun = Keeping
    lines = []
    try:
        lim = {q: (lambda v: 1e-3 * abs(v)) for q in NAMES[flow]}
        for start, mult in ((1, 1.0), (2, 10.0)):
            runs.clear()
            head = f"{flow:20s} {index:2d} {model:4s} start {start}"
            try:
                rec = b1d.records(case, model, mult, lim)
                grids = sorted({n for q in rec for s in rec[q] for n in rec[q][s].get("grids", [])})
                if not grids:
                    lines.append(f"{head}: no accepted state")
                for n in grids:
                    for solve, sol in runs[0].kept.get(n, []):
                        w = node_test(sol)
                        flag = "  FLAG" if w["newton"][0] > FLAG else ""
                        parts = "  ".join(f"{k} {w[k][0]:8.1e} {w[k][1]:3s} x={w[k][2]:.3g} rel={w[k][3]:.1e}"
                                          for k in ("newton", "bare", "jacobi"))
                        lines.append(f"{head} {solve:6s} n={n:5d}: {parts}{flag}")
            except Exception as exc:                                  # noqa: BLE001  a failure is a result
                lines.append(f"{head}: raised {type(exc).__name__}")
    finally:
        b1d.CaseRun = original
    return lines


def main():
    flows = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_sweep_cases.json").read_text())["flows"]
    only = sys.argv[1:] or list(PICK)
    jobs = [(f, i, m, flows[f][i]) for f in only for i in PICK[f] for m in ("sa", "kw", "sst")]
    print("B1D accepted states: largest node-wise test values over all unknowns and nodes (see the script)" + solver_tag())
    flagged = total = 0
    with Pool(1) as pool:
        for lines in pool.imap(job, jobs, chunksize=1):
            for line in lines:
                total += " n=" in line
                flagged += line.endswith("FLAG")
                print(line, flush=True)
    print(f"states tested {total}, flagged (newton > {FLAG:.0e}) {flagged}")


if __name__ == "__main__":
    main()
