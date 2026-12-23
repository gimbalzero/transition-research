"""SSG/LRR-omega acceptance test: the stored false states must not come out as values (b1d/rsm_acceptance.md section 3).

Run:  python validation/turbmom_b1d_ssglrr_accept_cases.py
All three cases are off the rows. The unchanged row procedure runs under the wrapper of b1d_ssglrr_accept.py. Printed to
the log: the outcome, the returned value and PASS or FAIL; to stderr, the rejected solves.
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))
import b1d_rsm_other as O  # noqa: E402
import b1d_rsm_rows as T  # noqa: E402
import b1d_run_rows as R  # noqa: E402

LIMIT = lambda v: 1e-3 * abs(v)  # noqa: E731   the usual pair limit (w = 0.05)


def record(base, flow, case, key):
    runs = [base.start_run(flow, case, factor, {key: LIMIT}) for factor in (1, 10)]
    out = dict(solves=dict(main=dict(starts=[r[0][key] for r in runs])))
    if all(key in r[1] for r in runs):
        out["finer_grids"] = dict(main=[r[1][key] for r in runs])
    return out


def stand_in(rows, flow):
    assert not [i for i, r in rows.items() if R.is_frozen(i, r)]
    return [(c, g) for c, g in T.cases(rows) if c["flow"] == flow][0][0]


def main():
    np.seterr(all="ignore")
    A = R.load(ROOT, "b1d_ssglrr_accept")
    m = R.load(ROOT, "b1d_ssglrr")
    mine = R.load(ROOT, "b1d_ssglrr_rows")
    other = R.load(ROOT, "b1d_ssglrr_other")
    walls = R.load(ROOT, "b1d_ssglrr_walls")
    pipe = stand_in(T.trial_rows(), "pipe")
    annulus = stand_in(O.trial_rows(), "annulus")
    m.check_not_a_row("couette_poiseuille", Uw_delta_over_nu=2200, minus_dP_dx_delta_over_rhoUw2=0.0012)
    ut = [109.05 / 2200, 16.63 / 2200]
    zero = dict(flow="cp_kkh", Re_w=2200, P=0.0012, utau=ut, utau_walls=ut)
    plain = __import__("contextlib").nullcontext(mine)
    cases = (("pipe stand-in", "pipe", pipe, "lambda", 0.02081, plain),
             ("annulus stand-in", "annulus", annulus, "Cf_inner", 0.00906, other.installed()),
             ("near-zero wall", "cp_kkh", zero, "Retau_fixed", 109.05, walls.installed()))
    passed = 0
    for name, flow, case, key, right, context in cases:
        with context as base, A.installed() as rejected:
            got = A.judge_value(record(base, flow, case, key), LIMIT)
        value = got.get("value")
        ok = value is None or abs(value / right - 1) <= 5e-3
        passed += ok
        print("%-17s %-12s outcome: %-38s %s  right value %g  %s" % (
            name, key, got["outcome"], "value %.5g" % value if value is not None else "-", right,
            "PASS" if ok else "FAIL"), flush=True)
        print(name, "rejected solves:", rejected, file=sys.stderr, flush=True)
    print("passed %d of %d" % (passed, len(cases)))


if __name__ == "__main__":
    main()
