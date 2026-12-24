"""principle-c1r on B1D: registry, the smooth path, and the row tool on stand-ins and invented records.  No row is solved."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from turbmom import b1d_rough as R
from turbmom import b1d_v1 as V
from turbmom import b1d_v1r as X

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_score as S  # noqa: E402
import b1d_v1r_rows as T  # noqa: E402

CAL = ROOT / "reports/turbmom_ops/constants/calibration"


def test_registry_holds_the_constants_of_the_code_and_all_13_rows():
    one, r = (json.loads((CAL / f"{n}.json").read_text()) for n in ("principle-c1", "principle-c1r"))
    assert r["values"] == {**one["values"], "B_s": R.BS}
    assert (V.KAPPA, V.A, V.P, V.Q, V.C, V.DAMP_EXP) == tuple(r["values"][k] for k in ("kappa", "A", "p", "q", "c", "s"))
    assert set(r["constants_added"][0]["calibration_row_ids"]) == set(T.the_rows(True)) and len(T.the_rows(True)) == 13


def test_a_smooth_case_is_handed_to_version_1_unchanged(monkeypatch):
    seen = []
    monkeypatch.setattr(V, "solve", lambda *a, **k: seen.append((a, k)) or "v1")
    case = dict(flow="pipe", Re_b=5e4, utau=0.05)
    assert X.solve(case, 400, 2, 1e-9, domain=1.0) == "v1"
    assert seen[0][0][0] is case and seen == [((case, 400, 2, 1e-9), dict(domain=1.0))]
    with pytest.raises(ValueError):
        X.records(case, lambda v: 1.0)


def test_only_the_seven_fully_rough_rows_are_solved_and_the_six_transitional_cannot_run():
    rows = T.the_rows(True)
    assert len(T.plan(rows)) == 7 and {rows[i]["flow"] for i in T.plan(rows)} == {"rough_wall"}
    other = next(r for r in rows.values() if r["flow"] == "rough_wall_transitional")
    with pytest.raises(T.Refused):
        T.case_of(other)
    with pytest.raises(R.NoForm):                                # past the tool, the solver refuses it as well
        R.solve(dict(flow="rough_channel", Re_tau=640, ks=0.05, row_flow=other["flow"]), 200)


def test_rows_are_refused_without_the_permission_of_the_launch(tmp_path, monkeypatch):
    monkeypatch.setenv("B1D_SCORED_RUN", str(tmp_path / "none.json"))
    monkeypatch.setattr(X, "records", lambda *a, **k: pytest.fail("a row was solved"))
    with pytest.raises(SystemExit, match="permission"):
        T.main(["start", "--out", str(tmp_path / "o"), "--run-rows", "--ledger", str(tmp_path / "l.jsonl")])


def test_joint_steps_for_the_roughness_function():
    lim = 0.007
    rec = X.records(dict(flow="rough_channel", Re_tau=600, ks=0.084, row_flow="rough_wall"), lambda v: lim)
    for k in (0, 1):
        a, b = (rec["solves"][s]["starts"][k] for s in ("smooth", "rough"))
        assert a["grids"] == b["grids"]
        assert abs((a["values"][1] - b["values"][1]) - (a["values"][0] - b["values"][0])) <= lim
    assert max(rec["newton_correction"].values()) < 1e-9 and rec["finer_grids"]["dU"][0]["grids"][-1] >= 3200


def test_trial_from_solve_to_answers(tmp_path, monkeypatch):
    monkeypatch.setattr(T, "provenance", lambda: dict(commit="c", source_sha256={}, tool_sha256={}))
    assert T.main(["start", "--out", str(tmp_path)]) == 0
    out = SimpleNamespace(a=tmp_path / "a.json", p=tmp_path / "p.md")
    assert T.main(["answers", str(tmp_path), "--trial", "--answers", str(out.a), "--page", str(out.p)]) == 0
    assert [a["status"] for a in json.loads(out.a.read_text())["answers"]] == ["turbulent"] * 2
    assert "calibration" in out.p.read_text()


def test_the_thirteen_rows_pass_the_frozen_scorer_with_invented_records(tmp_path, monkeypatch):
    """the row records are made up (one constant for every row): shows the path only."""
    rows = T.the_rows(True)
    start = lambda k, v: dict(start=k, iteration_converged=True, tol=1e-8, tol_tight=1e-9, grids=[200, 400], values=[v, v],
                              nut_max=100.0, value_tight=v)
    (tmp_path / "v1r_records").mkdir()
    for n, rid in enumerate(T.plan(rows)):
        values = dict(main=0.05) if rows[rid]["quantity"] == "lambda" else dict(smooth=17.0, rough=10.0)
        rec = dict(solves={s: dict(starts=[start(1, v), start(2, v)]) for s, v in values.items()}, failed_checks=[],
                   finer_grids={}, newton_correction={s: 1e-12 for s in values}, newton_shift={s: 0.0 for s in values})
        (tmp_path / "v1r_records" / f"{n:03d}.json").write_text(json.dumps(dict(
            format=T.FORMAT, trial=False, rows={rid: rec}, provenance=dict(commit="c", source_sha256={}, tool_sha256={}))))
    doc, _ = T.build(tmp_path, trial=False)
    status = {a["row_id"]: a["status"] for a in doc["answers"]}
    assert sorted(status.values()) == ["cannot run"] * 6 + ["turbulent"] * 7
    _, results = S.evaluate(json.loads(json.dumps(doc)), rows)
    assert not any(r["status"] == "not run" for r in results.values())
