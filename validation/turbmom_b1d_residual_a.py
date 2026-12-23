"""B1D wall solver, part A of the false-convergence check: Couette-Poiseuille near zero stress on one wall, OFF the rows.

Does a solve the solver calls converged satisfy its equations where k is tiny (there the finite-difference step of the
Jacobian can exceed the unknown)?  Cases (turbmom.b1d flow cp_cpqs: half gap 1, walls at -1 and +1 moving at -1 and +1,
nu = 1/Re): Re 4500 with P 0.0041 and Re 9000 with P 0.0036 (near zero stress at y = +1), and as the well-behaved
control Re 4500 with P 0 (plane Couette, both walls stressed).  S-A, k-omega, SST; starting friction velocity per wall
equal (0.09, 0.09) or own (0.09, 0.003), eddy-viscosity factor 1 and 10; grids 200 to 3200, each continued from the one
before, tolerance 1e-7 as in the scored runs.  Per grid: converged or not, Re_tau of the y = -1 wall, the residual of
every equation at the solution (turbmom_b1d_residual_common), the solver's own newton_correction.
The number that counts as solved is set from the control's residuals, in part B's header, before part B is run.
"""
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np  # noqa: E402

from turbmom import b1d  # noqa: E402
from turbmom_b1d_residual_common import local_residual, show  # noqa: E402
from turbmom_b1d_solver_common import solver_tag  # noqa: E402

CASES = (("control", 4500.0, 0.0), ("zero", 4500.0, 0.0041), ("zero", 9000.0, 0.0036))
WALLS = (("equal", (0.09, 0.09)), ("own", (0.09, 0.003)))
GRIDS = (200, 400, 800, 1600, 3200)


def job(args):
    (kind, re, P), model, (how, utau), mult = args
    np.seterr(all="ignore")
    case = dict(flow="cp_cpqs", Re=re, P=P, utau=list(utau))
    run = b1d.CaseRun(case, model, mult, 1e-7)
    head = f"{kind:7s} Re {re:6.0f} P {P:.4f} {model:3s} walls {how:5s} x{mult:<4g}"
    lines, last = [], None
    for n in GRIDS:
        out = run.level(n)
        if not run.ok or out is None:
            lines.append(f"{head} n {n:5d} not converged")
            last = None
            continue
        v = out["Retau_fpg"]
        tau = run.sol.wall_tau("u")
        change = "" if last is None else f" change {abs(v / last - 1):8.1e}"
        last = v
        corr = b1d.newton_correction(run.sol)
        lines.append(f"{head} n {n:5d} converged Retau {v:12.6g} tau+1/tau-1 {tau[1] / tau[0]:9.2e}{change:16s} "
                     f"newton {corr:7.1e} {show(local_residual(run.sol))}")
    return lines


def main():
    jobs = [(c, m, w, mult) for c in CASES for m in b1d.MODELS for w in WALLS for mult in (1.0, 10.0)]
    print("B1D near-zero-stress Couette-Poiseuille, off the rows: node-wise equation residual of converged solves"
          + solver_tag())
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 3) as pool:
        for lines in pool.imap(job, jobs, chunksize=1):
            print("\n".join(lines), flush=True)


if __name__ == "__main__":
    main()
