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
PIPE_N1 = "rotating_pipe.lambda.Re0_3020.16.N1.case33"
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
        d = judged(PIPE, "sa_rc", hidden)                # the released row is SST-VRC's only
        assert d["value"] is None and d["error"] is None and d["starts"] is None
    channel = judged(CHANNEL, "sst_vrc", rec(1.0, pairs=(False, False)))
    assert channel["labels"][0] == T.CHANNEL and channel["starts"] is None
    r3 = judged(T.R3_ROWS[0], "sst_vrc", rec(1.0, pairs=(True, False)))
    assert r3["labels"][0] == T.CURVED_R3 and r3["value"] is None and r3["starts"] is None
    with pytest.raises(SystemExit, match="no label"):
        judged(PIPE, "sa_rc", rec(1.0, pairs=(False, False)))


def test_the_table(tmp_path, capsys, monkeypatch):
    (tmp_path / "side_records").mkdir()
    record = dict(format="b1d-rc-side-1", model="sa_rc", trial=False, provenance=dict(commit="723cddba"),
                  rows={PIPE: rec(centre(PIPE), corr=1.0)})
    (tmp_path / "side_records" / "sa_rc_010.json").write_text(json.dumps(record))
    head = "| row | a | b | status | value | starts | error |\n|---|---|---|---|---|---|---|\n"
    body = "".join(f"| {i} | | | fail | 1 | | +9% |\n" for i in ROWS)
    for name, title in (("sa", "S-A"), ("sst", "SST")):
        (tmp_path / name).write_text(f"## Scored rows: {title} x\n\n{head}{body}")
    T.main(tmp_path, tmp_path / "sa", tmp_path / "sst")
    out = capsys.readouterr().out
    assert T.ABOVE in out and T.SOURCE["sa_rc"] in out and f"Held rows (SPEC section 4): {PIPE} [S-A-RC]." in out
    assert "Counts" not in out and "| held |" in out
    HELD.main(tmp_path / "side_records")
    listed = capsys.readouterr().out
    assert "held yes | shift below 0.1 yes" in listed
    record["model"] = "sst_vrc"
    (tmp_path / "side_records" / "sa_rc_010.json").write_text(json.dumps(record))
    with pytest.raises(SystemExit, match="not the record"):
        T.main(tmp_path, tmp_path / "sa", tmp_path / "sst")
    monkeypatch.setattr(T, "RELEASED", (*T.RELEASED[:2], T.records(tmp_path)[PIPE, "sst_vrc"][2]))
    capsys.readouterr()
    T.main(tmp_path, tmp_path / "sa", tmp_path / "sst")
    out = capsys.readouterr().out
    assert f"none open. Held and accepted by the judge: {PIPE} [SST-VRC]." in out and "record rows 1; held 1" in listed
    assert f"{centre(PIPE):.6g}" not in listed


N4 = T.RELEASED[0]
FAILED, MOVED = ["finer grid failed"], ["finer grid moved more than the limit"]


def released(**kw):
    """the released row with a correction above the held limit and a small shift."""
    v = kw.pop("v", centre(N4))
    return T.judged(N4, ROWS[N4], "sst_vrc", rec(v, corr=1.0, shift=0.01, **kw), T.RELEASED[2])


def blank(d):
    return d["value"] is None and d["error"] is None and d["starts"] is None


@pytest.mark.parametrize("labels,later", [((), None), (FAILED, None), (MOVED, 1.0), (FAILED, 1.0)])
def test_released_laminar(labels, later):
    d = released(nut=1e-9, labels=labels, later=later)
    assert d["status"] == "laminar" and blank(d)
    assert d["labels"][:3] == [T.ACCEPTED, T.LAMINAR, T.ACCEPTED_LAMINAR]
    confirmed = not labels or (labels == FAILED and later is not None)
    assert (T.NOT_CONFIRMED in d["labels"]) == (not confirmed)


def test_released_turbulent():
    for kw in (dict(), dict(labels=FAILED, later=centre(N4))):
        d = released(**kw)
        assert d["status"] == "inside the limit" and d["value"] is not None and d["starts"] is not None
        assert d["labels"][:2] == [T.ACCEPTED, T.UNCOMPARED]
    assert released(v=centre(N4, 0.9))["status"] == "outside the limit"
    for kw in (dict(labels=MOVED, later=centre(N4, 0.5)), dict(labels=FAILED)):
        d = released(**kw)
        assert d["status"] == "turbulent" and blank(d) and T.NOT_CONFIRMED in d["labels"]
        assert d["labels"][:2] == [T.ACCEPTED, T.UNCOMPARED]


def moved_by_tolerance(record):
    record["solves"]["main"]["starts"][0]["value_tight"] *= 1.5
    return record


def apart(record):
    s = record["solves"]["main"]["starts"][1]
    s["values"], s["value_tight"] = [s["values"][0] * 1.5] * 2, s["values"][0] * 1.5
    return record


@pytest.mark.parametrize("make", [moved_by_tolerance, lambda r: dict(r, solves=dict(main=dict(starts=[
    r["solves"]["main"]["starts"][0], start(2, 1.0, pair=False)])))])
def test_released_unconverged(make):
    d = T.judged(N4, ROWS[N4], "sst_vrc", make(rec(centre(N4), corr=1.0, shift=0.01)), T.RELEASED[2])
    assert d["status"] == "unconverged" and blank(d) and d["labels"][0] == T.ACCEPTED


def test_released_not_unique():
    d = T.judged(N4, ROWS[N4], "sst_vrc", apart(rec(centre(N4), corr=1.0, shift=0.01)), T.RELEASED[2])
    assert d["status"] == "not unique" and d["value"] is None and d["error"] is None and len(d["starts"]) == 2


def test_release_is_for_one_record_only():
    good = rec(centre(N4), corr=1.0, shift=0.01)
    with pytest.raises(SystemExit, match="not the record"):
        T.judged(N4, ROWS[N4], "sst_vrc", good, "0" * 64)
    with pytest.raises(SystemExit, match="not below 0.1"):
        T.judged(N4, ROWS[N4], "sst_vrc", rec(centre(N4), corr=1.0, shift=0.2), T.RELEASED[2])
    for rid, model in ((N4, "sa_rc"), (PIPE_N1, "sst_vrc")):
        d = T.judged(rid, ROWS[rid], model, good, T.RELEASED[2])
        assert d["status"] == "held" and blank(d)


def test_other_rows():
    lam = judged(N4, "sa_rc", rec(centre(N4), nut=1e-9, labels=MOVED, later=1.0))
    assert lam["status"] == "laminar" and blank(lam) and T.NOT_CONFIRMED in lam["labels"]
    tol = judged(N4, "sa_rc", moved_by_tolerance(rec(centre(N4))))
    assert tol["status"] == "unconverged" and blank(tol)
    two = judged(N4, "sa_rc", apart(rec(centre(N4))))
    assert two["status"] == "not unique" and len(two["starts"]) == 2 and two["value"] is None


def test_the_two_walls_of_r3():
    convex, concave = T.R3_ROWS
    none = judged(concave, "sst_vrc", rec(centre(concave), pairs=(False, False)))
    assert none["status"] == "unconverged" and blank(none) and none["labels"][0] == T.CURVED_R3_NONE
    assert "possibly a coarse-grid state" not in " ".join(none["labels"])
    one = judged(convex, "sst_vrc", rec(centre(convex), pairs=(True, False)))
    assert one["status"] == "unconverged" and blank(one) and one["labels"][0] == T.CURVED_R3
    for rid, pairs in ((concave, (True, False)), (convex, (False, False))):
        with pytest.raises(SystemExit, match="no label"):
            judged(rid, "sst_vrc", rec(centre(rid), pairs=pairs))


def test_released_without_a_value_and_moved_grids():
    for make in (moved_by_tolerance, apart):
        d = T.judged(N4, ROWS[N4], "sst_vrc", make(rec(centre(N4), corr=1.0, shift=0.01, labels=MOVED,
                                                      later=centre(N4, 3.0))), T.RELEASED[2])
        assert T.NOT_CONFIRMED in d["labels"] and d["value"] is None
