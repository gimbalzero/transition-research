"""The reader of the Launder-Sharma column on invented records for every planned row, through the frozen scorer to the
page; and what it refuses.  Every number here is made up (the value 1.0 for every quantity)."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_ke_answers as A  # noqa: E402
import b1d_ke_rows as T  # noqa: E402

V = 1.0


def start(k, row, correction=False):
    s = dict(start=k, iteration_converged=True, grids=[200, 400], values=[V, V], value_tight=V, tol=1e-7,
             tol_tight=1e-8, nut_max=50.0)
    if row["flow_kind"] == "sink":
        entry = dict(Re_theta=V, H=V)
        s.update(ambient_sequence=[entry, entry], domain_sequence=[entry, entry])
    return s


def invented(tmp_path, held=()):
    rows = T.S.load_rows()
    for index, (_, group) in enumerate(T.cases(rows)):
        out = {r["row_id"]: dict(T.R.row_header(r), column=T.COLUMN,
                                 solves=dict(main=dict(starts=[start(1, r), start(2, r)])),
                                 newton_correction=dict(main=1e-3 if r["row_id"] in held else 1e-9),
                                 newton_shift=dict(main=0.0), failed_checks=[]) for r in group}
        record = dict(format=T.FORMAT, model=T.MODEL, column=T.COLUMN, solver="wall", trial=False,
                      provenance=dict(commit="invented", script="invented", source_sha256={}, tool_sha256={}),
                      rows=out)
        T.R.write(T.part_path(tmp_path, index), record)
    return rows


def test_invented_records_for_every_row_reach_the_page(tmp_path):
    rows = invented(tmp_path)
    answers, page = tmp_path / "a.json", tmp_path / "p.md"
    assert A.main([str(tmp_path), "--answers", str(answers), "--page", str(page), "--invented"]) == 0
    doc, text = json.loads(answers.read_text()), page.read_text()
    status = {a["row_id"]: a["status"] for a in doc["answers"]}
    assert sorted(status) == sorted(i for i, r in rows.items() if r["family"] not in ("F4", "F7"))
    assert {status[i] for i, r in rows.items() if r["family"] == "F5"} == {"cannot run"}
    assert {status[i] for i, r in rows.items() if r["family"] not in ("F4", "F5", "F7")} == {"turbulent"}
    assert all(x in text for x in ("INVENTED", "not verified", "second edition", "cannot run", "Faults"))


def test_a_missing_part_is_refused(tmp_path):
    invented(tmp_path)
    T.part_path(tmp_path, 0).unlink()
    with pytest.raises(A.Refused, match="no record yet"):
        A.build(tmp_path, trial=False)


def test_a_held_row_has_no_answer_until_ruled(tmp_path):
    rows = invented(tmp_path, held=("channel.Ub.Re186",))
    doc, text = A.build(tmp_path, trial=False, invented=True)
    assert "channel.Ub.Re186" not in {a["row_id"] for a in doc["answers"]} and "HELD" in text
    digest = A.blind(tmp_path, trial=False)["held"][0]["record_sha256"]
    ruling = dict(rulings=[dict(row_id="channel.Ub.Re186", record_sha256=digest, ruling="accept", report="x")])
    doc, _ = A.build(tmp_path, trial=False, invented=True, rulings=ruling)
    assert "channel.Ub.Re186" in {a["row_id"] for a in doc["answers"]} and len(rows) > 100
    ruling["rulings"][0]["record_sha256"] = "0"
    with pytest.raises(A.Refused, match="another record"):
        A.build(tmp_path, trial=False, invented=True, rulings=ruling)


def test_the_comparison_log_gives_a_second_code_for_every_scored_flow():
    diffs = A.two_code()
    need = {r["flow"] for r in T.S.load_rows().values() if r["family"] not in T.NOT_SOLVED}
    assert need <= set(diffs) and max(diffs.values()) < 1e-3


def test_invented_free_shear_records_reach_the_page(tmp_path):
    """the five rows, every number made up; jets and wake are single-code, so alone they read "not run"."""
    rows = T.free_rows(True)
    for index, (rid, row) in enumerate(rows.items()):
        s = dict(iteration_converged=True, grids=[400, 800], values=[V, V], value_tight=V, tol=1e-8, tol_tight=1e-9,
                 nut_max=1.0, ambient_sequence=[V, V], domain_sequence=[V, V], solver_status="turbulent")
        out = {rid: dict(T.R.row_header(row), column=T.COLUMN,
                         solves=dict(main=dict(starts=[dict(s, start=1), dict(s, start=2)])))}
        T.R.write(T.part_path(tmp_path, index, "free"),
                  dict(format=T.FORMAT, model=T.MODEL, column=T.COLUMN, solver="free", trial=False, rows=out,
                       provenance=dict(commit="invented", script="invented", source_sha256={}, tool_sha256={})))
    doc, text = A.build_free(tmp_path)
    assert [a["row_id"] for a in doc["answers"]] == list(rows)
    assert {a["row_id"]: a["single_code"] for a in doc["answers"]} == \
        {i: not i.split(".")[-1].startswith("mixing") for i in rows}
    assert "single-code" in text
    T.part_path(tmp_path, 0, "free").unlink()
    with pytest.raises(A.Refused, match="no record yet"):
        A.build_free(tmp_path)


def test_altered_mode_never_touches_the_rows():
    a = type("A", (), dict(altered=True, free=True, run_rows=True))()
    with pytest.raises(SystemExit, match="never with --run-rows"):
        T.parts(a)
    assert all(i.startswith("altered.") and not r["scored"] for i, r in T.altered_rows().items())
