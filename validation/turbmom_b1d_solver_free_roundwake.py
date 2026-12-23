"""Why does round-wake k-omega fail in both codes?  Sweep of the geometry index m from 0 (plane) to 1 (round)
(solver_verification_plan.md, item 5).  m between 0 and 1 is a numerical probe, never a result.

Printed: statuses and the stage at which a solve stops.  No S, width or length.

The plain command runs the cases one after another (B1D_WORKERS at a time) and prints them.  Each case is a fresh solve
that takes nothing from another, so they can also run as separate processes: `--case I DIR` solves case I of the list
and writes it to DIR/case_I.json; `--join DIR` prints the same output from those files.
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

CACHE = ROOT / "validation" / "turbmom_b1d_solver_free_roundwake.cache.json"
M = (0.0, 0.25, 0.5, 0.75, 0.9, 1.0)
for m_ in M:
    free.FLOWS[f"wake_m{m_:g}"] = ("wake", m_, None)
    second.FLOWS[f"wake_m{m_:g}"] = ("wake", m_, None)


def quiet():
    os.dup2(os.open(os.devnull, os.O_WRONLY), 1)


def one(job):
    code, model, m = job
    np.seterr(all="ignore")
    t0 = time.time()
    if code == "first":
        run = free.FreeRun(f"wake_m{m:g}", model, 1.0, lambda s: 2e-4 * abs(s)).run().refine()
        status, why = run.status, run.why
    else:
        res = second.solve(f"wake_m{m:g}", model, ambient_level=3, start=1)
        status, why = res["status"], res["why"]
    return job, dict(status=status, why=why, sec=time.time() - t0)


JOBS = [(c, model, m) for model in ("kw", "sst") for m in M for c in ("first", "second")]


def key(job):
    return "|".join(map(str, job))


def report(done):
    print("wakes, sweep of the geometry index m (0 plane, 1 round), first start; SST as the control" + MADE)
    print("first code: its cell integrals are exact for m = 0 and 1 only; its lines at other m are not probe results")
    for job in JOBS:
        r = done[key(job)]
        print(line(job, r))


def line(job, r):
    return f"{job[1]:3s} m = {job[2]:<4g} {job[0]:6s} {r['status']}" + (f" ({r['why']})" if r["why"] else "")


def case(index, out):
    """one case in its own process (the split)."""
    job = JOBS[index]
    saved = os.dup(1)
    quiet()
    res = dict(one(job)[1], made=MADE)
    sys.stdout.flush()
    os.dup2(saved, 1)
    Path(out).mkdir(parents=True, exist_ok=True)
    part = Path(out) / f"case_{index}.part"
    part.write_text(json.dumps(dict(res, key=key(job), line=line(job, res))))
    part.rename(part.with_suffix(".json"))


def join(out):
    done = {}
    for i, job in enumerate(JOBS):
        r = json.loads((Path(out) / f"case_{i}.json").read_text())
        if r["made"] != MADE or r["key"] != key(job):
            raise SystemExit(f"case {i}: made by other code or another list")
        done[key(job)] = r
    report(done)


def main():
    workers = int(os.environ.get("B1D_WORKERS", "3"))
    fresh = os.environ.get("UNIFY_FRESH") == "1"
    done = {} if fresh or not CACHE.exists() else json.loads(CACHE.read_text())
    stale = [k for k, v in done.items() if v.get("made") != MADE]
    for k in stale:                                     # solved by other code: refused, solved again
        del done[k]
    if stale:
        print(f"# {len(stale)} cached entries made by other code, solved again", file=sys.stderr)
    with ProcessPoolExecutor(workers, initializer=quiet) as pool:      # a dead worker raises
        for solved in as_completed([pool.submit(one, j) for j in JOBS if key(j) not in done]):
            job, res = solved.result()
            done[key(job)] = dict(res, made=MADE)
            CACHE.write_text(json.dumps(done))
            print(f"# {key(job)} {res['status']} ({res['sec']:.0f} s)", file=sys.stderr, flush=True)
    report(done)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--case"]:
        case(int(sys.argv[2]), sys.argv[3])
    elif sys.argv[1:2] == ["--join"]:
        join(sys.argv[2])
    else:
        main()
