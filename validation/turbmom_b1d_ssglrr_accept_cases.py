"""SSG/LRR-omega acceptance test: the stored false states must not come out as values (b1d/rsm_acceptance.md section 3).

Run:  python validation/turbmom_b1d_ssglrr_accept_cases.py
All cases are off the rows. The fourth is the version 2 plan's constant set (judge/v2_fit_plan_gate.md, finding 5), a model
under test here and frozen nowhere: its constants are set for the length of its block only. The unchanged row procedure runs under the wrapper of b1d_ssglrr_accept.py. Printed to
the log: the outcome, the returned value and PASS or FAIL; to stderr, the rejected solves.
"""
import contextlib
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


@contextlib.contextmanager
def plan_constants(m, kappa=0.41, sigma=0.5, c=0.305):
    """the version 2 plan's set: LRR pressure constants in both layers; alpha near the wall and the outer sigma, sigma_d
    from kappa (version2_fit_plan.md section 1)."""
    keep = dict(m.COEF)
    for key in ("c1", "c1s", "c2", "c3", "c3s", "c4", "c5"):
        m.COEF[key] = (keep[key][0], keep[key][0])
    m.COEF["al"] = (keep["be"][0] / 0.09 - sigma * kappa**2 * 0.09 / c**3, keep["al"][1])
    outer = (keep["be"][1] - keep["al"][1] * 0.09) * c**3 / (kappa**2 * 0.09**2)
    m.COEF["sig"], m.COEF["sd"] = (sigma, outer), (keep["sd"][0], 2 * outer)
    try:
        yield
    finally:
        m.COEF.clear()
        m.COEF.update(keep)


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
    # the plan's case: the row procedure starts on 100 cells; the false state is what a solve started on 200 reaches
    m.check_not_a_row("channel", Re_tau=1400)
    with plan_constants(m):
        with A.installed() as rejected:
            got = A.judge_value(record(mine, "channel", dict(flow="channel", Re_tau=1400, utau=1.0), "Ub_plus"), LIMIT)
        sol, q, converged = mine.solve_on(m.channel(1400), 200, 1)
        print("plan constants, started directly on 200 cells (not the procedure): converged %s U_b+ %.6g, single-solve "
              "tests: %s" % (converged, sol.bulk(q, 0), A.fault(sol, q) if converged else "-"), file=sys.stderr, flush=True)
    value = got.get("value")
    ok = value is None or abs(value / 20.69 - 1) <= 5e-3
    passed += ok
    print("%-17s %-12s outcome: %-38s %s  right value %g  %s" % (
        "plan constants", "Ub_plus", got["outcome"], "value %.5g" % value if value is not None else "-", 20.69,
        "PASS" if ok else "FAIL"), flush=True)
    print("plan constants rejected solves:", rejected, file=sys.stderr, flush=True)
    print("passed %d of %d" % (passed, len(cases) + 1))


if __name__ == "__main__":
    main()
