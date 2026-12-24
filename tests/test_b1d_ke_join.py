"""The joining of the Launder-Sharma free-shear answers with reference columns, on invented answers only: every number
here is made up, and no published or sealed file is read."""
import hashlib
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


def run_folder(tmp_path, ke):
    """invented records and run list that hold the column's answers."""
    folder, lines, digests = tmp_path / "ke_records", [], {}
    folder.mkdir(exist_ok=True)
    for i, a in enumerate(json.loads(ke.read_text())["answers"]):
        starts = [{k: v for k, v in s.items() if k != "status"} | dict(solver_status=s["status"])
                  for s in a["solves"]["main"]["starts"]]
        path = folder / f"free_{i:03d}.json"
        path.write_text(json.dumps(dict(rows={a["row_id"]: dict(solves=dict(main=dict(starts=starts)))})))
        digests[a["row_id"]] = hashlib.sha256(path.read_bytes()).hexdigest()
        lines.append(json.dumps(dict(event="written", rows=[a["row_id"]], record_sha256=digests[a["row_id"]])))
    ledger = tmp_path / "ke_runs.jsonl"
    ledger.write_text("\n".join(lines) + "\n")
    return folder, ledger, digests


JET, WAKE, R0, R06 = ("free_shear.S.plane_jet", "free_shear.S.plane_wake", "free_shear.S.mixing_r0",
                      "free_shear.S.mixing_r06")


def joined(tmp_path, name, failed=None, unaccepted=()):
    """the command on invented files; failed = {row: why}.  Returns (document, page, statuses of the column)."""
    ref, ke = files(tmp_path)
    folder, ledger, digests = run_folder(tmp_path, ke)
    failed = failed or {}
    found = {}
    for rid, row in T.free_rows(True).items():
        compared = rid != R0 and rid not in unaccepted
        why = failed.get(rid, "") if compared else "not compared"
        found[rid] = dict(compared=compared, follows_flow=rid == R0 or compared, agrees=compared and rid not in failed,
                          difference=None if not compared or "gave no value" in why else
                          (0.01 if rid in failed else 2e-4), why=why, flow=row["flow"], record_sha256=digests[rid])
    compare = tmp_path / f"compare_{name}.json"
    compare.write_text(json.dumps(dict(trial=False, limit=1e-3, rows=found)))
    out, page = tmp_path / f"{name}.json", tmp_path / f"{name}.md"
    assert J.main(["--reference", str(ref), "--ke", str(ke), "--answers", str(out), "--page", str(page), "--comparison",
                   str(compare), "--records", str(folder), "--ledger", str(ledger)]) == 0
    doc, text = json.loads(out.read_text()), page.read_text()
    for a in json.loads(ref.read_text())["answers"]:
        assert J.block(a) in ref.read_text() and J.block(a) in out.read_text()
    assert f"compare.json sha256 {hashlib.sha256(compare.read_bytes()).hexdigest()}" in text
    mine = {a["row_id"]: a["single_code"] for a in doc["answers"] if a["column"] == T.COLUMN}
    return mine, text, {rid for rid, col in statuses(doc) if col == T.COLUMN}


def beside_rows(text, rid):
    """the lines that follow a table holding the row."""
    lines = text.split("\n")
    return [x for i, x in enumerate(lines) if x.startswith(f"*{rid}: ") and any(y.startswith(f"| {rid} ")
                                                                                  for y in lines[:i])]


def test_all_agree(tmp_path):
    mine, text, got = joined(tmp_path, "all")
    assert len(got) == 5 and not any(mine.values()) and "single-code: they count here" not in text
    assert "Plane jet, round jet, plane wake and mixing layer r = 0.6: a second code" in text
    assert beside_rows(text, R0) and "was not compared" in beside_rows(text, R0)[0]
    assert "r = 0 was not compared" in text and "r = 0.3 alone" not in text and "parameters that are not rows" in text
    head = text.split("# B1D scores")[0]
    assert "**Free shear.** A pass means" in head and "unknown for Launder-Sharma" in head and "not known for SST" in head


@pytest.mark.parametrize("why, words", [
    ("more than 0.1 %", "the two codes differ by more than 0.1 %"),
    ("the second code did not settle", "the check failed (the second code did not settle)"),
    ("the second code gave no value", "the check failed (the second code gave no value)")])
def test_a_jet_that_fails_is_taken_out_and_named_for_what_it_is(tmp_path, why, words):
    mine, text, got = joined(tmp_path, "jet", failed={JET: why})
    assert JET not in got and len(got) == 4 and words in text and "does not agree" not in text
    assert "Round jet, plane wake and mixing layer r = 0.6: a second code" in text
    assert any(x.startswith(f"| {JET} ") and "not run" in x for x in text.split("\n"))
    assert f"*{JET}: not run: not verified" in text
    if why != "more than 0.1 %":
        assert "not of the model or of the first code" in text and "differ by more than" not in text


def test_r06_failing_takes_r0_with_it(tmp_path):
    mine, text, got = joined(tmp_path, "r06", failed={R06: "more than 0.1 %"})
    assert R0 not in got and R06 not in got and len(got) == 3 and "both mixing rows are not run" in text
    assert f"*{R0}: not run: not verified" in text and "r = 0 was not compared" not in text


def test_unaccepted_rows_keep_their_answers(tmp_path):
    mine, text, got = joined(tmp_path, "un", unaccepted=(R06, WAKE))
    assert len(got) == 5 and mine[WAKE] is True and mine[R0] is False       # mixing keeps its r = 0.3 second code
    assert "with no accepted value at r = 0.6 it rests on r = 0.3 alone" in text
    assert "plane wake: not compared, the column's row has no accepted value; it keeps its status and stays single-code" \
        in text.lower()


def test_the_comparison_is_asked_for_and_held_to_its_records(tmp_path):
    ref, ke = files(tmp_path)
    args = ["--reference", str(ref), "--ke", str(ke), "--answers", str(tmp_path / "o.json"), "--page",
            str(tmp_path / "o.md")]
    with pytest.raises(SystemExit, match="--no-comparison"):
        J.main(args)
    assert J.main(args + ["--no-comparison"]) == 0
    assert "No comparison of the second code" in (tmp_path / "o.md").read_text()
    folder, ledger, digests = run_folder(tmp_path, ke)
    found = {rid: dict(compared=False, follows_flow=False, agrees=False, difference=None, why="", flow=r["flow"],
                       record_sha256=digests[rid]) for rid, r in T.free_rows(True).items()}
    compare = tmp_path / "c.json"

    def refused(match, rows=found):
        compare.write_text(json.dumps(dict(trial=False, rows=rows)))
        with pytest.raises(A.Refused, match=match):
            J.join([str(ref)], str(ke), str(compare), str(folder), str(ledger))

    refused("one record", {**found, JET: dict(found[JET], record_sha256="0" * 64)})
    with pytest.raises(A.Refused, match="only with --records"):
        J.join([str(ref)], str(ke), str(compare))
    doc = json.loads(ke.read_text())
    doc["answers"][0]["solves"]["main"]["starts"][0]["nut_max"] = 2.0
    ke.write_text(json.dumps(doc, indent=1) + "\n")
    refused("do not hold this record")


def test_without_a_reference_second_code_jets_stay_not_run(tmp_path):
    ref, ke = files(tmp_path, ref_second=False)
    doc = J.join([str(ref)], str(ke))[0]
    assert {v for (rid, col), v in statuses(doc).items() if col == T.COLUMN and "mixing" not in rid} == {"not run"}


def test_jets_count_only_beside_a_column_with_a_second_code(tmp_path):
    ref, ke = files(tmp_path)
    alone = statuses(json.loads(ke.read_text()))
    assert {v for (rid, _), v in alone.items() if "mixing" not in rid} == {"not run"}
    both = statuses(J.join([str(ref)], str(ke))[0])
    assert "not run" not in {v for (_, col), v in both.items() if col == T.COLUMN}


def test_refusals(tmp_path):
    ref, ke = files(tmp_path)
    with pytest.raises(A.Refused, match="from --ke and from nowhere else"):
        J.join([str(ke)], str(ref))
    other = tmp_path / "compact.json"
    other.write_text(json.dumps(json.loads(ref.read_text())))
    with pytest.raises(A.Refused, match="byte for byte"):
        J.join([str(other)], str(ke))
