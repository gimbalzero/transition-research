"""tools/b1d_rsm_join.py on made-up documents: no run directory, nothing solved, every number invented."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rsm_join as J  # noqa: E402
import b1d_score as S  # noqa: E402


def check(result="pass"):
    return dict(laminar=dict(result=result, log="x.log"), manufactured=dict(result="pass", log="y.log"))


def doc(rows, flow, **change):
    row = next(r for r in rows.values() if r["flow"] == flow and r["quantity"] in ("Ub+", "Cf"))
    start = dict(start=1, status="turbulent", iteration_converged=True, tol=1e-7, tol_tight=1e-8, grids=[200, 400],
                 values=[1.0, 1.0], value_tight=1.0, nut_max=50.0)
    answer = dict(row_id=row["row_id"], column="c", inputs=S.inputs_of(row), status="turbulent", single_code=True,
                  provenance=dict(commit="a" * 40, script="s"),
                  solves=dict(main=dict(starts=[start, dict(start, start=2)])))
    column = dict(cal_key=None, reference=None, section8={flow: check()})
    column.update(change)
    return dict(format=S.FORMAT, invented=True, columns=dict(c=column), answers=[answer])


def test_two_documents_become_one_and_the_scorer_renders_it():
    rows = S.load_rows()
    joined = J.join([doc(rows, "annulus_axial"), doc(rows, "open_channel")])
    assert len(joined["answers"]) == 2 and set(joined["columns"]["c"]["section8"]) == {"annulus_axial", "open_channel"}
    text = J.document(dict(joined, invented=True), "# notes\n", rows)
    assert text.startswith("# notes") and "INVENTED" in text.upper()


def test_a_row_twice_or_two_declarations_are_refused():
    rows = S.load_rows()
    with pytest.raises(J.A.Refused, match="answered twice"):
        J.join([doc(rows, "annulus_axial"), doc(rows, "annulus_axial")])
    with pytest.raises(J.A.Refused, match="declared in two ways"):
        J.join([doc(rows, "annulus_axial"), doc(rows, "open_channel", cal_key="S-A")])
    other = doc(rows, "open_channel")
    other["columns"]["c"]["section8"] = {"annulus_axial": check("fail")}
    with pytest.raises(J.A.Refused, match="different checks"):
        J.join([doc(rows, "annulus_axial"), other])


def test_different_model_files_are_refused(tmp_path):
    for name, digest in (("a", "1"), ("b", "2")):
        d = tmp_path / name / "rsm_records"
        d.mkdir(parents=True)
        (d / "ssglrr_000.json").write_text('{"provenance": {"source_sha256": {"m.py": "%s"}}}' % digest)
    with pytest.raises(J.A.Refused, match="identical model files"):
        J.same_model([tmp_path / "a", tmp_path / "b"])


def test_two_wall_rows_take_the_own_wall_answers_and_keep_the_rms_ones_beside():
    a = lambda rid, v: dict(row_id=rid, status="turbulent", v=v, solves=dict(main=dict(starts=[])))
    six = dict(columns={}, answers=[a("one", 1), a("two", 1), a("held", 1)])
    other = dict(columns={}, answers=[a("three", 1)])
    walls = dict(columns={}, answers=[a("two", 2)])
    docs, beside = J.take_walls(six, other, walls, {"held"})
    assert [(x["row_id"], x["v"]) for d in docs for x in d["answers"]] == [("one", 1), ("three", 1), ("two", 2)]
    assert set(beside) == {"two", "held"}


def test_rough_rows_cannot_run_and_the_scorer_says_so():
    rows = S.load_rows()
    answers = J.cannot_run(rows, "c", "a" * 40)
    assert answers and {rows[a["row_id"]]["flow"] for a in answers} == set(J.ROUGH)
    column = dict(cal_key=None, reference=None, section8={})
    _, results = S.evaluate(dict(format=S.FORMAT, invented=True, columns=dict(c=column), answers=answers), rows)
    assert {r["status"] for r in results.values()} == {"cannot run"}


def test_the_added_run_replaces_its_rows_and_keeps_the_earlier_ones_beside():
    a = lambda rid, v: dict(row_id=rid, v=v)
    parts = [dict(answers=[a("one", 1), a("two", 1)]), dict(answers=[a("three", 2)])]
    out, beside = J.take_added(parts, dict(answers=[a("two", 3)]), {"three"})
    assert [(x["row_id"], x["v"]) for d in out for x in d["answers"]] == [("one", 1), ("two", 3)]
    assert set(beside) == {"two", "three"}
