"""Frozen rows are solved only with the permission of the launch (tools/b1d_run_rows.py).  Every solver here is a stub
that fails the test if it is reached: nothing is solved."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_offrow_run as O  # noqa: E402
import b1d_run_rows as R  # noqa: E402
import b1d_score as S  # noqa: E402

ROWS = S.load_rows()
FROZEN_ID = "channel.Ub.Re186"


def test_every_frozen_row_is_recognised_and_no_off_row_case_is():
    assert all(R.is_frozen(i, r) for i, r in ROWS.items())
    doc = json.loads((ROOT / "reports/turbmom_ops/b1d/offrow_rows.json").read_text())
    assert doc["rows"] and not any(R.is_frozen(r["row_id"], r) for r in doc["rows"])
    other_name = dict(ROWS[FROZEN_ID], row_id="renamed", quantity_group="x", value_centre=1.0, w=0.5)
    assert R.is_frozen("renamed", other_name)                             # by content, not by name or file
    assert not R.is_frozen("free.mixing_r03", dict(family="F7"))          # the verification mixing layer


@pytest.fixture
def stubbed(monkeypatch, tmp_path):
    def reached(*a, **k):
        raise AssertionError("a solver was reached")

    for name in ("wall_part", "free_part", "v1_part"):
        monkeypatch.setattr(R, name, reached)
    monkeypatch.setattr(R, "provenance", lambda root, solver: dict(source_sha256={}))
    monkeypatch.setattr(R, "part_rows", lambda args, solver, model, index, rows: [FROZEN_ID])
    monkeypatch.setattr(R, "all_parts", lambda args: [("sa", "wall", 0)])
    monkeypatch.setattr(R, "shard_parts", lambda args, k, n: [("sa", "wall", 0)])
    real = subprocess.run
    monkeypatch.setattr(R.subprocess, "run", lambda cmd, **k: real(cmd, **k) if cmd[0] == "git" else reached())
    monkeypatch.delenv("B1D_SCORED_RUN", raising=False)
    monkeypatch.setattr(R, "PERMISSION", str(tmp_path / "none.json"))
    (tmp_path / "list").touch()
    base = ["--out", str(tmp_path / "o"), "--ledger", str(tmp_path / "list"), "--run-rows"]
    return [["start", "--model", "sa", *base], ["shard", "--model", "sa", "--shard", "1/4", *base],
            ["part", "--model", "sa", "--solver", "wall", "--index", "0", *base],
            ["part", "--model", "sa", "--solver", "free", "--index", "0", *base],
            ["start", "--v1", *base]]


def permission(tmp_path, **change):
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    given = dict(repo=str(ROOT), commit=head, models=["sa"], out=str(tmp_path / "o"), **{})
    given.update(change)
    path = tmp_path / "permission.json"
    path.write_text(json.dumps(given))
    return path


def test_start_shard_and_part_refuse_frozen_rows_without_permission(stubbed, tmp_path):
    for argv in stubbed:
        with pytest.raises(SystemExit, match="without the permission"):
            R.main(argv)
    assert not (tmp_path / "o" / "records").exists() and (tmp_path / "list").read_text() == ""


@pytest.mark.parametrize("change, why", [(dict(commit="0" * 40), "another commit"), (dict(models=["kw"]), "models"),
                                         (dict(out="/nowhere"), "output directory"),
                                         (dict(repo="/elsewhere"), "another checkout"), (dict(models=None), "TypeError")])
def test_a_permission_that_does_not_fit_is_refused(stubbed, tmp_path, monkeypatch, change, why):
    monkeypatch.setenv("B1D_SCORED_RUN", str(permission(tmp_path, **change)))
    with pytest.raises(SystemExit, match=why):
        R.main(stubbed[2])


def test_the_permission_that_fits_lets_the_part_through(stubbed, tmp_path, monkeypatch):
    monkeypatch.setenv("B1D_SCORED_RUN", str(permission(tmp_path)))
    with pytest.raises(AssertionError, match="a solver was reached"):
        R.main(stubbed[2])


def test_a_permission_inside_the_repository_is_refused(stubbed, monkeypatch):
    monkeypatch.setenv("B1D_SCORED_RUN", str(ROOT / "reports/turbmom_ops/b1d/frozen_inputs.json"))
    with pytest.raises(SystemExit, match="outside the repository"):
        R.main(stubbed[2])


IN_A_COPY = """
import sys; sys.path.insert(0, 'tools')
import b1d_run_rows as R
def reached(*a, **k):
    raise AssertionError('a solver was reached')
R.wall_part = R.free_part = R.v1_part = reached
R.part_rows = lambda *a: ['channel.Ub.Re186']
R.all_parts = lambda args: [('sa', 'wall', 0)]
R.shard_parts = lambda args, k, n: [('sa', 'wall', 0)]
for argv in (['start', '--model', 'sa'], ['shard', '--model', 'sa', '--shard', '1/4'],
             ['part', '--model', 'sa', '--solver', 'wall', '--index', '0']):
    try:
        R.main(argv + ['--out', sys.argv[1], '--ledger', sys.argv[2], '--run-rows'])
    except SystemExit as e:
        print(e)
"""


def test_the_permission_of_this_checkout_does_not_work_in_a_copy(tmp_path):
    copy = tmp_path / "copy"
    for part in ("tools", "reports/turbmom_ops/b1d"):
        shutil.copytree(ROOT / part, copy / part)
    (tmp_path / "list").touch()
    env = dict(B1D_SCORED_RUN=str(permission(tmp_path)), PATH="/usr/bin:/bin", HOME=str(tmp_path))
    got = subprocess.run([sys.executable, "-c", IN_A_COPY, str(tmp_path / "o"), str(tmp_path / "list")], cwd=copy,
                         env=env, capture_output=True, text=True, check=True).stdout
    assert got.count("it names another checkout") == 3 and not (tmp_path / "o" / "records").exists()


def test_the_off_row_runner_stops_on_a_frozen_row(tmp_path):
    copy = tmp_path / "copy"
    for part in ("tools", "reports/turbmom_ops/b1d"):
        shutil.copytree(ROOT / part, copy / part)
    with pytest.raises(subprocess.CalledProcessError):                    # its row files are still the frozen ones
        O.check_off_row(copy)
