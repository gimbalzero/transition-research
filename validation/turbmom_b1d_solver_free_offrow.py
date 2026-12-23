"""B1D free shear: the acceptance criterion off the rows, k-omega (solver_verification_plan.md, third round).

Mixing layers at velocity ratios that are not rows, and the jets and plane wake with the stress-limiter constant 7/8
changed (a probe, never a result), at the rows' limit 0.1 %.  "march again": from the accepted state the time march and
Newton are run once more; the relative change of S says whether the accepted state was a root.  S is not printed.
"""
import os
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_free as free  # noqa: E402
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_tag import tag  # noqa: E402
from turbmom import b1d_splu_guard  # noqa: E402

b1d_splu_guard.install(free)       # SuperLU's breakdowns are a singular matrix (judge/b1d_splu_guard_gate.md)
MADE = tag()                       # the hashes of the files this process loaded

LIMIT = 1e-3
for r_ in (0.05, 0.55, 0.65):
    free.FLOWS[f"mixing_{r_:g}"] = ("mixing", 0, r_)
CASES = ([("mixing_r03", 0.875, 1.0), ("mixing_r03", 0.875, 10.0)]
         + [(f"mixing_{r:g}", 0.875, 1.0) for r in (0.05, 0.55, 0.65)]
         + [(f, c, 1.0) for f in ("plane_jet", "round_jet", "plane_wake") for c in (0.92, 0.80)])


def quiet():
    os.dup2(os.open(os.devnull, os.O_WRONLY), 1)


def one(job):
    flow, clim, mult = job
    np.seterr(all="ignore")
    free.CLIM = clim
    run = free.FreeRun(flow, "kw", mult, lambda s: LIMIT * abs(s)).run().refine()
    head = f"{flow:11s} limiter {clim:g} start x{mult:g}: {run.status}" + (f" ({run.why})" if run.why else "")
    if run.status != "turbulent":
        return head
    done = [x for x in run.record if x["status"] == "converged"]
    grids = ", ".join(f"n={n}: {c:.1e}" for n, c in ((int(k.split("=")[1]), v) for k, v in run.history
                                                       if k.startswith("grid")))
    layer, U, g = run.layer, {k: v.copy() for k, v in run.U.items()}, dict(run.g)
    layer.march(U, g, run.edge, stop=1e-7, relax=0.5, dtmax=0.1, steps=20000)
    ok, _ = layer.newton(U, g, run.edge, tol=1e-8, cfl=1e3, maxit=300)
    again = f"{abs(run.S(layer, U, g) / run.value - 1):.1e}" if ok else "did not converge"
    return (head + f"\n    worst scaled residual {max(x['scaled_residual'] for x in done):.0e}, worst step "
            f"{max(x['newton_step'] for x in done):.0e}, refused solves {len(run.record) - len(done)}; {grids}"
            f"\n    march again: |dS/S| {again}; finer grids: {', '.join(run.finer_grids['labels']) or 'no label'}")


def main():
    print(f"B1D free shear, k-omega off the rows; limit {LIMIT:g} relative" + MADE)
    with Pool(int(os.environ.get("B1D_WORKERS", "4")), initializer=quiet) as pool:
        for text in pool.imap(one, CASES):
            print(text, flush=True)


if __name__ == "__main__":
    main()
