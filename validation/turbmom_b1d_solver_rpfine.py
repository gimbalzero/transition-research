"""B1D 1-D solver, fully rough pipe at low r/k: the second code refined to 1280 elements against the first code.

The off-row sweep leaves the second code not settled there (slow refinement).  r/k 13.3 and 14.4 (k-omega, SST) and
r/k 18 (S-A) at Re_D 1e6, and the sweep's unsettled cases (k-omega r/k 12, 14, 15.5, 16, 18; SST 12, 14);
none is a row.  Limit 0.1 %.  S-A at r/k 18 did not settle in the sweep (start u_tau
0.08318); here the start is u_tau 0.0832, and a continuation from r/k 16 is the fall-back.
"""
import json

import numpy as np

from turbmom_b1d_solver_common import ROOT, both_starts, solver_tag
from turbmom import b1d_second as second

LEVELS = [20, 40, 80, 160, 320, 640, 1280]
UTAU = {13.3: 0.0892, 14.4: 0.0870, 16: 0.0852, 18: 0.0832}


# the sweep's cases where the second code did not settle (solver_sweep_cases.json); never r/k 15, which is a row
SWEEP = {"sweep r/k 12": 0, "sweep r/k 14": 1, "sweep r/k 15.5": 3, "sweep r/k 16": 4, "sweep r/k 18": 5}


def case(rk):
    if rk in SWEEP:
        path = ROOT / "reports/turbmom_ops/b1d/solver_sweep_cases.json"
        return json.loads(path.read_text())["flows"]["rough_pipe"][SWEEP[rk]]
    return dict(flow="rough_pipe", r_over_k=rk, Re_D=1e6, utau=UTAU[rk])


def refined(c, model, warm=None):
    kw = dict(inertial=False, const_mu=False)
    return second.refine(c, model, LEVELS, 5, 0.0, False, kw, warm=warm)


def main():
    np.seterr(all="ignore")
    print("B1D rough pipe: first code against the second code refined to 1280 elements; diff in units of 0.1 %" + solver_tag("b1d_second"))
    bad = 0
    jobs = [(13.3, "kw"), (13.3, "sst"), (14.4, "kw"), (14.4, "sst"), (18, "sa")]
    jobs += [(rk, "kw") for rk in SWEEP] + [("sweep r/k 12", "sst"), ("sweep r/k 14", "sst")]
    for rk, model in jobs:
        states, _ = both_starts(case(rk), model, limit=1e-3)
        first = states[("main", "lambda")]
        mine = first[0][1]
        head = f"{rk:14s} {model:4s}" if rk in SWEEP else f"r/k {rk:<10g} {model:4s}"
        print(f"{head} first code: start 1 {first[0][0]} {mine}, start 2 {first[1][0]} {first[1][1]}", flush=True)
        tries = [("own start", None)]
        if model == "sa":
            tries.append(("continued from r/k 16", "warm"))
        done = False
        for how, warm in tries:
            try:
                if warm:
                    base = refined(case(16), model)
                    warm = (base[4], base[5])
                out, change, ok, mr, S, U, hist = refined(case(rk), model, warm)
            except Exception as exc:                                # noqa: BLE001  a failure is a result
                print(f"{head} second code, {how}: raised {type(exc).__name__}", flush=True)
                continue
            for n, o, good, _ in hist:
                print(f"{head} second code, {how}: {n:5d} elements lambda {o['lambda']:.8g}"
                      f"{'' if good else '  not converged'}")
            settled = ok and abs(hist[-1][1]["lambda"] / hist[-2][1]["lambda"] - 1) < 2e-4
            if settled and mine is not None:
                d = abs(out["lambda"] / mine - 1) / 1e-3
                print(f"{head} second code, {how}: diff {d:.3f} {'PASS' if d <= 1 else 'FAIL'}", flush=True)
                bad += d > 1
                done = True
                break
            print(f"{head} second code, {how}: not settled at 1280 elements", flush=True)
        if not done:
            print(f"{head} no second-code value", flush=True)
    print(f"failed: {bad}")


if __name__ == "__main__":
    main()
