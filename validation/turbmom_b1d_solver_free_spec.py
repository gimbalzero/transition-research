"""B1D free-shear solver, check (d): the full SPEC section 4 procedure on every free-shear flow and model.

Two starts, ambient sequence, domain doubling, grid doubling, tolerance check, then finer grids to 3200 (labels) (solver_verification_plan.md).
The row flows only.  Only
statuses and RELATIVE changes are printed: no S, width, length or eddy viscosity of any flow.  The limit is 2e-4
relative (the row's band is not read).  Finished cases are kept in validation/turbmom_b1d_solver_free_spec.cache.json;
UNIFY_FRESH=1 ignores it.
"""
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_free as free  # noqa: E402
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_tag import tag  # noqa: E402
from turbmom import b1d_splu_guard  # noqa: E402

b1d_splu_guard.install(free)       # SuperLU's breakdowns are a singular matrix (judge/b1d_splu_guard_gate.md)
MADE = tag()          # the hashes of the files this process loaded; every cache entry carries them

LIMIT = 2e-4                  # solver_verification_plan.md, the two plans reconciled
CACHE = ROOT / "validation" / "turbmom_b1d_solver_free_spec.cache.json"
# B1D_MODELS=sa,sst: a first pass over the models already cleared; the committed log is the run with all three
MODELS = tuple(m for m in ("sa", "kw", "sst") if m in os.environ.get("B1D_MODELS", "sa,kw,sst").split(","))


def quiet():
    """LAPACK writes to file descriptor 1 when an attempt diverges; a worker prints nothing of its own."""
    os.dup2(os.open(os.devnull, os.O_WRONLY), 1)


def one_start(job):
    flow, model, mult = job
    np.seterr(all="ignore")
    t0 = time.time()
    run = free.FreeRun(flow, model, mult, lambda s: LIMIT * abs(s))
    run.run().refine()                                  # a machine fault ends the run: nothing is caught
    status, why = run.status, run.why
    value = run.value if status in ("turbulent", "laminar") else None
    finer = None
    if run.finer_grids:                                       # grids and labels; changes relative to the accepted value
        f = run.finer_grids
        later = [(n, v) for n, v in zip(f["grids"], f["values"]) if n > run.layer.n - 1]
        finer = dict(finest=f["grids"][-1], labels=f["labels"],
                     later=[(n, None if v is None else abs(v / run.pair["values"][1] - 1)) for n, v in later])
    solves = [(x["stage"], x["grid"], x["status"], x["newton_step"], x["scaled_residual"]) for x in run.record]
    return job, dict(status=status, why=why, value=value, history=run.history, finer=finer, solves=solves,
                     sec=time.time() - t0)


def combine(a, b):
    st = (a["status"], b["status"])
    if "cannot run" in st:
        return "cannot run"
    if "unconverged" in st:
        return "unconverged"
    if st == ("laminar", "laminar"):
        return "laminar"
    if "laminar" in st or abs(a["value"] / b["value"] - 1) > LIMIT:
        return "not unique"
    return "turbulent"


def main(argv):
    rows = [f for f in free.FLOWS if f != "mixing_r03"]        # r = 0.3 is a verification case, not a row
    workers = int(os.environ.get("B1D_WORKERS", "3"))
    fresh = os.environ.get("UNIFY_FRESH") == "1"
    done = {} if fresh or not CACHE.exists() else json.loads(CACHE.read_text())
    stale = [k for k, v in done.items() if v.get("made") != MADE]
    for k in stale:                                     # solved by other code: refused, solved again
        del done[k]
    if stale:
        print(f"# {len(stale)} cached entries made by other code, solved again", file=sys.stderr)
    jobs = [(f, m, mult) for f in rows for m in MODELS for mult in (1.0, 10.0)]
    todo = sorted((j for j in jobs if "|".join(map(str, j)) not in done),
                  key=lambda j: (j[1] == "kw", j[1] == "kw" and j[0] == "round_wake"))     # round-wake k-omega last
    with ProcessPoolExecutor(workers, initializer=quiet) as pool:      # a dead worker raises
        for solved in as_completed([pool.submit(one_start, j) for j in todo]):
            job, res = solved.result()
            done["|".join(map(str, job))] = dict(res, made=MADE)
            CACHE.write_text(json.dumps(done))
            print(f"# {job[0]} {job[1]} start x{job[2]:g}: {res['status']} ({res['sec']:.0f} s)",
                  file=sys.stderr, flush=True)
    print(f"B1D free shear, SPEC section 4; limit {LIMIT:g} relative; changes are |dS/S| (S is not printed)" + MADE)
    for flow in rows:
        for model in MODELS:
            a, b = (done[f"{flow}|{model}|{mult}"] for mult in (1.0, 10.0))
            status = combine(a, b)
            line = f"{flow:11s} {model:3s} {status}"
            if a["value"] is not None and b["value"] is not None:
                line += f"   between starts {abs(a['value'] / b['value'] - 1):.1e}"
            print(line)
            for name, r in (("start 1", a), ("start 2", b)):
                steps = ", ".join(f"{stage}: {change:.1e}" for stage, change in r["history"])
                print(f"    {name} {r['status']}" + (f" ({r['why']})" if r["why"] else "") + (f": {steps}" if steps else ""))
                for stage, grid, state, step, scaled in r["solves"]:
                    if state == "converged":
                        print(f"        accepted {stage:14s} n={grid:<6d} step {step:.0e} scaled residual {scaled:.0e}")
                    else:
                        print(f"        failed   {stage:14s} n={grid}")
                if r.get("finer"):
                    later = ", ".join(f"n={n}: " + ("failed" if c is None else f"{c:.1e}") for n, c in r["finer"]["later"])
                    print(f"        finer grids to {r['finer']['finest']}: " + (", ".join(r["finer"]["labels"]) or "no label")
                          + (f"  [{later}]" if later else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
