"""B1D free-shear solver, check (c): the first code against the independent second code (SPEC section 8).

b1d_free.py (first) and b1d_second_free.py (second, written from the equation sheets alone) on the sweep of
solver_verification_plan.md: fixed ambient level, domain of SPEC section 4 at level 0, grid refined until S changes by
less than 2e-4.  Printed: statuses and RELATIVE differences only, never S, a width or an eddy viscosity.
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

MADE = tag(second=True)          # the hashes of the files this process loaded; every cache entry carries them
from turbmom import b1d_second_free as second  # noqa: E402
b1d_splu_guard.install(free, second)       # SuperLU's breakdowns are a singular matrix (judge/b1d_splu_guard_gate.md)

CACHE = ROOT / "validation" / "turbmom_b1d_solver_free_compare.cache.json"
SWEEP_R = (0.05, 0.15, 0.3, 0.45, 0.55, 0.65, 0.75, 0.85)   # both sides of each scored r
FLOWS = ["plane_jet", "round_jet", "plane_wake", "round_wake"] + [f"mixing_{r:g}" for r in SWEEP_R]
for r_ in SWEEP_R:
    free.FLOWS[f"mixing_{r_:g}"] = ("mixing", 0, r_)
    second.FLOWS[f"mixing_{r_:g}"] = ("mix", 0, r_)

def first(flow, model, level, start):
    run = free.FreeRun(flow, model, 10.0 if start == 2 else 1.0, lambda s: 2e-4 * abs(s), level=level)
    run.run().refine()
    return dict(status=run.status, why=run.why, S=run.value if run.status == "turbulent" else None,
                n=run.layer.n - 1 if run.status == "turbulent" else None)


def other(flow, model, level, start):
    res = second.solve(flow, model, ambient_level=level, start=start)
    n = res["resolution"].get("intervals_total")
    path = res["resolution"].get("path", {})
    status, why = res["status"], res["why"]
    if status == "turbulent" and (res["grid_change"] is None or res["grid_change"] > 2e-4 or n > 25600):
        status, why = "unconverged", "grid change not below 2e-4 within 25600 intervals"
    how = f"{path.get('dt_scale', 0):.0e} step control" + (
        ", secant Jacobian" if path.get("momentum_jacobian") == "secant" else "")
    return dict(status=status, why=why, S=res["S"] if status == "turbulent" else None, n=n, path=how)


def quiet():
    """LAPACK writes to file descriptor 1 when an attempt diverges; a worker prints nothing of its own."""
    os.dup2(os.open(os.devnull, os.O_WRONLY), 1)


def one(job):
    flow, model, level, start = job
    np.seterr(all="ignore")
    out = {}
    for name, code in (("first", first), ("second", other)):
        t0 = time.time()
        out[name] = code(flow, model, level, start)
        out[name]["sec"] = time.time() - t0
    return job, out


def main():
    workers = int(os.environ.get("B1D_WORKERS", "3"))
    fresh = os.environ.get("UNIFY_FRESH") == "1"
    done = {} if fresh or not CACHE.exists() else json.loads(CACHE.read_text())
    stale = [k for k, v in done.items() if v.get("made") != MADE]
    for k in stale:                                     # solved by other code: refused, solved again
        del done[k]
    if stale:
        print(f"# {len(stale)} cached entries made by other code, solved again", file=sys.stderr)
    models = [m for m in ("sa", "kw", "sst") if m in os.environ.get("B1D_MODELS", "sa,kw,sst").split(",")]
    jobs = [(f, m, j, s) for f in FLOWS for m in models for j in (3, 4) for s in (1, 2)]
    key = lambda j: "|".join(map(str, j))
    with ProcessPoolExecutor(workers, initializer=quiet) as pool:      # a dead worker raises
        todo = sorted((j for j in jobs if key(j) not in done),
                      key=lambda j: (j[1] == "kw", j[1] == "kw" and j[0] == "round_wake"))   # round-wake k-omega last
        for solved in as_completed([pool.submit(one, j) for j in todo]):
            job, res = solved.result()
            done[key(job)] = dict(res, made=MADE)
            CACHE.write_text(json.dumps(done))
            print(f"# {key(job)} {res['first']['status']} {res['second']['status']} "
                  f"({res['first']['sec']:.0f} + {res['second']['sec']:.0f} s)", file=sys.stderr, flush=True)
    print("B1D free shear, first code against second code; diff = |S1/S2 - 1| in units of 1e-3 (pass <= 1.000)" + MADE)
    count = dict(PASS=0, FAIL=0, NOT=0)
    for job in jobs:
        a, b = done[key(job)]["first"], done[key(job)]["second"]
        flow, model, level, start = job
        head = f"{flow:11s} {model:3s} j={level} start {start}"
        if a["S"] is not None and b["S"] is not None:
            diff = abs(a["S"] / b["S"] - 1) / 1e-3
            verdict = "PASS" if diff <= 1 else "FAIL"
            count[verdict] += 1
            note = f"   [second: {b['path']}]" if model == "kw" else ""
            print(f"{head} diff {diff:9.3f} {verdict}{note}")
        else:
            count["NOT"] += 1
            print(f"{head} not compared: first {a['status']}" + (f" ({a['why']})" if a["why"] else "")
                  + f"; second {b['status']}" + (f" ({b['why']})" if b["why"] else ""))
    print(f"compared and passed {count['PASS']}, compared and failed {count['FAIL']}, not compared {count['NOT']}")


if __name__ == "__main__":
    main()
