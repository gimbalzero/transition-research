"""Launder-Sharma on every wall-bounded verification case, normal and extreme (none is a row): SPEC section 4 as the frozen solver applies it
(b1d.records: both starts, grid doubling until two levels agree within 0.02 %, tenfold tighter tolerance, sink ambient
values and doubled domain, finer grids to 3200, the held-row correction).  Statuses by the scorer's own functions.

Each case is saved as it finishes (--ckpt DIR, default out/b1d_ke_status), so an interrupted run repeats nothing.
"""
import json
import os
import signal
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from turbmom_b1d_ke_common import CASES, ROOT, WALL, not_a_row, tag
from turbmom_b1d_solver_common import check_row, start_state, state_of
from verify_logs import machine_class
from turbmom import b1d_ke  # noqa: F401  registers model "ke"
from turbmom import b1d

NAMES = dict(channel=["Ub_plus"], pipe=["Ub_plus", "lambda"], open_channel=["Ub_plus"], couette=["Cf"],
             annulus=["Cf_inner", "Cf_outer"], cp_kkh=["Retau_fixed", "Retau_moving"],
             cp_flowrate=["Retau_fixed", "Retau_moving"], cp_cpqs=["Retau_fpg"], cp_cheng=["Retau_top"],
             rotating_channel=["Retau_unstable", "Retau_stable"], rotating_pipe=["lambda"],
             curved_channel=["Cf_convex", "Cf_concave"], injection=["Cf_blown", "Cf_suction"],
             compressible_channel=["Cf"], compressible_pipe=["Cf"], sink=["Re_theta", "H"])
CKPT = ROOT / "out" / "b1d_ke_status"
LIMIT = 2e-4
SECONDS = 600                     # per case; one that does not finish is printed as such, never dropped


def job(name):
    # which solve converges can depend on the processor class, so a checkpoint serves its own class only; a replay
    # (UNIFY_FRESH=1) solves everything anew
    kind = machine_class() or "unknown"
    saved = CKPT / f"{name}.{kind}.json"
    key = tag() + kind + json.dumps(CASES[name], sort_keys=True)
    if saved.exists() and os.environ.get("UNIFY_FRESH") != "1":
        got = json.loads(saved.read_text())
        if got["tag"] == key:
            return got
    np.seterr(all="ignore")
    case = CASES[name]
    not_a_row(case)
    t = time.time()

    def out_of_time(*_):
        raise TimeoutError

    signal.signal(signal.SIGALRM, out_of_time)
    signal.alarm(SECONDS)
    try:
        lines = solve_case(case)
    except TimeoutError:
        lines = [dict(quantity=q, state="not finished", starts=[], why=f"no answer within {SECONDS} s", failed=[],
                      finest_value=None, ambient=None) for q in NAMES[case["flow"]]]
    finally:
        signal.alarm(0)
    got = dict(tag=key, name=name, lines=lines, seconds=round(time.time() - t))
    CKPT.mkdir(parents=True, exist_ok=True)
    saved.write_text(json.dumps(got))
    return got


def solve_case(case):
    names = NAMES[case["flow"]]
    limits = {q: (lambda v: LIMIT * abs(v)) for q in names}
    runs, extra = [], []
    for mult in (1.0, 10.0):
        finer, newton, failed = {}, {}, []
        runs.append(b1d.records(case, "ke", mult, limits, finer=finer, newton=newton, failed=failed))
        extra.append((finer, newton, failed))
    rows = {q: check_row(case, q) for q in names}
    lines = []
    for q in names:
        for s in runs[0][q]:
            states = [start_state(r[q][s], rows[q], rows) for r in runs]
            f = extra[0][0].get(q, {}).get(s, {})
            last = [v for v in f.get("values", []) if v is not None]
            amb = [len(r[q][s].get("ambient_sequence") or []) - 1 for r in runs]
            lines.append(dict(ambient=amb if case["flow"] == "sink" else None, quantity=q, solve=s, state=state_of(states), starts=[x[0] for x in states],
                              value=states[0][1], why=next((x[2] for x in states if x[2]), ""),
                              grids=runs[0][q][s].get("grids"), finest=f.get("grids", [None])[-1],
                              finest_value=last[-1] if last else None, labels=f.get("labels", []),
                              newton=max((max(e[1][q].values()) for e in extra if q in e[1]), default=None),
                              failed=sorted({x for e in extra for x in e[2]})))
    return lines


def main():
    names = sys.argv[1:] or WALL
    print("Launder-Sharma statuses on the verification cases" + tag(), flush=True)
    with Pool(4) as pool:
        results = {r["name"]: r for r in pool.imap_unordered(job, names, chunksize=1)}
    print(f"{'case':22s} {'quantity':15s} {'status':12s} {'value':>12s}  grids        finest (value)        "
          "held-row correction  labels")
    for name in names:
        for x in results[name]["lines"]:
            text = f"{name:22s} {x['quantity']:15s} {x['state']:12s}"
            if x["state"] == "turbulent":
                fine = "-" if x["finest_value"] is None else f"{x['finest']:5d} {x['finest_value']:.7g}"
                held = "-" if x["newton"] is None else f"{x['newton']:.1e}"
                text += f" {x['value']:12.7g}  {str(x['grids']):12s} {fine:20s}  {held:8s}  {'; '.join(x['labels'])}"
            else:
                text += f" starts {x['starts']} {x['why'][:120]}"
            print(text)
            if x["ambient"]:
                print(f"    accepted ambient level (tenfold reductions of k outside), start 1 and 2: {x['ambient']}")
            for y in x["failed"]:
                print(f"    failed check solve: {y}")
    for name in names:
        print(f"seconds {name:22s} {results[name]['seconds']}", file=sys.stderr)


if __name__ == "__main__":
    main()
