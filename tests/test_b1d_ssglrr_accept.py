import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_accept as A  # noqa: E402
from turbmom import b1d_ssglrr_rows as rows  # noqa: E402

LIMIT = lambda v: 1e-3 * abs(v)  # noqa: E731


def start(n, values, grids=(200, 400), tight=True, nut=50.0):
    out = dict(start=n, grids=list(grids), values=values, nut_max=nut)
    if tight:
        out["value_tight"] = values[1]
    return out


def record(one, two, labels=((), ()), grids=(100, 200, 400, 800, 1600, 3200), correction=1e-12):
    finer = [dict(start=i + 1, grids=list(grids), labels=list(x)) for i, x in enumerate(labels)]
    return dict(solves=dict(main=dict(starts=[one, two])), finer_grids=dict(main=finer),
                newton_correction=dict(main=correction))


def test_a_value_needs_two_agreeing_pairs_and_finer_grids():
    good = [start(1, [2.0, 2.0005]), start(2, [2.0, 2.0005], grids=(100, 200))]
    assert A.judge_value(record(*good), LIMIT, sink=None) == {"outcome": A.VALUE, "value": 2.0005, "pair ends at 3200 or finer": False}
    assert A.judge_value(record(good[0], start(2, [1.0, 1.0001])), LIMIT, sink=None)["outcome"] == A.NO_VALUE
    assert A.judge_value(record(good[0], start(2, [2.0, 2.0005], tight=False)), LIMIT, sink=None)["outcome"] == A.NO_VALUE
    assert A.judge_value(record(good[0], start(2, [1.5, 2.0005])), LIMIT, sink=None)["outcome"] == A.NO_VALUE
    assert A.judge_value(record(*good, labels=((), ("finer grid failed",))), LIMIT, sink=None)["outcome"] == A.TO_JUDGE
    assert A.judge_value(record(*good, grids=(100, 200, 400, 800)), LIMIT, sink=None)["outcome"] == A.TO_JUDGE
    high = [start(n, [2.0, 2.0005], grids=(1600, 3200)) for n in (1, 2)]
    assert A.judge_value(record(*high), LIMIT, sink=None)["pair ends at 3200 or finer"]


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


def good():
    return [start(1, [2.0, 2.0005]), start(2, [2.0, 2.0005])]


def test_a_laminar_start_gives_no_value():
    one, two = good()
    assert A.judge_value(record(one, dict(two, nut_max=0.1)), LIMIT, sink=None)["outcome"] == A.LAMINAR


def test_a_tighter_solve_that_moves_the_value_gives_no_value():
    one, two = good()
    assert A.judge_value(record(one, dict(two, value_tight=3.0)), LIMIT, sink=None)["outcome"] == A.NO_VALUE
    assert A.judge_value(record(one, dict(two, value_tight=two["values"][1] + 3e-4)), LIMIT, sink=None)["outcome"] == A.NO_VALUE


def test_a_held_correction_goes_to_the_judge():
    assert A.judge_value(record(*good(), correction=1.0), LIMIT, sink=None)["outcome"] == A.TO_JUDGE


def test_a_missing_field_is_not_passed():
    one, two = good()
    for key in ("values", "value_tight", "grids", "nut_max"):
        short = {k: v for k, v in two.items() if k != key}
        assert "value" not in A.judge_value(record(one, short), LIMIT, sink=None)
    rec = record(one, two)
    del rec["newton_correction"]
    assert A.judge_value(rec, LIMIT, sink=None)["outcome"] == A.TO_JUDGE


def test_ordinary_grid_error_false_state_and_neither():
    values, limits = {"q": 1.0}, {"q": lambda v: 1e-3}
    finest = {(1, "q"): 1.0, (2, "q"): 1.0}
    falling = {(s, n): {"q": 1 + e} for s in (1, 2) for n, e in ((100, 0.016), (200, 0.004), (400, 0.001))}
    assert [x[0] for x in A.classify(falling, values, limits, finest).values()] == [A.ORDINARY] * 4
    hole = dict(falling)
    hole[2, 100] = {"q": 0.6}
    got = A.classify(hole, values, limits, finest)
    assert got[2, 100][0] == A.FALSE and got[1, 100][0] == A.UNCLASSIFIED      # its twin differs: it is not the false one
    steep = {(s, n): {"q": 1 + e} for s in (1, 2) for n, e in ((100, 0.5), (200, 0.002), (400, 0.0005))}
    assert A.classify(steep, values, limits, finest)[1, 100][0] == A.FALSE


SINK = {"Re_theta": LIMIT, "H": LIMIT}


def sink_starts():
    still = [dict(Re_theta=500.0, H=1.4), dict(Re_theta=500.1, H=1.4001)]
    return [dict(s, domain_sequence=list(still), ambient_sequence=list(still)) for s in good()]


def judged(two):
    return A.judge_value(record(sink_starts()[0], two), LIMIT, sink=SINK)["outcome"]


def test_a_settled_sink_row_has_its_value():
    assert judged(sink_starts()[1]) == A.VALUE


def test_a_doubled_domain_that_moves_the_value_gives_no_value():
    two = sink_starts()[1]
    two["domain_sequence"] = [dict(Re_theta=500.0, H=1.4), dict(Re_theta=500.0, H=1.42)]
    assert judged(two) == A.NO_VALUE


def test_an_ambient_sequence_that_has_not_settled_gives_no_value():
    two = sink_starts()[1]
    two["ambient_sequence"] = [dict(Re_theta=500.0, H=1.4), dict(Re_theta=520.0, H=1.4)]
    assert judged(two) == A.NO_VALUE


def test_a_sink_row_without_one_of_the_fields_gives_no_value():
    for key in ("domain_sequence", "ambient_sequence"):
        two = sink_starts()[1]
        del two[key]
        assert judged(two) == A.NO_VALUE
    two = sink_starts()[1]
    two["domain_sequence"] = [dict(Re_theta=500.0), dict(Re_theta=500.0)]
    assert judged(two) == A.NO_VALUE
    with pytest.raises(ValueError):
        A.judge_value(record(*sink_starts()), LIMIT, sink={"H": LIMIT})
