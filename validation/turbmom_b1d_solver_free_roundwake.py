"""Why does round-wake k-omega fail in both codes?  Sweep of the geometry index m from 0 (plane) to 1 (round)
(solver_verification_plan.md, item 5).  m between 0 and 1 is a numerical probe, never a result.

Printed: statuses and the stage at which a solve stops.  No S, width or length.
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

MADE = tag(second=True)          # the hashes of the files this process loaded; every cache entry carries them
from turbmom import b1d_second_free as second  # noqa: E402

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


def main():
    workers = int(os.environ.get("B1D_WORKERS", "3"))
    fresh = os.environ.get("UNIFY_FRESH") == "1"
    done = {} if fresh or not CACHE.exists() else json.loads(CACHE.read_text())
    stale = [k for k, v in done.items() if v.get("made") != MADE]
    for k in stale:                                     # solved by other code: refused, solved again
        del done[k]
    if stale:
        print(f"# {len(stale)} cached entries made by other code, solved again", file=sys.stderr)
    jobs = [(c, model, m) for model in ("kw", "sst") for m in M for c in ("first", "second")]
    key = lambda j: "|".join(map(str, j))
    with Pool(workers, initializer=quiet) as pool:
        for job, res in pool.imap_unordered(one, [j for j in jobs if key(j) not in done]):
            done[key(job)] = dict(res, made=MADE)
            CACHE.write_text(json.dumps(done))
            print(f"# {key(job)} {res['status']} ({res['sec']:.0f} s)", file=sys.stderr, flush=True)
    print("wakes, sweep of the geometry index m (0 plane, 1 round), first start; SST as the control" + MADE)
    print("first code: its cell integrals are exact for m = 0 and 1 only; its lines at other m are not probe results")
    for job in jobs:
        r = done[key(job)]
        print(f"{job[1]:3s} m = {job[2]:<4g} {job[0]:6s} {r['status']}" + (f" ({r['why']})" if r["why"] else ""))


if __name__ == "__main__":
    main()
