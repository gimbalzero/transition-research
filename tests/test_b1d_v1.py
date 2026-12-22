"""Version 1 of our rule on B1D (src/turbmom/b1d_v1.py): constants, formula, records, and what it must not solve.
No benchmark row is solved here."""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

from turbmom import b1d_v1 as V
from turbmom import sigma

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_score as S  # noqa: E402
import b1d_v1_rows as R  # noqa: E402

CASES = json.loads((ROOT / "reports/turbmom_ops/b1d/v1_cases.json").read_text())["cases"]


def test_constants_are_the_frozen_six():
    values = json.loads((ROOT / "reports/turbmom_ops/constants/calibration/principle-c1.json").read_text())["values"]
    assert (V.KAPPA, V.A, V.P, V.Q, V.C, V.DAMP_EXP) == tuple(values[k] for k in ("kappa", "A", "p", "q", "c", "s"))


def test_length_is_the_registered_formula():
    d = np.linspace(0.01, 1.0, 40)
    for that, ratio in ((1 - 0.9 * d, 1 - 0.5 * d), (1 + 2 * d, 1 + d)):
        theirs = sigma.length(d, that, 500 * d, d, np.inf, ratio, ratio)
        assert np.allclose(V.length(d, 500 * d, that, ratio), theirs, rtol=1e-13)


def test_record_of_an_off_row_case_is_read_by_the_scorer():
    case = dict(CASES["channel"], utau=0.05)
    got = V.records(case, ["Ub_plus"], {"Ub_plus": lambda v: 1e-3 * abs(v)})
    row = dict(flow_kind="wall", w=0.01, value_unit="fraction of the centre", value_centre=1.0, quantity="Ub+")
    for start in got["Ub_plus"]["starts"]:
        assert S.start_state(dict(start, status="turbulent"), row, None, "test")[0] == "turbulent"


def test_no_defined_form_is_recorded_as_cannot_run():
    row = dict(flow_kind="wall", w=0.01, value_unit="fraction of the centre", value_centre=1.0, quantity="lambda")
    for start in V.cannot_run()["starts"]:
        assert S.start_state(dict(start, status="cannot run"), row, None, "test")[0] == "cannot run"


def test_the_held_back_flow_is_not_solved():
    with pytest.raises(V.NotRun):
        V.solve(dict(flow="injection"), 200)


@pytest.mark.parametrize("bulk, power", [("gap", 0), ("r-weighted", 1)])
def test_curved_channel_stress_balance_and_bulk_setting(monkeypatch, bulk, power):
    """with the rule off the flow is laminar: u = (a/nu) r ln r + B r - b/(2 nu r) solves tau = a + b/r^2."""
    monkeypatch.setattr(V, "CURVED_BULK", bulk)
    monkeypatch.setattr(V, "length", lambda d, *a, **k: np.zeros_like(d))
    case = dict(CASES["curved_channel"], utau=0.02)
    nu, ri, ro = 1 / case["Re_b"], case["R"] - 0.5, case["R"] + 0.5
    r = np.linspace(ri, ro, 200001)
    shapes = [r * np.log(r) / nu, -1 / (2 * nu * r), r]                # coefficients a, b, B
    mean = [np.trapezoid(u * r**power, r) / np.trapezoid(r**power, r) for u in shapes]
    a, b, _ = np.linalg.solve([[u[0] for u in shapes], [u[-1] for u in shapes], mean], [0, 0, 1])
    got = V.solve(case, 800)[0]
    assert got["Cf_convex"] == pytest.approx(2 * abs(a + b / ri**2), rel=1e-4)
    assert got["Cf_concave"] == pytest.approx(2 * abs(a + b / ro**2), rel=1e-4)


def test_the_plan_leaves_out_exactly_the_held_back_rows():
    rows = S.load_rows()
    parts = R.plan(rows)
    planned = [i for _, ids in parts for i in ids]
    left = [rows[i]["flow"] for i in rows if i not in planned]
    assert set(left) == {"injection_suction"} and len(left) == 2
    assert len(planned) == len(set(planned))
    assert sum(len(ids) for case, ids in parts if case is None) == 13


@pytest.mark.parametrize("later, labels", [
    ({1600: 1.0, 3200: 1.0}, []), ({1600: None, 3200: 1.0}, [V.FAILED]), ({1600: 1.0, 3200: 1.01}, [V.MOVED]),
    ({1600: None, 3200: 1.01}, [V.FAILED, V.MOVED])])
def test_an_accepted_pair_is_followed_to_the_finer_grids_and_only_labelled(monkeypatch, later, labels):
    """SPEC section 4: the accepted value stays the score; later grids are printed and label the row."""
    grids = {200: 1.0, 400: 1.0, 800: 1.0, **later}

    def fake(case, n, start=1, tol=1e-8, source=None, domain=1.0, probe=None):
        if grids[n] is None:
            raise V.NoSolution("invented")
        return {"Ub_plus": grids[n]}, 50.0

    monkeypatch.setattr(V, "solve", fake)
    beside = {}
    got = V.records({"flow": "channel"}, ["Ub_plus"], {"Ub_plus": lambda v: 1e-3}, beside=beside)
    for start, finer in zip(got["Ub_plus"]["starts"], beside["Ub_plus"]["finer_grids"]):
        assert start["grids"] == [200, 400] and start["values"] == [1.0, 1.0]
        assert set(start) == {"start", "iteration_converged", "tol", "tol_tight", "grids", "values", "nut_max",
                              "value_tight"}
        assert finer["grids"][-1] == 3200 and finer["labels"] == labels
        assert finer["values"] == [grids[n] for n in finer["grids"]]


def test_the_curved_channel_scores_the_r_weighted_mean_and_prints_the_gap_mean():
    assert V.CURVED_BULK == "r-weighted"
    case = dict(CASES["curved_channel"], utau=0.05)
    beside = {}
    got = V.records(case, ["Cf_convex"], {"Cf_convex": lambda v: 1e-3 * v}, beside=beside)
    scored = got["Cf_convex"]["starts"][0]["values"][1]
    gap = V.solve(dict(case, bulk="gap"), got["Cf_convex"]["starts"][0]["grids"][1])[0]["Cf_convex"]
    assert beside["Cf_convex"]["gap_mean"] == pytest.approx(gap, rel=1e-12)
    assert abs(gap / scored - 1) > 1e-3


def test_a_programming_error_stops_the_run_and_a_numerical_failure_does_not(monkeypatch):
    case = dict(CASES["channel"], utau=0.05)
    monkeypatch.setattr(V, "shear", lambda tau, mu, rho_l2: np.zeros(3) + np.zeros(4))      # a shape mismatch
    with pytest.raises(ValueError, match="broadcast"):
        V.records(case, ["Ub_plus"], {"Ub_plus": lambda v: 1e-3 * v})
    with pytest.raises(ValueError):
        V.records(dict(case, flow="chanel"), ["Ub_plus"], {"Ub_plus": lambda v: 1e-3 * v})


@pytest.mark.parametrize("failure", [V.BracketFailure, V.IterationFailure, V.SingularSystem, np.linalg.LinAlgError])
def test_named_numerical_failures_are_recorded_with_their_reason(monkeypatch, failure):
    def fake(case, n, start=1, tol=1e-8, source=None, domain=1.0, probe=None):
        if n in (200, 1600):                                   # one grid of steps 2 and 3, one finer one
            raise failure(f"invented at {n}")
        return {"Ub_plus": 1.0}, 50.0

    monkeypatch.setattr(V, "solve", fake)
    beside = {}
    got = V.records({"flow": "channel"}, ["Ub_plus"], {"Ub_plus": lambda v: 1e-3}, beside=beside)
    assert got["Ub_plus"]["starts"][0]["grids"] == [400, 800]
    finer = beside["Ub_plus"]["finer_grids"][0]
    assert finer["labels"] == [V.FAILED]
    assert [x.split(":")[0] for x in finer["failures"]] == ["200 intervals", "1600 intervals"]


def test_a_failed_gap_mean_solve_is_said(monkeypatch):
    def fake(case, n, start=1, tol=1e-8, source=None, domain=1.0, probe=None):
        if case.get("bulk") == "gap":
            raise V.NoSolution("invented")
        return {"Cf_convex": 1.0}, 50.0

    monkeypatch.setattr(V, "solve", fake)
    beside = {}
    V.records({"flow": "curved_channel"}, ["Cf_convex"], {"Cf_convex": lambda v: 1e-3}, beside=beside)
    assert "invented" in beside["Cf_convex"]["gap_mean_failed"] and "gap_mean" not in beside["Cf_convex"]


LIM = {"Ub_plus": lambda v: 1e-3 * abs(v)}


def fail_at(monkeypatch, when):
    """every solve runs as usual except those `when(n, tol, domain)` names, which fail to iterate."""
    real = V.solve

    def solve(case, n, start=1, tol=1e-8, source=None, domain=1.0, probe=None):
        if when(n, tol, domain):
            raise V.IterationFailure("put in by the test")
        return real(case, n, start, tol, source, domain, probe)

    monkeypatch.setattr(V, "solve", solve)


def test_a_failed_tighter_solve_moves_on_and_its_grid_stays_the_coarse_half(monkeypatch):
    case = dict(CASES["channel"], utau=0.05)
    first, _ = V._start_record(case, 1, ["Ub_plus"], LIM, fine=0)
    a, b = first["Ub_plus"]["grids"]
    fail_at(monkeypatch, lambda n, tol, domain: n == b and tol < 1e-8)
    got, finer = V._start_record(case, 1, ["Ub_plus"], LIM, fine=0)
    assert got["Ub_plus"]["grids"] == [b, 2 * b] and got["Ub_plus"]["iteration_converged"]
    assert "value_tight" in got["Ub_plus"]
    assert finer["Ub_plus"]["failures"] == [f"{b} intervals, tighter tolerance (step 3): "
                                            "IterationFailure: put in by the test"]


def test_tighter_solves_that_fail_on_every_grid_leave_the_start_unconverged(monkeypatch):
    fail_at(monkeypatch, lambda n, tol, domain: tol < 1e-8)
    case = dict(CASES["channel"], utau=0.05)
    got, _ = V._start_record(case, 1, ["Ub_plus"], LIM, nmax=1600, fine=0)
    r = got["Ub_plus"]
    assert not r["iteration_converged"] and r["grid"] == 1600 and "values" not in r
    assert sum("tighter tolerance" in x for x in r["attempts"]) >= 2


def test_a_failed_domain_solve_takes_the_grid_out_of_the_next_pair(monkeypatch):
    case = dict(CASES["sink"], utau=0.05)
    lim = {q: (lambda v: 1e-3 * abs(v)) for q in ("Re_theta", "H")}
    first, _ = V._start_record(case, 1, list(lim), lim, fine=0)
    b = first["H"]["grids"][1]
    fail_at(monkeypatch, lambda n, tol, domain: domain == 2.0 and n == 2 * b)
    got, finer = V._start_record(case, 1, list(lim), lim, fine=0)
    assert got["H"]["grids"] == [2 * b, 4 * b] and len(got["H"]["domain_sequence"]) == 2
    assert f"{b} intervals, doubled domain on {2 * b}" in finer["H"]["failures"][0]


def test_a_doubled_domain_may_exceed_the_finest_grid():
    case = dict(CASES["sink"], utau=0.05)
    lim = {q: (lambda v: 1e-3 * abs(v)) for q in ("Re_theta", "H")}
    first, _ = V._start_record(case, 1, list(lim), lim, fine=0)
    b = first["H"]["grids"][1]
    got, _ = V._start_record(case, 1, list(lim), lim, nmax=b, fine=0)
    assert got["H"]["grids"][1] == b and len(got["H"]["domain_sequence"]) == 2


@pytest.mark.parametrize("error", [MemoryError(), OSError("disk"), RuntimeError("not enough memory")])
def test_a_machine_fault_is_no_status(monkeypatch, error):
    def bad(*a, **k):
        raise error

    monkeypatch.setattr(V, "splu", bad)
    lim = {q: (lambda v: 1e-3 * abs(v)) for q in ("Re_theta", "H")}
    with pytest.raises(type(error)):
        V.records(dict(CASES["sink"], utau=0.05), list(lim), lim)


@pytest.mark.parametrize("name", ["channel", "annulus", "compressible_pipe"])
def test_the_correction_test_finds_an_error_in_a_state(name):
    probe = []
    V.solve(dict(CASES[name], utau=0.05), 400, probe=probe)
    p = probe[0]
    assert p.measure()[0] < 1e-8
    p.x = p.x * (1 + 1e-3 * np.sin(np.linspace(3.0, 23.0, len(p.x))))
    assert p.measure()[0] > 1e-4


def test_a_wall_record_carries_its_correction_and_the_shift_only_when_large(monkeypatch):
    case = dict(CASES["channel"], utau=0.05)
    beside = {}
    V.records(case, ["Ub_plus"], LIM, beside=beside)
    assert 0 <= beside["Ub_plus"]["newton_correction"] < V.HELD_ABOVE and beside["Ub_plus"]["newton_shift"] < 1e-6
    assert beside["Ub_plus"]["failed_checks"] == []
    monkeypatch.setattr(V.Probe, "measure", lambda self: (3e-4, {"Ub_plus": 0.02}, {"Ub_plus": 10.0}))
    V.records(case, ["Ub_plus"], LIM, beside=beside)
    assert beside["Ub_plus"]["newton_correction"] == 3e-4 and beside["Ub_plus"]["newton_shift"] == pytest.approx(2.0)  # 0.02 of 1e-2
