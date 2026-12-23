"""The joining of the Launder-Sharma free-shear answers with reference columns, on invented answers only: every number
here is made up, and no published or sealed file is read."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_ke_answers as A  # noqa: E402
import b1d_ke_join as J  # noqa: E402
import b1d_ke_rows as T  # noqa: E402

REFERENCE = "S-A (with f_t2)"


def column(name, reference, second_on_jets):
    """an invented answers document of the five rows, value 1.0 everywhere."""
    s = dict(iteration_converged=True, grids=[400, 800], values=[1.0, 1.0], value_tight=1.0, tol=1e-8, tol_tight=1e-9,
             nut_max=1.0, ambient_sequence=[1.0, 1.0], domain_sequence=[1.0, 1.0], status="turbulent")
    rows, answers = T.free_rows(True), []
    for rid, row in rows.items():
        has = second_on_jets or row["flow"] == "mixing_layer"
        a = dict(row_id=rid, column=name, inputs=A.S.inputs_of(row), single_code=not has,
                 provenance=dict(commit="invented", script="invented"),
                 solves=dict(main=dict(starts=[dict(s, start=1), dict(s, start=2)])), status="turbulent")
        if has:
            a["second_code"] = dict(max_rel_difference=1e-4)
        answers.append(a)
    checks = {r["flow"]: dict(laminar=dict(result="pass", log="invented"),
                              manufactured=dict(result="pass", log="invented")) for r in rows.values()}
    return dict(format=A.S.FORMAT, columns={name: dict(cal_key=None, reference=reference, section8=checks)},
                answers=answers, invented=True)


def files(tmp_path, ref_second=True):
    paths = []
    for name, doc in (("ref.json", column(REFERENCE, "S-A", ref_second)), ("ke.json", column(T.COLUMN, None, False))):
        paths.append(tmp_path / name)
        paths[-1].write_text(json.dumps(doc, indent=1, allow_nan=False) + "\n", encoding="utf-8")
    return paths


def statuses(doc):
    _, results = A.S.evaluate(json.loads(json.dumps(doc)), A.S.load_rows())
    return {(rid, col): r["status"] for (rid, col), r in results.items()}


def test_jets_and_wake_count_only_beside_a_column_with_a_second_code(tmp_path):
    ref, ke = files(tmp_path)
    alone = statuses(json.loads(ke.read_text()))
    assert {v for (rid, _), v in alone.items() if "mixing" not in rid} == {"not run"}
    out, page = tmp_path / "joint.json", tmp_path / "joint.md"
    assert J.main(["--reference", str(ref), "--ke", str(ke), "--answers", str(out), "--page", str(page)]) == 0
    text, doc = out.read_text(), json.loads(out.read_text())
    assert "not run" not in {v for (_, col), v in statuses(doc).items() if col == T.COLUMN}
    for a in json.loads(ref.read_text())["answers"]:
        assert J.block(a) in ref.read_text() and J.block(a) in text
    mine = {a["row_id"]: a["single_code"] for a in doc["answers"] if a["column"] == T.COLUMN}
    assert mine == {i: "mixing" not in i for i in mine}
    lines = page.read_text().split("\n")
    heading = [i for i, x in enumerate(lines) if A.S.F7_LABEL in x]
    assert heading and all(any(J.CALIBRATION in x for x in lines[i:i + 12]) for i in heading)
    with pytest.raises(SystemExit, match="new file"):
        J.main(["--reference", str(ref), "--ke", str(ke), "--answers", str(out), "--page", str(page)])


def test_without_a_reference_second_code_jets_stay_not_run(tmp_path):
    ref, ke = files(tmp_path, ref_second=False)
    doc, _ = J.join([str(ref)], str(ke))
    assert {v for (rid, col), v in statuses(doc).items() if col == T.COLUMN and "mixing" not in rid} == {"not run"}


def test_refusals(tmp_path):
    ref, ke = files(tmp_path)
    with pytest.raises(A.Refused, match="from --ke and from nowhere else"):
        J.join([str(ke)], str(ref))
    other = tmp_path / "compact.json"
    other.write_text(json.dumps(json.loads(ref.read_text())))
    with pytest.raises(A.Refused, match="byte for byte"):
        J.join([str(other)], str(ke))
