"""S-A-RC and SST-VRC: the two codes at off-row extremes of the F3 ranges (judge's gate on baseline_rc.md), pass within
0.1 %.  Same comparison as turbmom_b1d_rc_compare.py.  Every case is checked against the frozen rows' inputs.  S-A-RC
only on the rotating channel (SST-VRC does not converge there).  A case that both codes find laminar is marked so: it
does not test the correction in turbulence.

Second part: the laminar switch (max mu_t/mu = 1, SPEC section 4), located with the first code off-row (bisection on
Ro at Re_b 25000 and on N at Re_b 1e5, both kept away from the rows' Reynolds numbers), and both codes just below and
just above it.  Printed: each code's max mu_t/mu and the difference of the outputs, whichever state."""
from multiprocessing import Pool

import numpy as np

from turbmom_b1d_rc_common import CASES, assert_not_a_row
from turbmom_b1d_solver_common import both_starts, solver_tag
from turbmom_b1d_rc_compare import Base, Second, job
from turbmom import b1d_rc
from turbmom import b1d_second as second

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


_ch = lambda ro: dict(flow="rotating_channel", Re_b=25000, Ro=ro, utau=0.045)
_pi = lambda n: dict(flow="rotating_pipe", Re_b=100000, N=n, utau=0.04)
SWITCH = (("channel_Ro1.90", _ch(1.90), "sa"), ("channel_Ro1.91", _ch(1.91), "sa"),
          ("pipe_N0.97", _pi(0.97), "sa"), ("pipe_N0.98", _pi(0.98), "sa"),
          ("pipe_N1.84", _pi(1.84), "sst"), ("pipe_N1.86", _pi(1.86), "sst"))
for _n, _c, _m in SWITCH:
    assert_not_a_row(_c)
    CASES[_n] = _c


def switch(args):
    name, case, model = args
    np.seterr(all="ignore")
    with b1d_rc.corrected():
        states, runs = both_starts(case, model, limit=2e-4)
    nut = [next(iter(r.values()))["main"].get("nut_max") for r in runs]
    second.Problem = Second
    try:
        b = second.solve(case, model)
    except Exception as exc:                                   # noqa: BLE001 (a failure of the second code is a result)
        b = dict(error=type(exc).__name__)
    finally:
        second.Problem = Base
    return states, nut, b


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
    print("laminar switch: first code state and max mu_t/mu per start; second code max mu_t/mu; diff in units of 0.1 %")
    count = dict(PASS=0, FAIL=0, unsettled=0)
    with Pool(4) as pool:
        for (name, _, model), (states, nut, b) in zip(SWITCH, pool.imap(switch, SWITCH, chunksize=1)):
            first = " ".join(f"{v:.3f}" if v is not None else "-" for v in nut)
            other = f"{b['max_mut_ratio']:.3f}" if "max_mut_ratio" in b else b.get("error", "-")
            print(f"{name:14s} {model:4s} first mu_t/mu {first}  second mu_t/mu {other}", flush=True)
            for (_, q), st in states.items():
                if not (st[0][0] == st[1][0] and st[0][0] in ("turbulent", "laminar") and b.get("change", 1.0) < 2e-4):
                    count["unsettled"] += 1
                    print(f"{name:14s} {model:4s} {q:16s} not settled: first {st[0][0]}/{st[1][0]}, second change "
                          f"{'below' if b.get('change', 1.0) < 2e-4 else 'above'} 2e-4", flush=True)
                    continue
                diff = abs(b[q] / st[0][1] - 1) / 1e-3
                tag = "PASS" if diff <= 1 else "FAIL"
                count[tag] += 1
                print(f"{name:14s} {model:4s} {q:16s} {st[0][0]:9s} first {st[0][1]:.6g} second {b[q]:.6g} "
                      f"diff {diff:7.3f} {tag}", flush=True)
    print(count)


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
