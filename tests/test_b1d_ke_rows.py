"""The runner of the Launder-Sharma column (tools/b1d_ke_rows.py): every row it plans gets its own record, it keeps its
output apart, and it solves no frozen row without a permission that names "ke".  Nothing is solved here."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_ke_rows as K  # noqa: E402
import b1d_run_rows as R  # noqa: E402


def args(out, run_rows=True):
    return type("A", (), dict(out=str(out), run_rows=run_rows, ledger=str(ROOT / K.LEDGER), repeat_of=None,
                              reason=None))()


def test_trial_stand_ins_are_off_row():
    rows = K.trial_rows()
    assert not [i for i, r in rows.items() if R.is_frozen(i, r)]


def test_every_planned_row_is_in_exactly_one_part_and_the_rest_are_named():
    every = K.S.load_rows()
    got = [r["row_id"] for _, group in K.cases(every) for r in group]
    assert len(got) == len(set(got))
    assert sorted(got) == sorted(i for i, r in every.items() if r["family"] not in K.NOT_SOLVED)
    assert set(K.NOT_SOLVED) == {"F4", "F5", "F7"}


def test_two_wall_cases_start_from_each_walls_own_friction_velocity():
    b1d, ke = R.load(ROOT, "b1d"), R.load(ROOT, "b1d_ke")
    seen = 0
    for case, _ in K.cases(K.trial_rows()) + K.cases(K.S.load_rows()):
        ut = case.get("utau")
        if not isinstance(ut, list) or ut[0] == ut[1]:
            continue
        seen += 1
        P = b1d.Problem(b1d.setup(case), ke.MODEL, 400)
        F, _ = P.start(1.0)                                     # nothing is solved: the starting fields only
        for end, i in ((0, 60), (1, -61)):
            d1 = P.su.nu / (0.41 * ut[end])                      # SPEC: k = u_tau^2 / 0.3, falling as d^2 below nu_t = nu
            assert F["k"][i] == pytest.approx(ut[end] ** 2 / 0.3 * min(1.0, (P.d[i] / d1) ** 2), rel=1e-12), case
    assert seen > 10


def permit(tmp_path, monkeypatch, models, out):
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    path = tmp_path / "permission.json"
    path.write_text(json.dumps(dict(repo=str(ROOT), commit=head, models=models, out=str(out))))
    monkeypatch.setenv("B1D_SCORED_RUN", str(path))


def test_rows_refused_without_permission(tmp_path, monkeypatch):
    monkeypatch.setenv("B1D_SCORED_RUN", str(tmp_path / "none.json"))
    with pytest.raises(SystemExit, match="refused"):
        K.run_part(args(tmp_path / "out"), 0)
    assert not (tmp_path / "out" / "ke_records").exists()


def test_permission_must_name_ke(tmp_path, monkeypatch):
    out = tmp_path / "out"
    permit(tmp_path, monkeypatch, ["sa", "kw", "sst"], out)
    with pytest.raises(SystemExit, match="does not name these models"):
        K.run_part(args(out), 0)


def test_kept_apart_from_the_reference_records_and_run_list(tmp_path):
    (tmp_path / "records").mkdir()
    with pytest.raises(SystemExit, match="kept apart"):
        K.check_out(tmp_path)
    a = args(tmp_path / "out")
    a.ledger = str(ROOT / K.RUN_LIST)
    with pytest.raises(SystemExit, match="own run list"):
        K.ledgers(a)


def test_left_lists_missing_parts_and_failures(tmp_path, capsys):
    a = args(tmp_path / "out", run_rows=False)
    R.append_run(K.ledgers(a), dict(event="failed", model="ke", rows=["a"], out="b", index=1, attempt=1, fault=False,
                                  error="RuntimeError: x"))
    assert K.left(a) == 1
    text = capsys.readouterr().out
    assert "no record: part 000" in text and "failed: part 001 attempt 1 RuntimeError: x" in text


def test_free_shear_five_scored_rows_refused_without_permission(tmp_path, monkeypatch):
    assert list(K.free_rows(True)) == [f"free_shear.S.{f}" for f in
                                       ("plane_jet", "round_jet", "plane_wake", "mixing_r0", "mixing_r06")]
    assert not [i for i, r in K.free_rows(False).items() if R.is_frozen(i, r)]
    monkeypatch.setenv("B1D_SCORED_RUN", str(tmp_path / "none.json"))
    a = args(tmp_path / "out")
    a.free = True
    for index in range(5):
        with pytest.raises(SystemExit, match="refused"):
            K.run_part(a, index)
    with pytest.raises(SystemExit, match="refused"):
        K.permit_all(a, K.parts(a))
    a.free = False
    with pytest.raises(SystemExit, match="refused"):
        K.permit_all(a, K.parts(a))
    assert not (tmp_path / "out" / "ke_records").exists()
