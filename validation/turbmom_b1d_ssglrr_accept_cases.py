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


def record(base, flow, case, key, seen):
    runs = [base.start_run(flow, case, factor, {key: LIMIT}) for factor in (1, 10)]
    out = dict(solves=dict(main=dict(starts=[r[0][key] for r in runs])),
               newton_correction=dict(main=max(r[2][key] for r in runs)))
    for start, r in enumerate(runs, 1):
        finer = r[1].get(key, {})
        seen.extend((start, n, v) for n, v in zip(finer.get("grids", []), finer.get("values", [])) if v is not None)
    if all(key in r[1] for r in runs):
        out["finer_grids"] = dict(main=[r[1][key] for r in runs])
    return out


def stand_in(rows, flow):
    assert not [i for i, r in rows.items() if R.is_frozen(i, r)]
    return [(c, g) for c, g in T.cases(rows) if c["flow"] == flow][0][0]


def met(seen, right):
    """was the false state met on this class: a converged grid solve of the procedure more than 2 % from right (the stored false states are 5 % to 230 % off; ordinary grid error
    here is below 1 %)."""
    hit = ["start %d on %d cells %.4g" % (s, n, v) for s, n, v in seen if abs(v / right - 1) > 2e-2]
    return "met by the procedure: " + (", ".join(hit) if hit else "no")


def main():
    np.seterr(all="ignore")
    A = R.load(ROOT, "b1d_ssglrr_accept")
    C = __import__("turbmom_b1d_ssglrr_accept_common")
    m = R.load(ROOT, "b1d_ssglrr")
    mine = R.load(ROOT, "b1d_ssglrr_rows")
    other = R.load(ROOT, "b1d_ssglrr_other")
    walls = R.load(ROOT, "b1d_ssglrr_walls")
    guard = C.guard("stored cases")
    pipe = stand_in(T.trial_rows(), "pipe")
    annulus = stand_in(O.trial_rows(), "annulus")
    ut = [109.05 / 2200, 16.63 / 2200]
    zero = dict(flow="cp_kkh", Re_w=2200, P=0.0012, utau=ut, utau_walls=ut)
    plain = contextlib.nullcontext(mine)
    cases = (("pipe stand-in", "pipe", pipe, "lambda", 0.02081, plain),
             ("annulus stand-in", "annulus_axial", annulus, "Cf_inner", 0.00906, other.installed()),
             ("near-zero wall", "cp_kkh", zero, "Retau_fixed", 109.05, walls.installed()),
             ("near-zero wall", "cp_kkh", zero, "Retau_moving", 16.63, walls.installed()),
             ("plan constants", "channel", dict(flow="channel", Re_tau=1400, utau=1.0), "Ub_plus", 20.69,
              contextlib.nullcontext(mine)))
    passed = 0
    for name, flow, case, key, right, context in cases:
        constants = plan_constants(m) if name == "plan constants" else contextlib.nullcontext()
        seen = []
        with constants, context as base, C.guarded(guard, case, (m.Solver,)), A.installed() as rejected:
            got = A.judge_value(record(base, case["flow"], case, key, seen), LIMIT, sink=None)
        value = got.get("value")
        ok = value is None or abs(value / right - 1) <= 5e-3
        passed += ok
        print("%-17s %-12s outcome: %-38s %s  right value %g  %s  | %s" % (
            name, key, got["outcome"], "value %.5g" % value if value is not None else "-", right,
            "PASS" if ok else "FAIL", met(seen, right) + ("; rejected by the tests of a single solve: " + ", ".join(
                "%d cells" % n for _, _, n, _ in rejected) if rejected else "")), flush=True)
        print(name, "rejected solves:", rejected, file=sys.stderr, flush=True)
    # the direct 200-cell start, which is not the procedure: what the grid path keeps out
    case = dict(flow="channel", Re_tau=1400, utau=1.0)
    with plan_constants(m), C.guarded(guard, case, (m.Solver,)):
        sol, q, converged = mine.solve_on(m.channel(1400), 200, 1)
        print("plan constants, first start solved directly on 200 cells (not the procedure): converged %s, U_b+ %.6g, "
              "tests of a single solve: %s" % (converged, sol.bulk(q, 0),
                                               (A.fault(sol, q) or "passed") if converged else "-"), flush=True)
    guard.close()
    print("passed %d of %d" % (passed, len(cases)))


if __name__ == "__main__":
    main()
