"""tools/b1d_rsm_holes.py on invented records: nothing here is a sealed record or a row's number."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import b1d_rsm_holes as H  # noqa: E402

ROW = dict(value_unit="fraction of the centre", value_centre=1.0, w=0.05)


def start(n, values, grids, tight=True):
    out = dict(start=n, grids=grids, values=values)
    if tight:
        out["value_tight"] = values[1]
    return out


def record(one, two, labels=((), ()), grids=(100, 200, 400, 800, 1600, 3200)):
    return dict(solves=dict(main=dict(starts=[one, two])),
                finer_grids=dict(main=[dict(start=i + 1, grids=list(grids), labels=list(x)) for i, x in enumerate(labels)]))


GOOD = record(start(1, [2.0, 2.0005], [200, 400]), start(2, [2.0, 2.0005], [100, 200]))


def solve(cells, start_no=1, tol=1e-7, r=1e-15):
    return dict(cells=cells, start=start_no, tol=tol, method="solve", equations=dict(R11=dict(R_over_column=r)))


def judge(rec, failing=(), nonpositive=False, reproduced=True):
    got = H.check_row(ROW, rec, list(failing))
    return got, H.category(got, nonpositive, reproduced)


def test_agreeing_starts_without_labels_stand_even_with_a_coarse_failure():
    got, cat = judge(GOOD, [solve(100, 2)])
    assert (got["a"], got["b"], got["in_pair"], cat) == (True, True, ["start 2 coarse"], H.STANDS)


def test_disagreeing_starts_and_a_missing_pair_give_spec_status():
    for two in (start(2, [2.1, 2.1005], [200, 400]), start(2, [2.0, 2.0005], [200, 400], tight=False),
                start(2, [2.0, 2.4], [200, 400])):
        got, cat = judge(record(start(1, [2.0, 2.0005], [200, 400]), two))
        assert not got["a"] and cat == H.SPEC
    got, cat = judge(record(start(1, [2.0, 2.0005], [200, 400]), dict(start=2)))
    assert cat == H.SPEC


def test_a_finer_grid_label_goes_to_the_judge():
    rec = record(start(1, [2.0, 2.0005], [200, 400]), start(2, [2.0, 2.0005], [200, 400]),
                 labels=((), ("finer grid failed",)))
    got, cat = judge(rec)
    assert got["a"] and not got["b"] and cat == H.JUDGE


def test_finest_grid_large_residual_nonpositive_and_unreproduced_go_to_the_judge():
    assert judge(GOOD, [solve(3200)])[1] == H.JUDGE
    assert judge(GOOD, [solve(100, r=1e-8)])[1] == H.JUDGE
    assert judge(GOOD, nonpositive=True)[1] == H.JUDGE
    assert judge(GOOD, reproduced=False)[1] == H.JUDGE
    got, _ = judge(GOOD, [solve(400, tol=1e-8)])
    assert got["in_pair"] == ["start 1 fine (tighter)"]


def test_the_output_holds_no_number_of_a_record(tmp_path, capsys):
    rid = next(i for i, r in H.S.load_rows().items() if r["flow"] == "pipe")
    rec = record(start(1, [123.456, 123.4561], [200, 400]), start(2, [123.456, 123.4561], [200, 400]))
    path = tmp_path / "ssglrr_001.json"
    path.write_text(json.dumps(dict(rows={rid: rec})), encoding="utf-8")
    assert H.main(["--set", f"run1={path}"]) == 0
    said = capsys.readouterr().out
    assert "123." not in said and "| a yes | b yes |" in said and "rows for the judge: none" in said


def test_the_join_puts_the_check_on_the_page():
    import b1d_rsm_join as J

    def line(run, part, rid, cat, to="no"):
        return f"{run} {part:03d} {rid} | a yes | b yes | pair to 3200 {to} | part fails reading no | {cat}"

    check = [line("run1", 1, "x.a", J.SPEC_STATUS), line("walls", 1, "x.a", J.STANDS), line("run1", 2, "x.b", J.STANDS, "yes")]
    replay = [dict(runner="b1d_rsm_walls", part=1)]
    front, per_row = J.check_notes(check, replay, {"x.a": "walls", "x.b": "run1"}, ["x.a", "x.b", "x.rough"])
    assert "2 stand, 0 have" in front[0] and "1 have no record" in front[0]
    assert front[2].endswith("x.b.") and front[3].endswith("x.b.") and per_row == {"x.b": ["- node-by-node replay pending"]}
    with pytest.raises(J.A.Refused):
        J.check_notes(check[:1], replay, {"x.b": "run1"}, ["x.b"])
