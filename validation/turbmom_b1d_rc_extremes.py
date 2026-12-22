"""S-A-RC and SST-VRC: the two codes at off-row extremes of the F3 ranges (judge's gate on baseline_rc.md), pass within
0.1 %.  Same comparison as turbmom_b1d_rc_compare.py.  Every case is checked against the frozen rows' inputs.  S-A-RC
only on the rotating channel (SST-VRC does not converge there).  A case that both codes find laminar is marked so: it
does not test the correction in turbulence."""
from multiprocessing import Pool

import numpy as np

from turbmom_b1d_rc_common import CASES, assert_not_a_row
from turbmom_b1d_solver_common import both_starts, solver_tag
from turbmom_b1d_rc_compare import job
from turbmom import b1d_rc

EXTREMES = {
    "channel_Ro2.5": dict(flow="rotating_channel", Re_b=30000, Ro=2.5, utau=0.045),
    "pipe_N0.3": dict(flow="rotating_pipe", Re_b=100000, N=0.3, utau=0.045),
    "pipe_N3": dict(flow="rotating_pipe", Re_b=100000, N=3.0, utau=0.035),
    "curved_R3.5": dict(flow="curved_channel", Re_b=80000, R=3.5, utau=0.05),
    "curved_R35": dict(flow="curved_channel", Re_b=80000, R=35.0, utau=0.05),
}
for _c in EXTREMES.values():
    assert_not_a_row(_c)
CASES.update(EXTREMES)


def states_of(args):
    name, model = args
    np.seterr(all="ignore")
    with b1d_rc.corrected():
        states, _ = both_starts(CASES[name], model, limit=2e-4)
    return sorted({s[0] for st in states.values() for s in st})


def one(args):
    return job(args), states_of(args)


def main():
    jobs = [(n, m) for n, c in EXTREMES.items() for m in b1d_rc.MODELS
            if not (c["flow"] == "rotating_channel" and m == "sst")]
    print("S-A-RC / SST-VRC against the second code at off-row extremes; diff in units of 0.1 % (pass <= 1.000)"
          + solver_tag("b1d_rc", "b1d_second"))
    count = dict(PASS=0, FAIL=0, unsettled=0)
    with Pool(4) as pool:
        for (name, model), ((a_ok, b_ok, a, b), states) in zip(jobs, pool.imap(one, jobs, chunksize=1)):
            state = "/".join(states)
            if not (a_ok and b_ok):
                count["unsettled"] += 1
                who = " and ".join(w for w, ok in (("first", a_ok), ("second", b_ok)) if not ok)
                print(f"{name:14s} {model:4s} {state:12s} not settled ({who} code)", flush=True)
                continue
            for k in a:
                diff = abs(b[k] / a[k] - 1) / 1e-3
                tag = "PASS" if diff <= 1 else "FAIL"
                count[tag] += 1
                print(f"{name:14s} {model:4s} {state:12s} {k:16s} first {a[k]:.6g} second {b[k]:.6g} "
                      f"diff {diff:7.3f} {tag}", flush=True)
    print(count)


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
