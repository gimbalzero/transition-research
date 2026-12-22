"""The runner of the side columns (tools/b1d_rc_rows.py): frozen rows only with the permission of the launch.  The
solver here is a stub: nothing is solved."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_adapter as A  # noqa: E402
import b1d_rc_rows as T  # noqa: E402
import b1d_run_rows as R  # noqa: E402


def reached(*a, **k):
    raise AssertionError("a solver was reached")


@pytest.fixture
def stubbed(monkeypatch, tmp_path):
    monkeypatch.setattr(T, "solve_case", reached)
    monkeypatch.setattr(R, "machine", lambda: "test")            # platform.processor() runs a subprocess
    monkeypatch.setattr(T, "provenance", lambda: dict(source_sha256={}, tool_sha256={}))
    real = subprocess.run
    monkeypatch.setattr(T.subprocess, "run", lambda cmd, **k: real(cmd, **k) if cmd[0] == "git" else reached())
    monkeypatch.delenv("B1D_SCORED_RUN", raising=False)
    monkeypatch.setattr(R, "PERMISSION", str(tmp_path / "none.json"))
    (tmp_path / "list").touch()
    return ["--model", "sa_rc", "--out", str(tmp_path / "o"), "--ledger", str(tmp_path / "list")]


def commands(base):
    return [["start", *base], ["shard", "--shard", "1/4", *base], ["part", "--index", "0", *base]]


def permission(tmp_path, **change):
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    given = dict(repo=str(ROOT), commit=head, models=["sa_rc"], out=str(tmp_path / "o"))
    given.update(change)
    path = tmp_path / "permission.json"
    path.write_text(json.dumps(given))
    return path


def test_the_rows_are_the_f3_rows_and_every_one_is_frozen():
    rows = T.the_rows(True)
    assert len(rows) == 27 and {r["family"] for r in rows.values()} == {"F3"}
    assert all(R.is_frozen(i, r) for i, r in rows.items())
    assert not any(R.is_frozen(i, r) for i, r in T.the_rows(False).items())


def test_no_route_solves_a_frozen_row_without_permission(stubbed, tmp_path):
    for argv in commands(stubbed):
        with pytest.raises(SystemExit, match="without the permission"):
            T.main(argv + ["--run-rows"])
    assert not (tmp_path / "o" / "side_records").exists() and (tmp_path / "list").read_text() == ""


@pytest.mark.parametrize("change, why", [(dict(models=["sa", "sst"]), "models"), (dict(commit="0" * 40), "another commit"),
                                         (dict(out="/nowhere"), "output directory"),
                                         (dict(repo="/elsewhere"), "another checkout")])
def test_a_permission_that_does_not_fit_is_refused(stubbed, tmp_path, monkeypatch, change, why):
    monkeypatch.setenv("B1D_SCORED_RUN", str(permission(tmp_path, **change)))
    with pytest.raises(SystemExit, match=why):
        T.main(commands(stubbed)[2] + ["--run-rows"])


def test_a_fitting_permission_lets_the_part_through(stubbed, tmp_path, monkeypatch):
    monkeypatch.setenv("B1D_SCORED_RUN", str(permission(tmp_path)))
    with pytest.raises(AssertionError, match="a solver was reached"):
        T.main(commands(stubbed)[2] + ["--run-rows"])


def test_a_trial_needs_no_permission_and_leaves_the_shared_list_alone(stubbed, tmp_path):
    with pytest.raises(AssertionError, match="a solver was reached"):
        T.main(commands(stubbed)[2])
    assert (tmp_path / "list").read_text() == ""
    assert '"trial": true' in (tmp_path / "o" / "rc_runs.jsonl").read_text()


def test_side_records_stay_apart(stubbed, tmp_path, monkeypatch):
    rows = T.the_rows(False)
    case, group = T.cases(rows)[1]
    monkeypatch.setattr(T, "solve_case", lambda case, group, model, saved=None: {r["row_id"]: {"solves": {}}
                                                                                for r in group})
    T.main(["part", "--index", "1", *stubbed])
    written = tmp_path / "o" / "side_records"
    assert json.loads(next(written.glob("*.json")).read_text())["format"] == T.FORMAT
    assert not (tmp_path / "o" / "records").exists()
    with pytest.raises(A.AdapterError):                                   # the adapter does not take them
        A.read_records(written, ["sa"], {r["row_id"]: r for r in group}, {})
    (tmp_path / "o" / "records").mkdir()                                  # a reference run's directory
    with pytest.raises(SystemExit, match="kept apart"):
        T.main(["part", "--index", "0", *stubbed])
    ref = ["part", "--model", "sa_rc", "--index", "0", "--out", str(tmp_path / "p"), "--run-rows", "--ledger",
           str(ROOT / A.RUN_LIST)]
    with pytest.raises(SystemExit, match="its own run list|their own run list|no run list"):
        T.main(ref)


def test_names_labels_and_the_one_cap():
    assert list(T.MODELS) == ["sa_rc", "sst_vrc"] and T.COLUMNS == {"sa_rc": "S-A-RC", "sst_vrc": "SST-VRC"}
    assert T.CAP == {("sst_vrc", "rotating_channel"): 3200}
    failed = dict(start=1, iteration_converged=False, grid=3200)
    accepted = dict(start=1, grids=[200, 400], values=[1.0, 1.0], value_tight=1.0, iteration_converged=True)
    rec = dict(solves={"main": {"starts": [failed, dict(failed, start=2)]}})
    assert T.capped_unfinished(rec, 3200) == [] and len(T.capped_unfinished(rec, None)) == 2
    early = dict(solves={"main": {"starts": [dict(failed, grid=1600)]}})
    assert len(T.capped_unfinished(early, 3200)) == 1
    channel, curved = dict(flow="rotating_channel", Ro=0.5), dict(flow="curved_channel", R=10.0)
    assert T.CAP_NOTE in T.notes(rec, "sst_vrc", channel)
    good = dict(solves={"main": {"starts": [accepted, dict(accepted, start=2)]}})
    assert T.notes(good, "sst_vrc", channel) == [T.CARRIES["sst_vrc"]]
    assert T.notes(rec, "sst_vrc", curved) == [T.CARRIES["sst_vrc"], T.CURVED_NOTE]
    assert T.notes(rec, "sa_rc", channel) == []


@pytest.mark.parametrize("model, flow, key, limit", [("sa_rc", "rotating_channel", "Ro", 1.90),
                                                     ("sa_rc", "rotating_pipe", "N", 0.97),
                                                     ("sst_vrc", "rotating_pipe", "N", 1.84),
                                                     ("sst_vrc", "rotating_channel", "Ro", 0.0)])
def test_the_label_above_the_compared_rotation(model, flow, key, limit):
    start = lambda nut: dict(solves={"main": {"starts": [dict(start=1, grids=[200, 400], values=[1.0, 1.0],
                                                             value_tight=1.0, nut_max=nut)]}})
    noted = lambda nut, x: T.UNCOMPARED_NOTE in T.notes(start(nut), model, {"flow": flow, key: x})
    assert noted(2.0, limit + 0.01) and not noted(0.9, limit + 0.01)          # laminar rows do not carry it
    if limit:
        assert not noted(2.0, limit)


@pytest.mark.parametrize("flow, model, nmax", [("rotating_channel", "sst_vrc", 3200), ("rotating_channel", "sa_rc", None),
                                               ("curved_channel", "sst_vrc", None)])
def test_the_cap_reaches_the_solver(monkeypatch, flow, model, nmax):
    rc = R.load(ROOT, "b1d_rc")
    seen = {}

    def run_case(case, group, key, **kw):
        seen.update(kw)
        raise KeyboardInterrupt

    monkeypatch.setattr(rc, "run_case", run_case)
    case, group = next(c for c in T.cases(T.the_rows(False)) if c[0]["flow"] == flow)
    with pytest.raises(KeyboardInterrupt):
        T.solve_case(case, group, model)
    assert seen.get("nmax") == nmax
