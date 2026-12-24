"""B1D 1-D solver: effect of the sink-flow omega floor (b1d.SINK_OMEGA_FLOOR, a numerical choice added after the first
run of the checks).  Verification case 'sink' (not a row), k-omega and SST, both starts, the full procedure of SPEC
section 4 (ambient sequence, grid doubling, doubled domain).  Prints the status and the relative difference of each
output from the value with the floor used by the solver (1e-7), in units of 1e-4.  "0" is no floor.
SST without a floor or with 1e-9 or 1e-8 takes hours; those three are in turbmom_b1d_solver_sinkfloor_sst_{0,1em9,1em8}.py (split off on 2026-12-24:
together they took a CI lane to 5 of its 5.7 hours).  There the two starts run side by side; the solves and what is printed are the same.
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import numpy as np  # noqa: E402

from turbmom import b1d  # noqa: E402
from turbmom_b1d_solver_common import both_starts, state_of, solver_tag  # noqa: E402

CASE = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]["sink"]
FLOORS = (1e-7, 0.0, 1e-9, 1e-8, 1e-6, 1e-5, 1e-3)
SLOW = {("sst", 0.0), ("sst", 1e-9), ("sst", 1e-8)}


def job(args):
    floor, model = args
    np.seterr(all="ignore")
    b1d.SINK_OMEGA_FLOOR = floor
    states, _ = both_starts(CASE, model)
    words = sorted({state_of(st) for st in states.values()})
    values = {q: st[0][1] for (_, q), st in states.items()}
    return "/".join(words), values if words == ["turbulent"] else {}


class Got(BaseException):
    pass


def one_start(args):
    """the records of one start, asked for by both_starts itself"""
    floor, model, want = args
    real = b1d.records

    def only(case, model, mult, lim, **kw):
        if mult == want:
            raise Got(real(case, model, mult, lim, **kw))

    b1d.records = only
    try:
        job((floor, model))
    except Got as got:
        return got.args[0]
    finally:
        b1d.records = real
    raise RuntimeError("both_starts did not ask for the records")


def job_side_by_side(floor, model):
    """job(), with the records of its two starts made in two processes"""
    with Pool(2) as pool:
        recs = dict(zip((1.0, 10.0), pool.map(one_start, [(floor, model, 1.0), (floor, model, 10.0)], chunksize=1)))
    real = b1d.records
    b1d.records = lambda case, model, mult, lim, **kw: recs[mult]
    try:
        return job((floor, model))
    finally:
        b1d.records = real


def main(slow=None):
    if slow is None:
        jobs = [(f, m) for m in ("kw", "sst") for f in FLOORS if (m, f) not in SLOW]
        with Pool(4) as pool:
            res = dict(zip(jobs, pool.map(job, jobs, chunksize=1)))
    else:
        jobs = [(slow, "sst")]
        res = {jobs[0]: job_side_by_side(slow, "sst")}
        if res[jobs[0]][1]:                      # a value: it needs the one it is compared with
            res[(1e-7, "sst")] = job((1e-7, "sst"))
    print("sink flow: omega floor, status, difference from the floor 1e-7 in units of 1e-4" + solver_tag())
    for floor, model in jobs:
        status, values = res[(floor, model)]
        ref = res.get((1e-7, model), ("", {}))[1]             # not solved, and not needed, beside a line without a value
        diff = " ".join(f"{k} {abs(v / ref[k] - 1) / 1e-4:8.2f}" for k, v in values.items() if ref)
        print(f"{model:4s} floor {floor:7.0e} {status:12s} {diff}")


if __name__ == "__main__":
    main()
