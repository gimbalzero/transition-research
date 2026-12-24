"""tools/b1d_launch_v1_free.py: its list, its refusals, the join and the checks.  Records are invented; the only flows
solved are off-row cases.  No benchmark row is solved."""
import hashlib
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tests"), str(ROOT / "src")]
import b1d_adapter as A  # noqa: E402
import b1d_launch_v1_free as L  # noqa: E402
import b1d_score as S  # noqa: E402
import test_b1d_adapter as T  # noqa: E402

ROWS = S.load_rows()
FREE = [r for r, row in ROWS.items() if row["family"] == "F7"]
CASES = json.loads((ROOT / "reports/turbmom_ops/b1d/v1_cases.json").read_text())["cases"]
WALL = (L.RUN3 / "answers.json").read_text(encoding="utf-8")
invented_checkouts = T.invented_checkouts                    # autouse: "the file at a commit" is the file there


def test_the_list_is_the_free_parts_and_nothing_else():
    parts, ids, rows = L.listing()
    assert len(parts) == 7 and set(ids) == set(FREE) and all(s == "free" and m == "v1" for m, s, _ in parts)
    assert sum(rows[i]["scored"] for i in ids) == 5
    assert not any(rows[i]["flow"] in A.V1_HELD_BACK for i in ids)
    every = L.ALL_PARTS(L.runner_args(".", 4))
    assert [p for p in every if p not in parts] and all(p[1] == "wall" for p in every if p not in parts)


def test_the_solver_files_are_those_of_run_3(monkeypatch):
    L.same_as_run3()
    monkeypatch.setattr(A, "sha256_of", lambda p: "0" * 64)
    with pytest.raises(SystemExit, match="run 3"):
        L.same_as_run3()


def fake_verdicts(columns, rids, status="pass"):
    return {c: {r: status for r in rids} for c in columns}


def test_start_and_shard_wait_for_three_judged_models(monkeypatch, tmp_path):
    scored = [r for r in FREE if ROWS[r]["scored"]]
    audit = ROOT / "reports/turbmom_ops/judge/b1d_run3_audit.md"
    doc = ROOT / "reports/turbmom_ops/b1d/run1/answers.json"          # a committed file; its content is stood in for
    have = {}
    monkeypatch.setattr(L, "standard_verdicts", lambda docs, rows: have)
    have.update(fake_verdicts(L.OTHERS[:2], scored))
    with pytest.raises(SystemExit, match="5 verdicts are not given"):
        L.published_first([doc], audit, ROWS)
    have.update(fake_verdicts(L.OTHERS, scored))
    L.published_first([doc], audit, ROWS)
    for paths, report in ((None, audit), ([doc], None)):
        with pytest.raises(SystemExit, match="in and judged"):
            L.published_first(paths, report, ROWS)
    with pytest.raises(SystemExit, match="not a report of the judge"):
        L.published_first([doc], doc, ROWS)
    loose = tmp_path / "loose.json"
    loose.write_text(doc.read_text())
    with pytest.raises(SystemExit, match="not a committed file"):
        L.published_first([loose], audit, ROWS)
    with pytest.raises(SystemExit, match="not a committed file"):
        L.published_first([doc], tmp_path / "no_audit.md", ROWS)
    for command in (["start"], ["shard", "--shard", "1/4"]):
        with pytest.raises(SystemExit, match="in and judged"):
            L.main([*command, "--out", str(tmp_path / "run"), "--run-rows"])
        with pytest.raises(SystemExit, match="--run-rows"):
            L.main([*command, "--out", str(tmp_path / "run")])
    assert not (tmp_path / "run").exists()


def test_not_run_is_no_verdict():
    """the published wall answers: rows they do not hold read "not run" and give no verdict."""
    doc = json.loads((ROOT / "reports/turbmom_ops/b1d/run1/answers.json").read_text())
    got = L.standard_verdicts([doc], ROWS)
    assert set(got) == set(L.OTHERS[:2])
    assert not any(r.startswith("free_shear.") for v in got.values() for r in v)


def run_dir(tmp_path, diff=1e-5, failed=(), extra=None):
    """invented free-shear records and their invented check."""
    run = tmp_path / "run"
    (run / "records").mkdir(parents=True)
    prov = dict(commit="0" * 40, script="invented",
                source_sha256={f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in A.V1_SOURCES},
                tool_sha256={f: hashlib.sha256((ROOT / f).read_bytes()).hexdigest() for f in A.TOOLS})
    report = {}
    for n, rid in enumerate(FREE + list(extra or [])):
        doc = dict(format=A.RECORD_FORMAT, model=A.V1, solver="free" if ROWS[rid]["family"] == "F7" else "wall",
                   provenance=prov, rows={rid: T.record_row(rid)}, run=T.RUN)
        path = run / "records" / f"v1_free_{n:03d}.json"
        path.write_text(json.dumps(doc))
        states = [dict(node=0.0, continuous=1e-5, signs=dict(min_length=1e-3, min_Sw=0.0),
                       cut=dict(steps=0, residual=0.0, at_f=0.0, last_steps=1, last_at_f=1e-4, last_removed=1e-2))] * 3
        report[rid] = dict(record_sha256=A.sha256_of(path), second_code=dict(rel_difference=diff, failed=None),
                           starts=[dict(start=k, states=states, failed=list(failed)) for k in (1, 2)])
    (run / "free_check.json").write_text(json.dumps(report))
    return run


@pytest.fixture
def free_verdicts(monkeypatch):
    """the standard models' free-shear verdicts, invented (every row a fail), beside the real published wall ones."""
    real = L.standard_verdicts

    def with_free(docs, rows):
        out = real(docs, rows)
        for column in out:
            out[column].update({r: "fail" for r in FREE if rows[r]["scored"]})
        return out

    monkeypatch.setattr(L, "standard_verdicts", with_free)


def others_docs():
    return [str(ROOT / "reports/turbmom_ops/b1d" / run / "answers.json") for run in ("run1", "run2")]


def test_the_join_keeps_the_wall_answers_byte_for_byte(tmp_path, free_verdicts):
    run = run_dir(tmp_path)
    out = tmp_path / "joined"
    before = hashlib.sha256((L.RUN3 / "answers.json").read_bytes()).hexdigest()
    assert L.main(["join", str(run), "--others", *others_docs(), "-o", str(out)]) == 0
    text = (out / "answers.json").read_text(encoding="utf-8")
    assert text.startswith(WALL[:WALL.rindex("\n ]")])
    assert hashlib.sha256((L.RUN3 / "answers.json").read_bytes()).hexdigest() == before
    doc = json.loads(text)
    assert doc["answers"][:112] == json.loads(WALL)["answers"]
    assert sorted(a["row_id"] for a in doc["answers"][112:]) == sorted(FREE)
    page = (out / "page.md").read_text(encoding="utf-8")
    (_, mine), = L.verdicts(doc, ROWS)[1].items()
    passed = sum(mine.get(r) == "pass" for r, row in ROWS.items()
                 if row["scored"] and row["flow"] not in A.V1_HELD_BACK)
    assert f"**{passed} of 115 rows passed, final check (2 injection/suction rows) not run.**" in page
    calibration = [x for x in page.splitlines() if x.startswith("| Its own calibration rows |")][0]
    others = [x for x in page.splitlines() if x.startswith("| All other rows |")][0]
    assert calibration.endswith("of 50 |") and others.endswith("of 65 |")
    assert "no evidence for the rule" in page and "upper branch" in page and "uniqueness" in page
    assert "principle-c1 (version 1)" in page and "Free shear" in page
    first = [x for x in page.splitlines() if x.startswith("| First edition of the limits")][0]
    assert first.endswith("of 117 |")
    assert "without a published verdict" not in page and "all rows run" in page
    again = hashlib.sha256((out / "page.md").read_bytes()).hexdigest()
    assert L.main(["join", str(run), "--others", *others_docs(), "-o", str(out)]) == 2
    assert hashlib.sha256((out / "page.md").read_bytes()).hexdigest() == again


@pytest.mark.parametrize("others", [[], ["run1"], ["run2"], ["run1", "run2"]])
def test_the_join_needs_all_three_models_on_every_row_compared(tmp_path, capsys, others):
    run = run_dir(tmp_path)                            # run1 + run2 hold no free-shear verdict at all
    paths = [str(ROOT / "reports/turbmom_ops/b1d" / x / "answers.json") for x in others]
    assert L.main(["join", str(run), *(["--others", *paths] if paths else []), "-o", str(tmp_path / "j")]) == 2
    assert "verdicts of the standard models are missing" in capsys.readouterr().err
    assert not (tmp_path / "j").exists()


def spoil(run, rid, **second):
    path = run / "free_check.json"
    report = json.loads(path.read_text())
    if second:
        report[rid]["second_code"] = second
    else:
        del report[rid]["second_code"]
    path.write_text(json.dumps(report))              # NaN is written as NaN, and read back


def check_incomplete(tmp_path, run, rid):
    assert L.main(["join", str(run), "--others", *others_docs(), "-o", str(tmp_path / "j")]) == 0
    doc = json.loads((tmp_path / "j" / "answers.json").read_text())
    page = (tmp_path / "j" / "page.md").read_text()
    gone = {r for r in FREE if ROWS[r]["flow"] == ROWS[rid]["flow"]}
    assert not {a["row_id"] for a in doc["answers"]} & gone
    assert {a["row_id"] for a in doc["answers"][112:]} == set(FREE) - gone
    head = page.split("\n---\n")[0]
    if not any(ROWS[r]["scored"] for r in gone):                 # the round wake: listed, F7 stays complete
        assert "all scored rows run" in head and "of 115" in head and "not run: not verified" in head
        return
    assert "incomplete: F7 not fully run" in head and "not run: not verified" in head and rid.split(".")[-1] in head
    assert "of 115" not in page and "all rows run" not in page and "| Free-shear rows |" not in page
    wall = json.loads(WALL)
    (_, mine), = L.verdicts(wall, ROWS)[1].items()
    passed = sum(mine.get(r) == "pass" for r, row in ROWS.items()
                 if row["scored"] and row["family"] != "F7" and row["flow"] not in A.V1_HELD_BACK)
    assert f"Wall rows, as published: {passed} of 110 passed" in head
    (_, after), = L.verdicts(doc, ROWS)[1].items()
    assert all(after.get(r, "not run") == "not run" for r in gone)


@pytest.mark.parametrize("rid", FREE)
def test_a_nan_from_the_second_code_takes_the_whole_flow_out(tmp_path, free_verdicts, rid):
    run = run_dir(tmp_path)
    spoil(run, rid, rel_difference=float("nan"), failed=None)
    check_incomplete(tmp_path, run, rid)


@pytest.mark.parametrize("second", [dict(rel_difference=2e-3, failed=None),
                                    dict(rel_difference=None, failed="RuntimeError"), dict(), ])
def test_a_jet_the_second_code_does_not_confirm_is_not_run(tmp_path, free_verdicts, second):
    rid = "free_shear.S.plane_jet"
    run = run_dir(tmp_path)
    spoil(run, rid, **second)
    check_incomplete(tmp_path, run, rid)


def test_one_mixing_row_takes_the_other_two_with_it(tmp_path, free_verdicts):
    rid = "free_shear.S.mixing_r09"                              # a reported row is enough
    run = run_dir(tmp_path)
    spoil(run, rid, rel_difference=float("inf"), failed=None)
    check_incomplete(tmp_path, run, rid)
    assert sum(ROWS[r]["flow"] == "mixing_layer" for r in FREE) == 3


@pytest.mark.parametrize("out, why", [(float("nan"), "not finite"), (float("inf"), "not finite")])
def test_the_second_code_returns_no_non_finite_difference(monkeypatch, out, why):
    import turbmom_b1d_v1_second as second
    monkeypatch.setattr(second, "jet", lambda *a: dict(S=out))
    diff, text = L.second_code("plane_jet", None, 0.1)
    assert diff is None and why in text


def sealed_run(monkeypatch, tmp_path, second="1" * 64):
    """an invented checked run and a stand-in second code of hash `second`."""
    run = run_dir(tmp_path, diff=2e-3)
    parts = {f"v1_free_{n:03d}.json": rid for n, rid in enumerate(FREE)}
    monkeypatch.setattr(L.R, "require_permission", lambda *a: None)
    monkeypatch.setattr(L.R, "part_path", lambda out, m, s, i: run / "records" / list(parts)[i - 83])
    monkeypatch.setattr(L, "committed_file", lambda path: Path(path))
    monkeypatch.setattr(L, "second_code", lambda flow, r, v: (1e-5, None))
    monkeypatch.setattr(L, "solve_state", lambda *a, **k: pytest.fail("the first code was run"))
    real = A.sha256_of
    now = [second]
    monkeypatch.setattr(A, "sha256_of", lambda p: now[0] if str(p).endswith(L.SECOND_CODE) else real(p))
    monkeypatch.setattr(A, "at_commit", lambda root, commit, rel: "0" * 64)          # the code of the launch
    return run, now


def test_compare_runs_the_second_code_alone_and_leaves_its_record(monkeypatch, tmp_path):
    run, now = sealed_run(monkeypatch, tmp_path)
    original = (run / "free_check.json").read_bytes()
    judge = ROOT / "reports" / "turbmom_ops" / "judge"
    assert L.compare(run, judge / "one.md") == 0
    assert all(L.agreement(json.loads((run / "free_check.json").read_text())[r])[0] for r in FREE)
    assert (run / "free_check.first.json").read_bytes() == original
    line, = [json.loads(x) for x in (run / "compare.jsonl").read_text().splitlines()]
    assert line["second_code_sha256"] == "1" * 64 and line["audit"] == "one.md" and line["commit"] and line["time"]
    assert line["first_check_sha256"] == hashlib.sha256(original).hexdigest()
    for audit in ("one.md", "two.md"):                                     # same code, whatever the report
        with pytest.raises(SystemExit, match="has had its comparison"):
            L.compare(run, judge / audit)
    now[0] = "2" * 64
    with pytest.raises(SystemExit, match="has had its comparison"):        # same report, other code
        L.compare(run, judge / "one.md")
    assert L.compare(run, judge / "two.md") == 0
    assert len((run / "compare.jsonl").read_text().splitlines()) == 2
    assert (run / "free_check.first.json").read_bytes() == original
    (run / "free_check.first.json").write_text("{}")
    now[0] = "3" * 64
    with pytest.raises(SystemExit, match="not the file"):
        L.compare(run, judge / "three.md")


def test_compare_needs_a_judged_correction(monkeypatch, tmp_path):
    run, now = sealed_run(monkeypatch, tmp_path, second="0" * 64)
    judge = ROOT / "reports" / "turbmom_ops" / "judge"
    with pytest.raises(SystemExit, match="give --audit"):
        L.compare(run, None)
    with pytest.raises(SystemExit, match="not a report of the judge"):
        L.compare(run, ROOT / "README.md")
    with pytest.raises(SystemExit, match="no correction"):
        L.compare(run, judge / "one.md")
    assert not (run / "compare.jsonl").exists() and not (run / "free_check.first.json").exists()


def test_the_limit_and_grid_of_the_comparison_are_fixed():
    assert (L.SECOND, L.N_SECOND) == (1e-3, 800)
    for option in ("--second", "--limit", "--intervals"):
        with pytest.raises(SystemExit):
            L.main(["compare", "--out", "x", "--run-rows", option, "1"])


def test_the_page_has_a_place_for_the_audit_and_its_verdict():
    text = (ROOT / "reports/turbmom_ops/b1d/launch_v1_free.md").read_text(encoding="utf-8")
    if "(fill in at launch)" in text:                             # before the launch: both places are there
        assert "Audit file (fill in at launch):" in text and "Its verdict (fill in at launch):" in text
        return
    name = re.search(r"^- \[x\] Audit file: `(reports/turbmom_ops/judge/[\w.]+\.md)`", text, re.M).group(1)
    assert "AUDIT" in (ROOT / name).read_text(encoding="utf-8").split("\n")[0]      # after it: a real audit, and its verdict
    assert re.search(r"^- \[x\] Its verdict: \*\*upheld", text, re.M)


@pytest.mark.parametrize("fault, message", [("check", "failed its check"), ("record", "not about these records"),
                                            ("missing", "not exactly the free-shear rows"),
                                            ("wall", "not exactly the free-shear rows"), ("run3", "never edited")])
def test_the_join_refuses(tmp_path, capsys, fault, message):
    run = run_dir(tmp_path, failed=["invented"] if fault == "check" else (),
                  extra=["channel.Ub.Re186"] if fault == "wall" else None)
    out = L.RUN3 if fault == "run3" else tmp_path / "j"
    if fault == "record":
        path = sorted((run / "records").glob("*.json"))[0]
        path.write_text(path.read_text() + " ")
    if fault == "missing":
        sorted((run / "records").glob("*.json"))[0].unlink()
    assert L.main(["join", str(run), "-o", str(out)]) == 2
    assert message in capsys.readouterr().err
    assert not (tmp_path / "j").exists()


@pytest.mark.parametrize("name", ["plane_jet_src", "round_jet_src", "round_wake_src", "mixing_r03"])
def test_states_of_off_row_cases_satisfy_the_unclipped_equations(name):
    case = CASES[name]
    flow = "mixing_layer" if name.startswith("mixing") else case["flow"]
    for n in (200, 400):
        value, res = L.solve_state(flow, case.get("r"), n, 1, 1e-8, case.get("source_amplitude", 0.0))
        assert value == (L.V.mixing(case["r"], n)[0] if flow == "mixing_layer"
                         else L.V.jet(flow, n, 1, 1e-8, 1.0, case["source_amplitude"])[0])
        assert L.passes(res, 1e-8) == [] and res["continuous"] < L.CONTINUOUS


@pytest.mark.parametrize("name", ["plane_jet_src", "mixing_r03"])
def test_the_check_sees_a_wrong_state(monkeypatch, name):
    case = CASES[name]
    if name.startswith("mixing"):
        real = L.V.mixing_shoot

        def off(r, lo, hi, a, b, Fa, n, **kw):              # the state returned is not a solution: F(a) moved
            return real(r, lo, hi, a, b, Fa * 1.001, n, **kw)

        value = L.V.mixing(case["r"], 200)[0]
        args = []
        monkeypatch.setattr(L.V, "mixing_shoot", lambda r, lo, hi, a, b, Fa, n, **kw:
                            args.append((a, b, Fa, n, lo, hi)) or real(r, lo, hi, a, b, Fa, n, **kw))
        assert L.V.mixing(case["r"], 200)[0] == value
        a, b, Fa, n, lo, hi = args[-1]
        monkeypatch.setattr(L.V, "mixing_shoot", off)
        res = L.mixing_nodes(case["r"], (a, b, Fa, n), lo, hi)
    else:
        S_, _, _, _, xe = L.V.jet(case["flow"], 200, amp=case["source_amplitude"])
        res = L.jet_nodes(case["flow"], S_ * 1.001, xe, 100, case["source_amplitude"])
    assert L.passes(res, 1e-8)


def test_the_shards_hold_the_free_parts_once_each(monkeypatch):
    monkeypatch.setattr(L.R, "all_parts", L.free_parts)          # what `shard` does
    got = [p for k in (1, 2, 3, 4) for p in L.R.shard_parts(L.runner_args(".", 4), k, 4)]
    assert sorted(got) == sorted(L.listing()[0])


def test_check_prints_residuals_and_no_value(monkeypatch, tmp_path, capsys):
    """the check's own bookkeeping on invented records and a stand-in state; nothing is solved."""
    run = run_dir(tmp_path)
    parts = {f"v1_free_{n:03d}.json": rid for n, rid in enumerate(FREE)}
    monkeypatch.setattr(L.R, "require_permission", lambda *a: None)
    monkeypatch.setattr(L.R, "part_path", lambda out, m, s, i: run / "records" / list(parts)[i - 83])
    value = {rid: T.record_row(rid)["solves"]["main"]["starts"][0]["values"] for rid in FREE}
    good = dict(node=0.0, front=-1.0, continuous=1e-6, half=0.0, edge=0.0, signs=dict(min_length=1.0),
                cut=dict(steps=0, residual=0.0, at_f=0.0, last_steps=0, last_at_f=0.0, last_removed=0.0))
    state = []

    def stub(flow, r, n, start, tol, amp=0.0):
        rec = state[-1]
        return (rec["value_tight"] if tol == rec["tol_tight"] else rec["values"][rec["grids"].index(n)]), dict(good)

    real = L.check_start
    monkeypatch.setattr(L, "check_start", lambda flow, r, rec, k: state.append(rec) or real(flow, r, rec, k))
    monkeypatch.setattr(L, "solve_state", stub)
    monkeypatch.setattr(L, "second_code", lambda flow, r, v: (1e-6, None))
    monkeypatch.setattr(L, "passes", lambda res, tol: [])
    assert L.check(run) == 0
    out = capsys.readouterr().out + (run / "free_check.json").read_text()
    assert out.count("PASS") == 7 and not any(format(v, ".6g") in out for vs in value.values() for v in vs)
    monkeypatch.setattr(L, "solve_state", lambda *a, **k: (-1.0, dict(good)))        # another state than recorded
    assert L.check(run) == 1 and "value differs" in capsys.readouterr().out


def test_start_launches_only_the_free_launcher(monkeypatch, tmp_path):
    calls = []
    monkeypatch.setattr(L.R, "require_permission", lambda *a: None)
    monkeypatch.setattr(L.R, "all_parts", L.ALL_PARTS)           # put back after `start` changes it
    monkeypatch.setattr(L.subprocess, "run", lambda cmd, **kw: calls.append(cmd))
    monkeypatch.setattr(L, "same_as_run3", lambda: None)
    seen = []
    monkeypatch.setattr(L, "published_first", lambda paths, audit, rows: seen.append((paths, audit)))
    assert L.main(["start", "--out", str(tmp_path / "run"), "--after", "a.json", "--audit", "r.md", "--run-rows"]) == 0
    assert len(calls) == 4
    for k, cmd in enumerate(calls, 1):
        rest = cmd[cmd.index("--") + 1:]
        assert rest[1].endswith("b1d_launch_v1_free.py") and rest[2:5] == ["shard", "--shard", f"{k}/4"]
        assert "--after" in rest and "--audit" in rest


@pytest.mark.parametrize("name", ["plane_jet_src", "round_jet_src", "plane_wake_src", "round_wake_src"])
def test_the_last_step_of_a_jet_is_counted_and_must_start_beyond_the_1_percent_point(name):
    case = CASES[name]
    _, res = L.solve_state(case["flow"], None, 200, 1, 1e-8, case["source_amplitude"])
    cut = res["cut"]
    assert cut["last_steps"] == 1 and 0 < cut["last_at_f"] < 0.01 and cut["last_removed"] >= 0
    assert set(res["signs"]) == {"min_length", "min_Sw"}
    bad = L.passes(dict(res, cut=dict(cut, last_at_f=0.02)), 1e-8)
    assert bad == ["the last step, set to zero, starts before the 1 % point"]


def test_the_sign_sentence_follows_the_checked_numbers():
    state = lambda **signs: {"r": dict(starts=[dict(states=[dict(signs=signs)])])}
    assert "not negative" in L.sign_line(state(min_length=1e-3, min_stress_root=0.0))
    assert "FAILS" in L.sign_line(state(min_length=1e-3, min_stress_root=-1e-3))
    assert "FAILS" in L.sign_line(state(min_length=0.0, min_Sw=0.0))
    assert L.sign_line({"r": dict(starts=[dict(states=[])])}) == "No state was checked."


def without_a_value(run, rid, kind):
    """rewrite one invented record so that the first code gives the row no value; keep the check about that record."""
    path = next(p for p in sorted((run / "records").glob("*.json")) if rid in json.loads(p.read_text())["rows"])
    doc = json.loads(path.read_text())
    starts = doc["rows"][rid]["solves"]["main"]["starts"]
    if kind == "unconverged":
        keep = {k: v for k, v in starts[0].items() if k.startswith("ambient")}
        starts[:] = [dict(keep, start=k, iteration_converged=False, grid=25600, attempts=["invented"]) for k in (1, 2)]
    else:                                                        # two starts, two answers
        for key in ("values", "domain_sequence", "ambient_sequence"):
            starts[1][key] = [2 * v for v in starts[1][key]]
        starts[1]["value_tight"] *= 2
    path.write_text(json.dumps(doc))
    report = json.loads((run / "free_check.json").read_text())
    report[rid]["record_sha256"] = A.sha256_of(path)
    del report[rid]["second_code"]
    (run / "free_check.json").write_text(json.dumps(report))


@pytest.mark.parametrize("kind", ["unconverged", "not unique"])
@pytest.mark.parametrize("rid", ["free_shear.S.plane_jet", "free_shear.S.mixing_r0"])
def test_a_row_without_a_first_value_is_a_miss_and_stops_nothing(tmp_path, free_verdicts, rid, kind):
    """SPEC section 4: it fails; it is not "not run"."""
    run = run_dir(tmp_path)
    without_a_value(run, rid, kind)
    assert L.main(["join", str(run), "--others", *others_docs(), "-o", str(tmp_path / "j")]) == 0
    doc = json.loads((tmp_path / "j" / "answers.json").read_text())
    page = (tmp_path / "j" / "page.md").read_text()
    (_, mine), = L.verdicts(doc, ROWS)[1].items()
    assert mine[rid] == kind and sorted(a["row_id"] for a in doc["answers"][112:]) == sorted(FREE)
    assert "all rows run" in page and "not run: not verified" not in page and "of 115 rows passed" in page
    assert [x for x in page.splitlines() if x.startswith("| Free-shear rows |")][0] == "| Free-shear rows | " + \
        f"{sum(mine[r] == 'pass' for r in FREE if ROWS[r]['scored'])} of 5 |"

    other = "free_shear.S.mixing_r06" if "mixing" in rid else rid
    if other != rid:                                             # a disagreement on a row WITH a value still counts
        spoil(run, other, rel_difference=2e-3, failed=None)
        assert L.main(["join", str(run), "--others", *others_docs(), "-o", str(tmp_path / "k")]) == 0
        assert "incomplete: F7 not fully run" in (tmp_path / "k" / "page.md").read_text()


def marked(run, rid):
    """give one invented record finer grids and values that can be recognised: the row's own, a little moved."""
    path = next(p for p in sorted((run / "records").glob("*.json")) if rid in json.loads(p.read_text())["rows"])
    doc = json.loads(path.read_text())
    value = doc["rows"][rid]["solves"]["main"]["starts"][0]["values"][1] * 1.0000123456789
    for t in doc["rows"][rid]["solves"]["main"]["starts"]:
        t.update(values=[value, value], value_tight=value, domain_sequence=[value, value],
                 ambient_sequence=[value, value])
    doc["rows"][rid]["finer_grids"] = {"main": [dict(start=k, grids=[200, 400], values=[value, value], labels=[])
                                                for k in (1, 2)]}
    path.write_text(json.dumps(doc))
    report = json.loads((run / "free_check.json").read_text())
    report[rid]["record_sha256"] = A.sha256_of(path)
    (run / "free_check.json").write_text(json.dumps(report))
    return format(value, ".8g")


def test_an_incomplete_page_shows_no_value_of_a_flow_not_verified(tmp_path, free_verdicts):
    run = run_dir(tmp_path)
    shown = {rid: marked(run, rid) for rid in FREE}
    assert L.main(["join", str(run), "--others", *others_docs(), "-o", str(tmp_path / "full")]) == 0
    assert shown["free_shear.S.plane_jet"] in (tmp_path / "full" / "page.md").read_text()     # the control
    spoil(run, "free_shear.S.plane_jet", rel_difference=2e-3, failed=None)
    spoil(run, "free_shear.S.mixing_r06", rel_difference=2e-3, failed=None)
    out = tmp_path / "j"
    assert L.main(["join", str(run), "--others", *others_docs(), "-o", str(out)]) == 0
    assert sorted(x.name for x in out.iterdir()) == ["answers.json", "page.md"]                # there is no other file
    gone = [r for r in FREE if "mixing" in r or "plane_jet" in r]
    for text in ((out / "page.md").read_text(), (out / "answers.json").read_text()):
        for rid in gone:
            assert shown[rid][:9] not in text
    page = (out / "page.md").read_text()
    assert not any(line.startswith(f"- {r} [v1]") for r in gone for line in page.splitlines())
    assert shown["free_shear.S.round_jet"] in page                              # a verified flow is still printed


def test_a_row_without_a_value_in_a_flow_not_verified_keeps_its_status(tmp_path, free_verdicts):
    run = run_dir(tmp_path)
    without_a_value(run, "free_shear.S.mixing_r0", "unconverged")
    spoil(run, "free_shear.S.mixing_r06", rel_difference=2e-3, failed=None)
    assert L.main(["join", str(run), "--others", *others_docs(), "-o", str(tmp_path / "j")]) == 0
    page = (tmp_path / "j" / "page.md").read_text()
    line = next(x for x in page.splitlines() if x.startswith("- free_shear.S.mixing_r0:"))
    assert line.endswith("First code: unconverged, not scored") and "(not a miss)" not in page
    assert "First code" not in next(x for x in page.splitlines() if x.startswith("- free_shear.S.mixing_r06:"))
