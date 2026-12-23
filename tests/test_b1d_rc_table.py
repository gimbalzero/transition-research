"""The held check and the table of the side columns, on invented records of real row ids."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import b1d_rc_held as HELD  # noqa: E402
import b1d_rc_table as T  # noqa: E402
import b1d_score as S  # noqa: E402

ROWS = {i: r for i, r in S.load_rows().items() if r["family"] == "F3"}
PIPE = "rotating_pipe.lambda.Re0_3020.16.N4.case35"
CHANNEL = "rotating_channel.Retau_stable.Reb31600.Ro0.45"


def start(k, v, grids=(200, 400), nut=10.0, pair=True):
    if not pair:
        return dict(start=k, iteration_converged=False, grid=25600, tol=1e-7, tol_tight=1e-8, attempts=["x"])
    return dict(start=k, iteration_converged=True, grids=list(grids), values=[v, v], value_tight=v, nut_max=nut,
                tol=1e-7, tol_tight=1e-8)


def rec(v, pairs=(True, True), nut=10.0, corr=1e-9, shift=0.0, labels=(), later=None, notes=()):
    finer = [dict(start=k, grids=[200, 400, 800], values=[v, v, later], labels=list(labels)) for k in (1, 2)]
    return dict(solves=dict(main=dict(starts=[start(k, v, nut=nut, pair=p) for k, p in zip((1, 2), pairs)])),
                newton_correction=dict(main=corr), newton_shift=dict(main=shift), finer_grids=dict(main=finer),
                notes=list(notes), failed_checks=[])


def centre(rid, off=0.0):
    return ROWS[rid]["value_centre"] * (1 + off)


def test_held_and_the_three_cases():
    assert HELD.held(rec(1.0)) == (False, None)
    assert HELD.held(rec(1.0, corr="inf", shift="inf")) == (True, False)
    assert HELD.held(rec(1.0, corr=1e-3, shift=0.01)) == (True, True)
    failed, moved = ["finer grid failed"], ["finer grid moved more than the limit"]
    assert HELD.finer_case(rec(1.0, corr=1e-3, labels=failed)) == HELD.HELD_CASE
    assert HELD.finer_case(rec(1.0, labels=failed, later=1.0)) == HELD.FAILED_ONLY
    assert HELD.finer_case(rec(1.0, labels=failed)) == HELD.NOT_CONFIRMED
    assert HELD.finer_case(rec(1.0, labels=moved, later=1.1)) == HELD.NOT_CONFIRMED


def judged(rid, model, record):
    return T.judged(rid, ROWS[rid], model, record)


def test_what_may_be_printed():
    good = judged(PIPE, "sst_vrc", rec(centre(PIPE)))
    assert good["status"] == "inside the limit" and good["value"] is not None
    assert judged(PIPE, "sst_vrc", rec(centre(PIPE, 0.9)))["status"] == "outside the limit"
    note = rec(centre(PIPE), notes=[T.UNCOMPARED_RECORD])
    assert judged(PIPE, "sst_vrc", note)["labels"][0] == T.UNCOMPARED
    for hidden in (rec(centre(PIPE), corr=1.0), rec(centre(PIPE), nut=1e-9),
                   rec(centre(PIPE), labels=["finer grid moved more than the limit"], later=centre(PIPE, 0.5))):
        d = judged(PIPE, "sst_vrc", hidden)
        assert d["value"] is None and d["error"] is None and d["starts"] is None
    channel = judged(CHANNEL, "sst_vrc", rec(1.0, pairs=(False, False)))
    assert channel["labels"][0] == T.CHANNEL and channel["starts"] is None
    r3 = judged(T.R3_ROWS[0], "sst_vrc", rec(1.0, pairs=(True, False)))
    assert r3["labels"][0] == T.CURVED_R3 and r3["value"] is None and r3["starts"] is None
    with pytest.raises(SystemExit, match="no label"):
        judged(PIPE, "sa_rc", rec(1.0, pairs=(False, False)))


def test_the_table(tmp_path, capsys):
    (tmp_path / "side_records").mkdir()
    record = dict(format="b1d-rc-side-1", model="sst_vrc", trial=False, provenance=dict(commit="723cddba"),
                  rows={PIPE: rec(centre(PIPE), corr=1.0)})
    (tmp_path / "side_records" / "sst_vrc_010.json").write_text(json.dumps(record))
    head = "| row | a | b | status | value | starts | error |\n|---|---|---|---|---|---|---|\n"
    body = "".join(f"| {i} | | | fail | 1 | | +9% |\n" for i in ROWS)
    for name, title in (("sa", "S-A"), ("sst", "SST")):
        (tmp_path / name).write_text(f"## Scored rows: {title} x\n\n{head}{body}")
    T.main(tmp_path, tmp_path / "sa", tmp_path / "sst")
    out = capsys.readouterr().out
    assert T.ABOVE in out and T.SOURCE["sa_rc"] in out and f"Held rows (SPEC section 4): {PIPE} [SST-VRC]." in out
    assert "Counts" not in out and "| held |" in out
    HELD.main(tmp_path / "side_records")
    listed = capsys.readouterr().out
    assert "held yes | shift below 0.1 yes" in listed and "record rows 1; held 1" in listed
    assert f"{centre(PIPE):.6g}" not in listed
