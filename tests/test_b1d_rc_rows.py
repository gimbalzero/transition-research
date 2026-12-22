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
