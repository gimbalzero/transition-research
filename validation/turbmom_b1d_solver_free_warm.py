"""B1D free-shear: the SPEC run with the FIRST ROUND's warm-up in place of the march (plan, item 2).

Two starts, ambient sequence, domain doubling, grid doubling, tolerance check (solver_verification_plan.md).
The row flows only.  Only
statuses and RELATIVE changes are printed: no S, width, length or eddy viscosity of any flow.  The limit is 2e-4
relative (the row's band is not read).  Finished cases are kept in validation/turbmom_b1d_solver_free_warm.cache.json;
UNIFY_FRESH=1 ignores it.
"""
import json
import os
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_free as free  # noqa: E402
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_tag import tag  # noqa: E402

MADE = tag()          # the hashes of the files this process loaded; every cache entry carries them

LIMIT = 2e-4                  # solver_verification_plan.md, the two plans reconciled
CACHE = ROOT / "validation" / "turbmom_b1d_solver_free_warm.cache.json"
MODELS = ("sa", "kw", "sst")


def quiet():
    """LAPACK writes to file descriptor 1 when an attempt diverges; a worker prints nothing of its own."""
    os.dup2(os.open(os.devnull, os.O_WRONLY), 1)


def one_start(job):
    flow, model, mult = job
    np.seterr(all="ignore")
    t0 = time.time()
    run = free.FreeRun(flow, model, mult, lambda s: LIMIT * abs(s), path="warm")
    run.run().refine(nmax=12800)                                  # a machine fault ends the run: nothing is caught
    status, why = run.status, run.why
    value = run.value if status in ("turbulent", "laminar") else None
    return job, dict(status=status, why=why, value=value, history=run.history, sec=time.time() - t0)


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
    todo = [j for j in jobs if "|".join(map(str, j)) not in done]
    with Pool(workers, initializer=quiet) as pool:
        for job, res in pool.imap_unordered(one_start, todo):
            done["|".join(map(str, job))] = dict(res, made=MADE)
            CACHE.write_text(json.dumps(done))
            print(f"# {job[0]} {job[1]} start x{job[2]:g}: {res['status']} ({res['sec']:.0f} s)",
                  file=sys.stderr, flush=True)
    print(f"B1D free shear, SPEC section 4 with the old warm-up; limit {LIMIT:g} relative, grids to 12800; changes are |dS/S| (S is not printed)" + MADE)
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


if __name__ == "__main__":
    main(sys.argv[1:])
