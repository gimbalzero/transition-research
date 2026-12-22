"""The runner of the Launder-Sharma column (tools/b1d_ke_rows.py): it keeps its output apart and solves no frozen row
without a permission that names "ke".  Nothing is solved here."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_ke_rows as K  # noqa: E402
import b1d_run_rows as R  # noqa: E402


def args(out, run_rows=True):
    return type("A", (), dict(out=str(out), run_rows=run_rows, ledger=str(ROOT / K.LEDGER), wall_only=False,
                              free_root=str(ROOT), repeat_of=None, reason=None))()


def test_trial_stand_ins_are_off_row():
    rows = K.trial_rows()
    assert not [i for i, r in rows.items() if R.is_frozen(i, r)]


def test_plan_covers_every_row_once_but_the_held_back_flow():
    every = K.S.load_rows()
    got = [r["row_id"] for _, group in K.cases(every) for r in group] + K.free_ids(every)
    held = [i for i, r in every.items() if r["family"] in K.HELD_BACK]
    assert len(held) == 2 and not set(held) & set(got)
    assert sorted(got + held) == sorted(every)


def permit(tmp_path, monkeypatch, models, out):
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    path = tmp_path / "permission.json"
    path.write_text(json.dumps(dict(repo=str(ROOT), commit=head, models=models, out=str(out))))
    monkeypatch.setenv("B1D_SCORED_RUN", str(path))


def test_rows_refused_without_permission(tmp_path, monkeypatch):
    monkeypatch.setenv("B1D_SCORED_RUN", str(tmp_path / "none.json"))
    with pytest.raises(SystemExit, match="refused"):
        K.run_part(args(tmp_path / "out"), "wall", 0)
    assert not (tmp_path / "out" / "ke_records").exists()


def test_permission_must_name_ke(tmp_path, monkeypatch):
    out = tmp_path / "out"
    permit(tmp_path, monkeypatch, ["sa", "kw", "sst"], out)
    with pytest.raises(SystemExit, match="does not name these models"):
        K.run_part(args(out), "wall", 0)


def test_kept_apart_from_the_reference_records_and_run_list(tmp_path):
    (tmp_path / "records").mkdir()
    with pytest.raises(SystemExit, match="kept apart"):
        K.check_out(tmp_path)
    a = args(tmp_path / "out")
    a.ledger = str(ROOT / K.RUN_LIST)
    with pytest.raises(SystemExit, match="own run list"):
        K.ledgers(a)


def test_rough_rows_are_cannot_run_and_complete():
    rows = K.S.load_rows()
    group = [r for r in rows.values() if r["family"] == "F5"]
    records = K.rough_record(group)
    assert len(records) == 13
    for row in group:
        assert not K.missing_labels(row, records[row["row_id"]])
        assert not K.unfinished_starts(records[row["row_id"]])
