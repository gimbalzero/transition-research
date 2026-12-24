"""Short checks of the 1-D benchmark solver (the full checks are validation/turbmom_b1d_solver_*.py)."""
import json
import math
from pathlib import Path

import numpy as np
import pytest

from turbmom import b1d, b1d_rows_map

ROOT = Path(__file__).resolve().parents[1]

CASES = json.loads((Path(__file__).resolve().parents[1] / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]


def test_laminar_pipe():
    run = b1d.CaseRun(CASES["pipe"], "lam", tol=1e-9)
    assert run.level(400)["lambda"] == pytest.approx(64 / CASES["pipe"]["Re_b"], rel=1e-4)


@pytest.mark.parametrize("model", b1d.MODELS)
def test_turbulent_channel_converges_with_the_grid(model):
    run = b1d.CaseRun(CASES["channel"], model)
    a, b = run.level(200)["Ub_plus"], run.level(400)["Ub_plus"]
    assert run.ok and run.nut_ratio() > 10
    assert abs(a / b - 1) < 1e-3 and 15 < b < 25


def test_every_row_maps_to_a_case_without_solving():
    cases = b1d_rows_map.cases()
    assert len(cases) == 82 and sum(len(rows) for _, rows in cases) == 108
    for case, rows in cases:
        su = b1d.setup(case)
        assert su.nu > 0 and all(u > 0 for u in su.utau) and math.isfinite(su.x1)
        limit = b1d_rows_map.limits(rows)
        assert all(limit[b1d_rows_map.quantity_key(r)](1.0) > 0 for r in rows)


def test_transitional_rows_map_to_cases_without_solving():
    cases = b1d_rows_map.cases(b1d_rows_map.ROWS.with_name("rows_f7_f5t.json"))
    assert len(cases) == 6
    assert sorted(c["measure"] for c, _ in cases) == ["bulk"] * 2 + ["centre"] * 4
    for case, _ in cases:
        assert b1d.setup(case).ks == case["ks_over_delta"]


# ---- regressions: the failures the judge found (b1d_solver_wall_gate1.md), all off-row ----------------------------
def _turbulent(case, model, mult, n=200):
    run = b1d.CaseRun(case, model, mult)
    out = run.level(n)
    assert run.ok, run.note
    assert all(v >= 1 for v in run.nut.values()), run.nut
    return out


@pytest.mark.parametrize("mult", [1.0, 10.0])
@pytest.mark.parametrize("re_tau, ub", [(120, 13.84), (160, 14.75), (200, 15.43)])
def test_komega_channel_does_not_fall_to_laminar(re_tau, ub, mult):
    out = _turbulent(dict(flow="channel", Re_tau=re_tau, utau=1.0), "kw", mult)
    assert out["Ub_plus"] == pytest.approx(ub, rel=2e-3)


def test_komega_couette_does_not_fall_to_laminar():
    out = _turbulent(dict(flow="couette", Re_c=3060.0072, utau=0.058), "kw", 1.0)
    assert out["Cf"] == pytest.approx(0.00589, rel=2e-3)


@pytest.mark.parametrize("r_over_k, lam", [(14, 0.02276), (16, 0.02271), (18, 0.02266)])
def test_sst_rough_pipe_converges(r_over_k, lam):
    out = _turbulent(dict(flow="rough_pipe", r_over_k=r_over_k, Re_D=1e6, utau=0.053), "sst", 1.0)
    assert out["lambda"] == pytest.approx(lam, rel=3e-3)


def test_rough_channel_reports_the_smooth_and_the_rough_solve():
    run = b1d.CaseRun(dict(flow="rough_channel", Re_tau=110, ks_over_delta=0.2, utau=1.0, measure="centre"), "kw", 1.0)
    out = run.level(200)
    assert run.ok and set(run.parts) == set(run.nut) == {"smooth", "rough"}
    assert run.nut["smooth"] >= 1
    assert out["dUplus"] == pytest.approx(run.parts["smooth"]["dUplus"] - run.parts["rough"]["dUplus"])


class _Stub(b1d.CaseRun):
    """level() fails on the first grid and succeeds after it (or raises): for the record logic only."""
    plan = []

    def _level(self, n):
        value = self.plan.pop(0)
        if value is None:
            raise RuntimeError("Factor is exactly singular")
        self.parts, self.nut, self.sol = {"main": {"Ub_plus": value}}, {"main": 50.0}, None
        return {"Ub_plus": value}


def test_a_failed_level_is_never_one_of_the_two_grids(monkeypatch):
    monkeypatch.setattr(b1d, "CaseRun", _Stub)
    _Stub.plan = [None, 15.0, 15.0001, 15.0001]                 # fail at 200, then two agreeing grids, then step 3
    rec = b1d.records(dict(flow="channel", Re_tau=500), "sa", 1.0, {"Ub_plus": lambda v: 1e-3 * v})
    assert rec["Ub_plus"]["main"]["grids"] == [400, 800]


def test_an_exception_is_recorded_with_its_reason(monkeypatch):
    monkeypatch.setattr(b1d, "CaseRun", _Stub)
    _Stub.plan = [None] * 8                                     # every grid up to 25600 fails
    rec = b1d.records(dict(flow="channel", Re_tau=500), "sa", 1.0, {"Ub_plus": lambda v: 1e-3 * v})["Ub_plus"]["main"]
    assert rec["iteration_converged"] is False and rec["grid"] == 25600
    assert rec["attempts"][0] == "200 intervals: RuntimeError"


# ---- SPEC section 4, finer grids; SPEC section 6, the curved-channel bulk mean -----------------------------------
@pytest.mark.parametrize("finer_values, labels", [
    ([15.0001, 15.0001, 15.0001], []),
    ([15.0001, None, 15.0001], ["finer grid failed"]),
    ([15.0001, 15.5, 15.0001], ["finer grid moved more than the limit"]),
])
def test_finer_grids_label_and_never_change_the_record(monkeypatch, finer_values, labels):
    monkeypatch.setattr(b1d, "CaseRun", _Stub)
    lim = {"Ub_plus": lambda v: 1e-3 * v}
    case = dict(flow="channel", Re_tau=500)
    _Stub.plan = [15.0, 15.0001, 15.0001]                       # 200, 400, then step 3
    plain = b1d.records(case, "sa", 1.0, lim)
    _Stub.plan = [15.0, 15.0001, 15.0001] + finer_values        # then 800, 1600, 3200
    finer = {}
    assert b1d.records(case, "sa", 1.0, lim, finer=finer) == plain
    got = finer["Ub_plus"]["main"]
    assert got["grids"] == [200, 400, 800, 1600, 3200] and got["labels"] == labels
    assert got["values"][2:] == finer_values and got["start"] == 1


def test_curved_channel_holds_the_r_weighted_mean():
    case = dict(flow="curved_channel", Re_b=30000, R=5.0, utau=0.055)
    for bulk, weight in (("", "vol"), ("gap", "len")):
        su = b1d.setup(dict(case, bulk=bulk))
        sol = b1d.refine(su, "lam", 200)
        w = getattr(sol.prob, weight)
        assert float(np.sum(w * sol.F["w"]) / w.sum()) == pytest.approx(1.0, abs=1e-9)


class _Rough(b1d.CaseRun):
    """smooth and rough values per grid, for the label on their difference."""
    plan = []

    def _level(self, n):
        a, b = self.plan.pop(0)
        self.parts = {"smooth": {"dUplus": a}, "rough": {"dUplus": b}}
        self.nut, self.sol = {"smooth": 50.0, "rough": 50.0}, None
        return {"dUplus": a - b}


def test_finer_grids_label_the_roughness_difference(monkeypatch):
    monkeypatch.setattr(b1d, "CaseRun", _Rough)
    # each part moves by less than the limit of the difference's size; their difference moves by more
    _Rough.plan = [(20.0, 12.0), (20.0, 12.0), (20.0, 12.0), (20.006, 11.994), (20.006, 11.994), (20.006, 11.994)]
    finer = {}
    b1d.records(dict(flow="rough_channel", Re_tau=500), "sa", 1.0, {"dUplus": lambda v: 1e-3 * abs(v)}, finer=finer)
    assert set(finer["dUplus"]) == {"smooth", "rough", "dU"}
    assert finer["dUplus"]["smooth"]["labels"] == []
    assert finer["dUplus"]["dU"]["labels"] == ["finer grid moved more than the limit"]


def test_newton_correction_is_a_diagnostic_that_changes_nothing():
    case = dict(flow="rough_channel", Re_tau=110, ks_over_delta=0.2, utau=1.0, measure="centre")
    lim = {"dUplus": lambda v: 1e-2 * abs(v)}
    plain_finer, finer, newton = {}, {}, {}
    plain = b1d.records(case, "kw", 1.0, lim, finer=plain_finer)
    assert b1d.records(case, "kw", 1.0, lim, finer=finer, newton=newton) == plain
    assert finer == plain_finer
    assert set(newton["dUplus"]) == {"smooth", "rough"}
    assert all(0 <= v < 1e-5 for v in newton["dUplus"].values())


def test_newton_correction_sees_a_state_that_is_off():
    sol = b1d.refine(b1d.setup(dict(flow="channel", Re_tau=500, utau=1.0)), "sa", 200)
    assert b1d.newton_correction(sol) < 1e-6
    sol.F["nt"][100] *= 1.01
    assert b1d.newton_correction(sol) > 1e-3


# ---- SPEC section 4 step 3: check solves that fail, machine faults; the runner's held-row fields -----------------
@pytest.mark.parametrize("fault", [MemoryError(), OSError(28, "No space left on device"),
                                   json.JSONDecodeError("Expecting value", "", 0), RuntimeError("unexpected"),
                                   KeyError("x")])
def test_a_machine_fault_ends_the_run_and_gives_no_status(monkeypatch, fault):
    class Faulty(b1d.CaseRun):
        def _level(self, n):
            raise fault

    monkeypatch.setattr(b1d, "CaseRun", Faulty)
    with pytest.raises(type(fault)):
        b1d.records(dict(flow="channel", Re_tau=500), "sa", 1.0, {"Ub_plus": lambda v: 1e-3 * v})


class _Checked(b1d.CaseRun):
    """values agree on every grid; `fails(run, n)` forces a solve not to converge.  For the record logic only."""
    fails = staticmethod(lambda run, n: False)

    def _level(self, n):
        self.parts, self.nut = {"main": {"Ub_plus": 15.0}}, {"main": 50.0}
        self.sol = type("S", (), {"prob": type("P", (), {"su": type("U", (), {"x1": 1.0})()})()})()
        self.ok = not self.fails(self, n)
        return {"Ub_plus": 15.0}


def _checked(monkeypatch, flow, fails):
    monkeypatch.setattr(b1d, "CaseRun", _Checked)
    monkeypatch.setattr(_Checked, "fails", staticmethod(fails))
    failed = []
    rec = b1d.records(dict(flow=flow, Re_tau=500), "sa", 1.0, {"Ub_plus": lambda v: 1e-3 * v}, failed=failed)
    return rec["Ub_plus"]["main"], failed


def test_a_failed_tight_solve_leaves_the_grid_as_coarse_half_only(monkeypatch):
    rec, failed = _checked(monkeypatch, "channel", lambda run, n: run.tol < 5e-8 and n == 400)
    assert rec["grids"] == [400, 800] and rec["iteration_converged"] and len(failed) == 1
    assert failed[0] == "start 1: tighter tolerance failed to iterate, check of the grid of 400 intervals"


def test_a_failed_domain_solve_takes_the_grid_out_of_both_places(monkeypatch):
    rec, failed = _checked(monkeypatch, "sink", lambda run, n: run.stretch == 6.0 and n == 800)
    assert rec["grids"] == [800, 1600] and len(failed) == 1            # 400 fails its domain check at 2 x 400
    assert failed[0] == "start 1: doubled domain failed to iterate, check of the grid of 400 intervals"


def test_checks_that_always_fail_end_unconverged_on_the_finest_grid(monkeypatch):
    rec, failed = _checked(monkeypatch, "channel", lambda run, n: run.tol < 5e-8)
    assert rec["iteration_converged"] is False and rec["grid"] == 25600 and len(failed) == 7


def test_held_fields_are_given_and_the_shift_is_in_limit_units(monkeypatch):
    case = dict(flow="channel", Re_tau=500, utau=1.0)
    lim = {"Ub_plus": lambda v: 1e-3 * v}
    newton, shift = {}, {}
    plain = b1d.records(case, "sa", 1.0, lim, newton=newton, shift=shift)
    assert shift == {"Ub_plus": {"main": 0.0}} and newton["Ub_plus"]["main"] < b1d.HELD
    monkeypatch.setattr(b1d, "HELD", 0.0)                      # flag every solve, to exercise the shift
    newton, shift = {}, {}
    assert b1d.records(case, "sa", 1.0, lim, newton=newton, shift=shift) == plain
    assert 0 <= shift["Ub_plus"]["main"] < 1e-3
    monkeypatch.setattr(b1d, "NMAX", 200)
    newton = {}
    b1d.records(case, "sa", 1.0, lim, nmax=200, newton=newton)       # no pair possible: still given
    assert "main" in newton["Ub_plus"]


def test_no_value_reaches_the_texts_of_a_record(monkeypatch):
    class Loud(b1d.CaseRun):
        def _level(self, n):
            raise FloatingPointError("overflow at value 86.90 vs 79.0")

    monkeypatch.setattr(b1d, "CaseRun", Loud)
    rec = b1d.records(dict(flow="channel", Re_tau=500), "sa", 1.0, {"Ub_plus": lambda v: 1e-3 * v})["Ub_plus"]["main"]
    assert rec["iteration_converged"] is False and not any("86.9" in x for x in rec["attempts"])
    assert rec["attempts"][0] == "200 intervals: FloatingPointError"


def test_newton_correction_of_a_bumped_node():
    sol = b1d.refine(b1d.setup(dict(flow="pipe", Re_b=40000, utau=0.05)), "sa", 200)
    sol.F["nt"][100] *= 1 + 1e-4
    assert b1d.newton_correction(sol) == pytest.approx(9.8e-5, rel=0.15)


def test_every_solve_the_sink_record_rests_on_is_measured_whatever_its_grid(monkeypatch):
    real, seen = b1d.newton_correction, []

    def marked(sol, corrected=False):
        value, moved = real(sol, corrected=True)
        seen.append(sol.prob.n)
        if sol.prob.n == 201:                                    # every 200-interval solve carries a mark
            value, moved = 0.5, sol
        return (value, moved) if corrected else value

    monkeypatch.setattr(b1d, "newton_correction", marked)
    case = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]["sink"]
    lim = {"H": lambda v: 5e-5 * abs(v)}                         # the accepted pair is 400/800 at this limit
    newton = {}
    rec = b1d.records(case, "sst", 1.0, lim, newton=newton)
    assert rec["H"]["main"]["grids"][0] > 200                    # the accepted pair is above the ambient grid
    assert newton["H"]["main"] == 0.5 and 201 in seen


def test_a_failed_first_ambient_value_is_a_failed_check(monkeypatch):
    run = b1d.CaseRun(dict(flow="sink", K=2e-6), "kw", 1.0)

    def fails(n, kinf):
        run.ok = False
        return {"Re_theta": 1.0, "H": 1.0}

    monkeypatch.setattr(run, "_sink_at", fails)
    run.ok, run.ambient_failed = True, None
    run._sink(200)
    assert run.ambient_failed == 0
