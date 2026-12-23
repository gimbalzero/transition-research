"""Version 1 in tools/b1d_adapter.py and tools/b1d_run_rows.py, on invented values: no benchmark row is solved.
Also: what the two tools write for the reference models is byte for byte what they wrote before version 1 was added
(golden hashes taken from the tools as at commit 8cd6bdc3)."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tests")]
import b1d_adapter as A  # noqa: E402
import b1d_run_rows as RR  # noqa: E402
import b1d_score as S  # noqa: E402
import test_b1d_adapter as T  # noqa: E402

ROWS = S.load_rows()
V1 = A.V1_META["column"]


@pytest.fixture(autouse=True)
def no_solve_needs_permission_here(monkeypatch):
    """stand-in solvers and rows with no form; the permission has tests/test_b1d_guard.py."""
    monkeypatch.setattr(RR, "require_permission", lambda *a: None)
GOLDEN_ANSWERS = "88deade906d8d6acbe7cb79f3ff5b89ba29328a866d61ac81af08c7a208deb55"
invented_checkouts = T.invented_checkouts                    # autouse: the invented roots are not git checkouts
GOLDEN_RECORDS = "aa3599038aa1842414921df164a3b7e12b7aa670f5df89928f7ec3c564494b98"


# ------------------------------------------------------------------------------------- the reference models are unchanged

def without_record_hashes(answers):
    """the answers file's bytes without the record and tool hashes its provenance now carries."""
    doc = json.loads(answers.read_text())
    for a in doc["answers"]:
        a["provenance"]["script"] = a["provenance"]["script"].split(" record sha256:")[0]
    for column in doc["columns"].values():         # since the hash: the judge's choice of manufactured logs
        for checks in column.get("section8", {}).values():
            log = checks["manufactured"]["log"]
            if log and "solver_free" in log:
                checks["manufactured"]["log"] = ", ".join(f"validation/turbmom_b1d_solver_free_{k}.log"
                                                          for k in ("mms", "mms_limiters", "mms2"))
    return (json.dumps(doc, indent=1, allow_nan=False) + "\n").encode()


@pytest.fixture
def first_edition(monkeypatch):
    """the golden bytes were taken on the first edition of the rows (119), kept in b1d/edition1."""
    files = (S.B1D / "edition1" / "rows.json", S.B1D / "edition1" / "rows_f7_f5t.json")
    rows = S.load_rows(files)
    monkeypatch.setattr(S, "ROW_FILES", files)
    monkeypatch.setattr(S.load_rows, "__defaults__", (files,))
    monkeypatch.setattr(T, "ROWS", rows)
    monkeypatch.setattr(T, "SCORED", [r for r, row in rows.items() if row["scored"]])


def test_reference_answers_are_byte_identical(tmp_path, first_edition):
    root, out = T.make(tmp_path, models=("sa", "kw", "sst"))
    code, ans = T.run(tmp_path, root, out, ("sa", "kw", "sst"))
    assert code == 0
    assert hashlib.sha256(without_record_hashes(ans)).hexdigest() == GOLDEN_ANSWERS


def stub_records(runner, tmp_path, monkeypatch):
    """the runner's own wall and free parts on stand-in solvers: the bytes of the records it writes."""
    for solver, files in A.SOURCES.items():
        for rel in files:
            (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
            (tmp_path / rel).write_text("# invented\n")
    wall = [r for r in ROWS.values() if r["flow"] == "channel"][:1]
    fake_map = SimpleNamespace(cases=lambda path: [({"flow": "channel"}, wall)] if path == S.ROW_FILES[0] else [],
                               run_case=lambda case, group, model, beside=None: {
                                   wall[0]["row_id"]: {"main": {"starts": [1, 2]}}})
    monkeypatch.setattr(runner, "missing_labels", lambda row, record: "")   # its own tests: test_b1d_adapter.py
    monkeypatch.setattr(runner, "committed", lambda root, rel: hashlib.sha256((Path(root) / rel).read_bytes())
                        .hexdigest())
    monkeypatch.setattr(runner, "plan", lambda rows, root: [(s, 0, [wall[0]["row_id"]]) for s in ("wall",)])
    monkeypatch.setattr(runner, "part_rows", lambda args, solver, *a: [solver])     # two parts, two sets of rows
    monkeypatch.setattr(runner, "unfinished_starts", lambda record: [])
    monkeypatch.setattr(runner, "refuse_faults", lambda record: None)
    monkeypatch.setattr(runner, "load", lambda root, name: fake_map)
    monkeypatch.setattr(runner, "free_start", lambda *a, **k: ({"x": 1.5}, None, None, None))
    monkeypatch.setattr(runner.subprocess, "run",
                        lambda *a, **k: SimpleNamespace(stdout="0" * 40 + "\n", returncode=0))
    (tmp_path / "list.jsonl").touch()
    args = SimpleNamespace(wall_root=str(tmp_path), free_root=str(tmp_path), out=str(tmp_path / "o"),
                           ledger=str(tmp_path / "list.jsonl"))
    data = b""
    for solver in ("wall", "free"):
        runner.run_part(args, solver, "sa", 0)
        record = json.loads(runner.part_path(args.out, "sa", solver, 0).read_text())
        del record["run"], record["provenance"]["tool_sha256"]          # when and by what: added since the hash
        data += (json.dumps(record, indent=1, sort_keys=True, allow_nan=False) + "\n").encode()
    return data


def test_reference_records_are_byte_identical(tmp_path, monkeypatch):
    assert hashlib.sha256(stub_records(RR, tmp_path, monkeypatch)).hexdigest() == GOLDEN_RECORDS


# --------------------------------------------------------------------------------------------------------------- version 1

def v1_records(tmp_path, extra=None):
    """invented records for every row version 1 answers: the centre where it has a form, "cannot run" on F5."""
    out = tmp_path / "records"
    out.mkdir()
    prov = dict(commit="0" * 40, script="invented",
                source_sha256={f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in A.V1_SOURCES},
                tool_sha256={f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in A.TOOLS})
    ids = [i for i, r in ROWS.items() if r["flow"] not in A.V1_HELD_BACK] + list(extra or [])
    for n, rid in enumerate(ids):
        row = ROWS[rid]
        rec = T.record_row(rid)
        if row["family"] == "F5":
            rec["solves"] = {name: {"starts": [dict(start=k, iteration_converged=False, cannot_run=S.NO_FORM)
                                               for k in (1, 2)]} for name in S.solve_names(row)}
        elif row["family"] != "F7":
            rec["newton_correction"] = {name: 1e-12 for name in rec["solves"]}
        doc = dict(format=A.RECORD_FORMAT, model=A.V1, solver="free" if row["family"] == "F7" else "wall",
                   provenance=prov, rows={rid: rec}, run=T.RUN)
        (out / f"v1_{n:03d}.json").write_text(json.dumps(doc))
    return out


def adapt(tmp_path, out):
    """invented records, so without the committed rulings: those are about version 1's real records, by hash."""
    ans, rulings = tmp_path / "answers.json", tmp_path / "rulings.json"
    rulings.write_text(json.dumps(dict(rulings=[])))
    return A.main(["--records", str(out), "--model", "v1", "--rulings", str(rulings), "-o", str(ans)]), ans


def test_version_1_reaches_the_frozen_scorer(tmp_path, capsys):
    code, ans = adapt(tmp_path, v1_records(tmp_path))
    assert code == 0
    doc = json.loads(ans.read_text())
    result = S.build(doc, ROWS)
    status = {r["row_id"]: r["status"] for r in result["rows"][V1]["rows"]}
    by = lambda s: {ROWS[i]["family"] for i, x in status.items() if x == s}
    assert by("not run") == {"F4"} and by("cannot run") == {"F5"}
    assert sum(x == "not run" for x in status.values()) == 2 and sum(x == "cannot run" for x in status.values()) == 13
    assert sum(x == "pass" for x in status.values()) == 117 - 15             # second edition: 117 scored
    assert result["left_out"] == ["F4"]                       # the headline of the 117
    beside = (tmp_path / "answers.json.beside.md").read_text()
    assert "Calibration rows: 50" in beside and "final check not run" in beside and "upper branch" in beside
    assert ("Version 1: 102 of 115, final check not run; 13 of the 115 cannot run; 50 are calibration rows, "
            f"{102 - 50} passes outside them.") in beside
    assert "no reference column in this document" in beside


def test_passes_on_rows_a_reference_fails_are_listed(tmp_path):
    result = S.build(json.loads(adapt(tmp_path, v1_records(tmp_path))[1].read_text()), ROWS)
    bad, good = "channel.Ub.Re186", "channel.Ub.Re547"
    theirs = [dict(r, status="fail" if r["row_id"] == bad else "pass") for r in result["rows"][V1]["rows"]]
    result["rows"]["S-A"] = dict(rows=theirs)
    result["columns"]["S-A"] = dict(reference="S-A")
    text = A.beside_text(ROOT / A.V1_BESIDE, result)
    assert f"(S-A): 1: {bad}." in text and good not in text.split("reference model fails")[1].split("\n")[0]


def test_a_record_for_a_held_back_row_is_refused(tmp_path, capsys):
    out = v1_records(tmp_path, extra=["injection.Cf_blown"])
    code, ans = adapt(tmp_path, out)
    assert code == 2 and not ans.exists() and "held back" in capsys.readouterr().err


def test_a_version_1_wall_row_above_the_correction_limit_is_held(tmp_path, capsys):
    out = v1_records(tmp_path)
    rid = "channel.Ub.Re186"
    path = next(p for p in out.glob("*.json") if rid in json.loads(p.read_text())["rows"])
    doc = json.loads(path.read_text())
    doc["rows"][rid].update(newton_correction={"main": "inf"}, newton_shift={"main": "inf"})
    path.write_text(json.dumps(doc))
    code, ans = adapt(tmp_path, out)
    assert code == 0 and rid not in [a["row_id"] for a in json.loads(ans.read_text())["answers"]]
    beside = (tmp_path / "answers.json.beside.md").read_text()
    assert beside.startswith("HELD: 1 rows") and f"- {rid} [v1] held: main correction inf" in beside

    del doc["rows"][rid]["newton_correction"], doc["rows"][rid]["newton_shift"]
    path.write_text(json.dumps(doc))
    ans.unlink()
    assert adapt(tmp_path, out)[0] == 2 and "no newton_correction" in capsys.readouterr().err


def test_the_calibration_list_is_the_judged_one():
    cal = json.loads((ROOT / A.V1_BESIDE).read_text())["calibration_rows"]
    assert [len(v) for v in cal.values()] == [5, 6, 6, 6, 5, 10, 7, 5]
    ids = [i for v in cal.values() for i in v]
    assert len(set(ids)) == 50 and all(ROWS[i]["scored"] for i in ids)


def test_version_1_is_read_from_its_own_log():
    logs = A.read_v1_log(ROOT)
    flows = {r["flow"] for r in ROWS.values()}
    for flow in flows:
        sec = A.v1_section8(logs, flow)
        none = flow in ("injection_suction", "rough_wall", "rough_wall_transitional")
        assert {c["result"] for c in sec.values()} == ({"not done"} if none else {"pass"})
        assert (A.v1_second_code(logs, flow) is None) == none


def test_version_1_runner(tmp_path):
    rows = S.load_rows()
    parts = RR.v1_parts(rows)
    assert sum(len(ids) for _, _, ids in parts) == 119 and len(parts) == 90
    assert not any(rows[i]["flow"] in A.V1_HELD_BACK for _, _, ids in parts for i in ids)
    with pytest.raises(SystemExit, match="--run-rows"):
        RR.main(["start", "--v1", "--out", str(tmp_path)])
    assert not list(tmp_path.iterdir())


def test_version_1_record_of_a_flow_with_no_form(tmp_path, monkeypatch):
    """the one kind of version 1 part that solves nothing, through the real runner."""
    rows = S.load_rows()
    index = next(i for _, i, ids in RR.v1_parts(rows) if rows[ids[0]]["family"] == "F5")
    monkeypatch.setattr(RR, "committed", lambda root, rel: hashlib.sha256((Path(root) / rel).read_bytes())
                        .hexdigest())                        # the test does not ask for a committed tree
    (tmp_path / "runs.jsonl").touch()
    assert RR.main(["part", "--model", "v1", "--solver", "wall", "--index", str(index), "--out", str(tmp_path),
                    "--ledger", str(tmp_path / "runs.jsonl"), "--run-rows"]) == 0
    record = json.loads(RR.part_path(tmp_path, "v1", "wall", index).read_text())
    starts = next(iter(record["rows"].values()))["solves"]
    assert all(t["cannot_run"] == S.NO_FORM for s in starts.values() for t in s["starts"])
    assert set(record["provenance"]["source_sha256"]) == set(A.V1_SOURCES)


def test_finer_grid_labels_are_printed_beside_and_never_reach_the_answers(tmp_path, capsys):
    out = v1_records(tmp_path)
    path = sorted(out.glob("*.json"))[0]
    doc = json.loads(path.read_text())
    rid, row = next(iter(doc["rows"].items()))
    row["finer_grids"] = {"main": [dict(start=1, grids=[200, 400, 800], values=[1.0, 1.0, None],
                                        labels=["finer grid failed"])]}
    row["gap_mean"] = 2.5
    path.write_text(json.dumps(doc))
    code, ans = adapt(tmp_path, out)
    assert code == 0
    assert "finer" not in ans.read_text() and "gap_mean" not in ans.read_text()
    beside = (tmp_path / "answers.json.beside.md").read_text()
    assert f"{rid} [v1] main start 1: 200 1, 400 1, 800 failed  LABEL: finer grid failed" in beside
    assert "plain gap mean as u_b (not scored): 2.5" in beside


def test_reference_models_with_finer_grids_print_beside_and_need_no_version_1(tmp_path, capsys):
    """N1 of the difference check: a reference-only document must be written when its records carry these fields."""
    (tmp_path / "plain").mkdir()
    plain_root, plain = T.make(tmp_path / "plain", models=("sa",))
    assert T.run(tmp_path / "plain", plain_root, plain)[0] == 0
    root, out = T.make(tmp_path, models=("sa",))
    path = sorted(out.glob("*.json"))[0]
    doc = json.loads(path.read_text())
    rid, row = next(iter(doc["rows"].items()))
    row["finer_grids"] = {"main": [dict(start=1, grids=[200, 400], values=[1.0, 1.5], labels=["moved"],
                                        failures=["400 intervals: invented"]),
                                   dict(start=2, grids=[200, 400], values=[1.0, 1.0], labels=[])]}
    row["gap_mean"] = 2.5
    path.write_text(json.dumps(doc))
    code, ans = T.run(tmp_path, root, out)
    assert code == 0
    assert without_record_hashes(ans) == without_record_hashes(tmp_path / "plain" / "answers.json")
    beside = (tmp_path / "answers.json.beside.md").read_text()
    assert f"{rid} [sa] main start 1: 200 1, 400 1.5  LABEL: moved" in beside
    assert "failed: 400 intervals: invented" in beside and "(not scored): 2.5" in beside
    assert "version 1" not in beside
    assert "LABEL" not in (tmp_path / "plain" / "answers.json.beside.md").read_text()


# ---------------------------------------------------------------------------- every planned row gets a record (2026-12-22)

def test_every_planned_row_gets_a_record_and_its_own_start(monkeypatch):
    """rows that differ only in an input the rule does not hold (rotation) are one case: each still gets its record.  A
    part whose rows ask for each quantity once is solved exactly as planned."""
    import b1d_v1_rows as V1R
    calls = []

    def stand_in(case, quantities, limits, beside=None, **kw):
        assert len(set(quantities)) == len(quantities)
        calls.append(case)
        for q in quantities:
            beside[q] = dict(finer_grids=[], failed_checks=[], newton_correction=[], newton_shift=[])
        return {q: "solved" for q in quantities}

    monkeypatch.setattr(V1R.V, "records", stand_in)
    several = 0
    for case, ids in V1R.plan(ROWS):
        calls.clear()
        got = V1R.solve_part(case, ids, ROWS)
        assert list(got) == ids and all(r["solves"] for r in got.values())
        if case is None:
            continue
        assert calls[0] == case                                       # the planned start, as before
        several += len(calls) > 1
        assert all({k: v for k, v in c.items() if k != "utau"} == {k: v for k, v in case.items() if k != "utau"} for c in calls)
        if len(calls) > 1:
            assert ROWS[ids[0]]["flow"] == "rotating_channel" and len({c["utau"] for c in calls}) == len(calls) == 3
    assert several == 2
