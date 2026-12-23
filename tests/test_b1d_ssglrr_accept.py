import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_accept as A  # noqa: E402
from turbmom import b1d_ssglrr_rows as rows  # noqa: E402

LIMIT = lambda v: 1e-3 * abs(v)  # noqa: E731


def start(n, values, grids=(200, 400), tight=True):
    out = dict(start=n, grids=list(grids), values=values)
    if tight:
        out["value_tight"] = values[1]
    return out


def record(one, two, labels=((), ()), grids=(100, 200, 400, 800, 1600, 3200)):
    finer = [dict(start=i + 1, grids=list(grids), labels=list(x)) for i, x in enumerate(labels)]
    return dict(solves=dict(main=dict(starts=[one, two])), finer_grids=dict(main=finer))


def test_a_value_needs_two_agreeing_pairs_and_finer_grids():
    good = [start(1, [2.0, 2.0005]), start(2, [2.0, 2.0005], grids=(100, 200))]
    assert A.judge_value(record(*good), LIMIT) == {"outcome": A.VALUE, "value": 2.0005, "pair ends at 3200 or finer": False}
    assert A.judge_value(record(good[0], start(2, [1.0, 1.0001])), LIMIT)["outcome"] == A.NO_VALUE
    assert A.judge_value(record(good[0], start(2, [2.0, 2.0005], tight=False)), LIMIT)["outcome"] == A.NO_VALUE
    assert A.judge_value(record(good[0], start(2, [1.5, 2.0005])), LIMIT)["outcome"] == A.NO_VALUE
    assert A.judge_value(record(*good, labels=((), ("finer grid failed",))), LIMIT)["outcome"] == A.TO_JUDGE
    assert A.judge_value(record(*good, grids=(100, 200, 400, 800)), LIMIT)["outcome"] == A.TO_JUDGE
    high = [start(n, [2.0, 2.0005], grids=(1600, 3200)) for n in (1, 2)]
    assert A.judge_value(record(*high), LIMIT)["pair ends at 3200 or finer"]


def solved():
    m.check_not_a_row("channel", Re_tau=700)
    case = rows.build(dict(flow="channel", Re_tau=700, utau=0.05))
    sol = m.Solver(case, 100)
    q, info = sol.solve(sol.start(1), max_iter=200)
    assert info["converged"]
    return sol, q


def test_a_sound_state_passes_and_a_tampered_one_does_not():
    sol, q = solved()
    assert A.fault(sol, q) is None
    bad = q.copy()
    bad[5, m.S] = -bad[5, m.S]
    assert "non-positive" in A.fault(sol, bad)
    bad = q.copy()
    bad[5, 2] *= 1.01
    assert A.fault(sol, bad) == "node residual above the line"
    zero = A.symmetry_zero(sol.case)
    assert zero == (1, 6, 7)
    bad = q.copy()
    bad[5, 6] = 1e-3
    assert A.fault(sol, bad) == "a symmetry-zero component is not zero"


def test_the_wrapper_marks_a_rejected_solve_and_restores_the_solvers():
    real = m.Solver.solve
    with A.installed() as log:
        sol = m.Solver(rows.build(dict(flow="channel", Re_tau=700, utau=0.05)), 100)
        _, info = sol.solve(sol.start(1), max_iter=200)
        assert info["converged"] and log == []
    assert m.Solver.solve is real
