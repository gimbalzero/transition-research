"""tools/b1d_adapter.py and tools/b1d_run_rows.py on invented records and invented logs.  The tests that need the
solvers run committed verification cases only (none is a benchmark row) and are skipped where the solvers are not
checked out: set B1D_WALL_ROOT and B1D_FREE_ROOT to run them before the solvers are merged."""
import copy
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "tests")]
import b1d_adapter as A  # noqa: E402
import b1d_run_rows as R  # noqa: E402
import b1d_score as S  # noqa: E402
from test_b1d_score import at, start  # noqa: E402

ROWS = S.load_rows()
SCORED = [r for r, row in ROWS.items() if row["scored"]]
F4 = ["injection.Cf_blown", "injection.Cf_suction"]
JET = "free_shear.S.plane_jet"
ANNULUS = "annulus_axial.Cf_i.alpha0.5"
WALL_ROOT = Path(os.environ.get("B1D_WALL_ROOT", ROOT))
FREE_ROOT = Path(os.environ.get("B1D_FREE_ROOT", ROOT))


# ------------------------------------------------------------------------------------------------------ invented input

def raw(k, rid, value, **kw):
    t = start(k, rid, value, **kw)
    del t["status"]
    return t


def record_row(rid, value=None, starts=None, **extra):
    row = ROWS[rid]
    value = at(rid) if value is None else value
    if S.solve_names(row) == ("main",):
        solves = {"main": {"starts": starts or [raw(k, rid, value) for k in (1, 2)]}}
    else:
        solves = {"smooth": {"starts": [raw(k, rid, 20.0 + value) for k in (1, 2)]},
                  "rough": {"starts": [raw(k, rid, 20.0) for k in (1, 2)]}}
    return dict(inputs=S.inputs_of(row), w=row["w"], value_centre=row["value_centre"], solves=solves, **extra)


def fake_root(path):
    """a checkout with invented sources and logs in the solvers' formats: every check passes."""
    models = ("sa", "kw", "sst")
    wall_cases = sorted({c for f, cases in A.LAMINAR_CASES.items() if f not in A.FREE_FLOWS for c in cases
                         if not c.startswith("rough_c") or c == "rough_channel"})
    free = [c for f in A.FREE_FLOWS for c in A.LAMINAR_CASES[f]]
    head = "invented"
    logs = {
        A.WALL_LOGS["laminar"]: [head] + [f"{c}  U  exact 1 computed 1 err 0.1 PASS" for c in wall_cases]
        + ["failed: 0"],
        A.WALL_LOGS["f5t"]: [head] + [f"{c}  lam  |dU|  0.0 PASS" for c in ("rough_centre", "rough_bulk")]
        + [f"rough_centre  {m}  first 1 second 1 diff 0.02 PASS" for m in models] + ["failed: 0"],
        A.WALL_LOGS["mms"]: [head] + [f"planar low     {m}  u  1 1 1 1  order  2.00 PASS" for m in models]
        + ["failed: 0"],
        A.WALL_LOGS["compare"]: [head, f"channel  sa  Ub_plus  first 1 second 1 diff 0.03 PASS"],
        A.FREE_LOGS["exact"]: [head] + [f"{c}  err  0.1 PASS" for c in free] + ["failed: 0"],
        A.FREE_LOGS["mms"]: [head] + [f"{c}  {m}  f  1 1 1 1  order  2.00 PASS" for c in free for m in models]
        + ["failed: 0"],
        A.FREE_LOGS["mms_limiters"]: [head, "plane_jet sa low  limiter fraction of domain []",
                                      "   f   err 1 1 1 1  order  2.00  PASS", "failed: 0", "SUPPLEMENT", "anything"],
        A.FREE_LOGS["mms2"]: [head, "A. information", "B. partial", "plane_jet  limiter fraction of domain [x]",
                              "   f   err 1 1 1 1  order  2.00  PASS", "failed: 0"],
        A.FREE_LOGS["compare"]: [head] + [f"{c}  {m}  j=3 start 1 diff  0.5 PASS" for c in
                                          ("plane_jet", "round_jet", "plane_wake", "round_wake", "mixing_0.3")
                                          for m in models]
        + ["compared and passed 15, compared and failed 0, not compared 0"]}
    for group in A.SWEEP_LOGS:
        flow = group.rsplit("_", 1)[0] if group.startswith("sink_") else group
        logs[f"validation/turbmom_b1d_sweep_{group}.log"] = [head] + [
            f"{flow}  0 {m}  main  start 1: first turbulent  second turbulent  diff  0.20 PASS" for m in models
        ] + ["solves passed 3, failed 0, second code not settled 0"]
    for rel, lines in logs.items():
        p = path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("\n".join(lines) + "\n")
    for files in A.SOURCES.values():
        for rel in files:
            (path / rel).parent.mkdir(parents=True, exist_ok=True)
            (path / rel).write_text("# invented\n")
    return path


def provenance(root, solver):
    return dict(commit="0" * 40, script="invented",
                source_sha256={f: hashlib.sha256((root / f).read_bytes()).hexdigest() for f in A.SOURCES[solver]})


def make(tmp_path, changes=None, models=("sa",), drop=()):
    """records for every scored row; `changes`: {row_id: record row}."""
    root = fake_root(tmp_path / "root")
    out = tmp_path / "records"
    out.mkdir(exist_ok=True)
    for model in models:
        for i, rid in enumerate(SCORED):
            if rid in drop:
                continue
            solver = "free" if ROWS[rid]["family"] == "F7" else "wall"
            rec = dict(format=A.RECORD_FORMAT, model=model, solver=solver, provenance=provenance(root, solver),
                       rows={rid: (changes or {}).get(rid) or record_row(rid)})
            (out / f"{model}_{i:03d}.json").write_text(json.dumps(rec))
    return root, out


def run(tmp_path, root, out, models=("sa",)):
    ans = tmp_path / "answers.json"
    code = A.main(["--records", str(out), "--model", *models, "--wall-root", str(root), "--free-root", str(root),
                   "-o", str(ans)])
    return code, ans


def adapted(tmp_path, changes=None, **kw):
    root, out = make(tmp_path, changes)
    code, ans = run(tmp_path, root, out, **kw)
    assert code == 0
    return S.build(S.read_answers(ans), ROWS)


def row_of(result, rid, column="S-A"):
    return next(r for r in result["rows"][column]["rows"] if r["row_id"] == rid)


def refused(tmp_path, root, out, why, capsys, models=("sa",)):
    code, ans = run(tmp_path, root, out, models)
    assert code == 2 and not ans.exists()
    assert why in capsys.readouterr().err


# ------------------------------------------------------------------------------------------------------------- answers

def test_all_rows_of_three_models_reach_the_scorer(tmp_path):
    root, out = make(tmp_path, models=("sa", "kw", "sst"))
    code, ans = run(tmp_path, root, out, ("sa", "kw", "sst"))
    assert code == 0
    doc = json.loads(ans.read_text())
    assert len(doc["answers"]) == 3 * 119 and list(doc["columns"]) == ["S-A", "k-omega 2006", "SST"]
    assert doc["columns"]["k-omega 2006"]["wilcox_rough_condition"] and not doc["columns"]["S-A"]["wilcox_rough_condition"]
    result = S.build(doc, ROWS)
    assert result["left_out"] == [] and result["reference_absent"] == []
    assert all(result["headline"]["with F7"]["columns"][c]["score"] == 1.0 for c in doc["columns"])
    a = next(a for a in doc["answers"] if a["row_id"] == F4[0])
    assert (a["single_code"], a["second_code"]) == (False, dict(max_rel_difference=pytest.approx(2e-4)))


def test_every_solver_status_is_carried(tmp_path):
    v, j = at(ANNULUS), at(JET)
    fine = dict(values=[0.9 * v, v], grids=[12800, 25600])
    moving = [j * (1 + 0.01 * i) for i in range(9)]
    failed = dict(start=2, iteration_converged=False, grid=25600, attempts=["invented failure"])
    changes = {
        ANNULUS: record_row(ANNULUS, starts=[raw(k, ANNULUS, v, **fine) for k in (1, 2)]),
        F4[0]: record_row(F4[0], starts=[raw(1, F4[0], at(F4[0])), failed]),
        F4[1]: record_row(F4[1], starts=[raw(1, F4[1], at(F4[1])), raw(2, F4[1], 1.01 * at(F4[1]))]),
        JET: record_row(JET, starts=[raw(k, JET, j, ambient_sequence=moving) for k in (1, 2)]),
        "channel.Ub.Re186": record_row("channel.Ub.Re186", starts=[
            raw(k, "channel.Ub.Re186", at("channel.Ub.Re186"), nut=0.5) for k in (1, 2)])}
    result = adapted(tmp_path, changes)
    got = {rid: row_of(result, rid)["status"] for rid in changes}
    assert got == {ANNULUS: "unconverged", F4[0]: "unconverged", F4[1]: "not unique", JET: "cannot run",
                   "channel.Ub.Re186": "laminar"}


def test_single_code_and_a_disagreeing_second_code_come_from_the_logs(tmp_path):
    root, out = make(tmp_path)
    sweep = root / "validation" / "turbmom_b1d_sweep_injection.log"
    sweep.write_text("x\ninjection  0 sa  main  start 1: first turbulent  second not settled  NOREF\n"
                     "solves passed 0, failed 0, second code not settled 1\n")
    other = root / "validation" / "turbmom_b1d_sweep_curved_channel.log"
    other.write_text("x\ncurved_channel  0 sa  main  start 1: first turbulent  second turbulent  diff  1.50 FAIL\n"
                     "solves passed 0, failed 1, second code not settled 0\n")
    code, ans = run(tmp_path, root, out)
    assert code == 0
    doc = json.loads(ans.read_text())
    blown = next(a for a in doc["answers"] if a["row_id"] == F4[0])
    assert blown["single_code"] and "second_code" not in blown
    result = S.build(doc, ROWS)
    curved = [r for r in result["rows"]["S-A"]["rows"] if r["flow"] == "curved_channel"]
    assert all(r["status"] == "not run" and "codes disagree" in r["reasons"][0] for r in curved)


def test_a_not_settled_compare_line_is_not_compared_and_never_a_pass(tmp_path):
    root = fake_root(tmp_path / "root")
    log = root / A.WALL_LOGS["compare"]
    first = log.read_text()
    line = "curved_channel                       sst  not settled (first and second code)\n"
    log.write_text(first + line + "outputs passed 1, failed 0; case-model pairs not settled 1\n")
    assert A.read_logs(root, root)["second"][("curved_channel", "sst")] == [(pytest.approx(2e-4), True)]  # sweep only
    for bad, why in ((line.replace("first and second", "third"), "line not understood"),
                     (line + "outputs passed 1, failed 2; case-model pairs not settled 1\n", "counts 2 failures")):
        log.write_text(first + bad)
        with pytest.raises(A.AdapterError, match=why):
            A.read_logs(root, root)


def test_a_failed_check_in_a_log_makes_the_pair_not_run(tmp_path):
    root, out = make(tmp_path)
    log = root / A.FREE_LOGS["mms"]
    log.write_text(log.read_text().replace("plane_jet  sa  f  1 1 1 1  order  2.00 PASS",
                                           "plane_jet  sa  f  1 1 1 1  order  0.10 FAIL").replace("failed: 0",
                                                                                                 "failed: 1"))
    code, ans = run(tmp_path, root, out)
    assert code == 0
    doc = json.loads(ans.read_text())
    assert doc["columns"]["S-A"]["section8"]["plane_jet"]["manufactured"]["result"] == "fail"
    assert row_of(S.build(doc, ROWS), JET)["status"] == "not run"


def test_inertial_side_value_is_passed_on(tmp_path):
    rid = next(r for r, row in ROWS.items() if row["flow"] == "rotating_pipe")
    result = adapted(tmp_path, {rid: record_row(rid, side=dict(inertial_frame=0.5))})
    assert row_of(result, rid)["side"] == dict(inertial_frame=0.5)


# ---------------------------------------------------------------------------------------------------- deliberate faults

def test_missing_row_stops_the_run(tmp_path, capsys):
    root, out = make(tmp_path, drop=(F4[1],))
    refused(tmp_path, root, out, "1 scored rows have no record: injection.Cf_suction [sa]", capsys)


def fault_records():
    v = at(ANNULUS)

    def rec(**change):
        r = record_row(ANNULUS)
        r.update(change)
        return r

    def t(key, value):
        r = record_row(ANNULUS)
        r["solves"]["main"]["starts"][0][key] = value
        return r

    gone = record_row(ANNULUS)
    del gone["solves"]["main"]["starts"][0]["value_tight"]
    one = record_row(ANNULUS)
    del one["solves"]["main"]["starts"][1]
    return [
        (rec(inputs=dict(S.inputs_of(ROWS[ANNULUS]), R_b=1.0)), "another input, centre or band"),
        (rec(w=0.5), "another input, centre or band"),
        (rec(value_centre=1.0), "another input, centre or band"),
        (rec(unfinished="stopped early"), "did not finish"),
        (rec(solves={}), "missing"),
        (gone, "missing value_tight"),
        (one, "two start records"),
        (t("status", "turbulent"), "without a status word"),
        (t("solver_status", "unconverged"), "the solver says 'unconverged'"),
        (t("grids", [200, 300]), "n and 2n"),
        (t("values", [0.9 * v, v]), "stopped below 25600"),
        (t("iteration_converged", False), "recorded with grid"),
        (t("nut_max", "large"), "a number is expected"),
        (t("start", 2), "start 1 expected")]


@pytest.mark.parametrize("bad, why", fault_records())
def test_malformed_record_stops_the_run(tmp_path, capsys, bad, why):
    root, out = make(tmp_path, {ANNULUS: bad})
    refused(tmp_path, root, out, why, capsys)


def test_bad_record_files(tmp_path, capsys):
    root, out = make(tmp_path)
    first = out / "sa_000.json"
    good = first.read_text()
    for text, why in ((good[:-20], "not JSON"), (good.replace(A.RECORD_FORMAT, "other"), "unknown format"),
                      (good.replace('"solver": "wall"', '"solver": "free"'), "missing"),
                      (good.replace('"w": ', '"w": NaN, "x": '), "non-finite")):
        first.write_text(text)
        refused(tmp_path, root, out, why, capsys)
    first.write_text(good)
    (out / "again.json").write_text(good)
    refused(tmp_path, root, out, "solved twice", capsys)
    (out / "again.json").unlink()
    (root / "src/turbmom/b1d.py").write_text("# changed after the solve\n")
    refused(tmp_path, root, out, "solved with another src/turbmom/b1d.py", capsys)


@pytest.mark.parametrize("rel, change, why", [
    (A.WALL_LOGS["mms"], lambda s: s.rsplit("failed", 1)[0], "no summary line"),
    (A.WALL_LOGS["laminar"], lambda s: s.replace("failed: 0", "failed: 2"), "counts 2 failures"),
    (A.WALL_LOGS["laminar"], lambda s: s.replace("invented\n", "invented\nTraceback\n", 1), "line not understood"),
    ("validation/turbmom_b1d_sweep_pipe.log", lambda s: None, "log missing"),
    ("validation/turbmom_b1d_sweep_channel.log", lambda s: s.replace("diff  0.20 PASS", "diff  0.20 FAIL", 1)
     .replace("failed 0", "failed 1"), "FAIL with a difference within"),
    (A.FREE_LOGS["mms2"], lambda s: s.replace("B. partial", "C. partial"), "pass criterion")])
def test_bad_log_stops_the_run(tmp_path, capsys, rel, change, why):
    root, out = make(tmp_path)
    new = change((root / rel).read_text())
    (root / rel).unlink() if new is None else (root / rel).write_text(new)
    refused(tmp_path, root, out, why, capsys)


# -------------------------------------------------------------------------------------------------------------- runner

def test_rows_are_not_solved_without_the_flag(tmp_path):
    for argv in (["start", "--out", str(tmp_path)], ["shard", "--shard", "1/4", "--out", str(tmp_path)],
                 ["part", "--model", "sa", "--solver", "free", "--index", "0", "--out", str(tmp_path)]):
        with pytest.raises(SystemExit, match="--run-rows"):
            R.main(argv)
    assert not list(tmp_path.iterdir())
    with pytest.raises(SystemExit, match="1 to 4"):
        R.main(["start", "--out", str(tmp_path), "--jobs", "5", "--run-rows"])
    with pytest.raises(SystemExit, match="n <= 4"):
        R.main(["shard", "--shard", "1/5", "--out", str(tmp_path), "--run-rows"])


def test_shards_cover_every_part_once_and_skip_what_is_written(tmp_path, monkeypatch):
    parts = [(m, "wall", i) for i in range(5) for m in R.MODELS]
    monkeypatch.setattr(R, "all_parts", lambda args: parts)
    seen = []

    def fake(cmd):
        model, index = cmd[cmd.index("--model") + 1], int(cmd[cmd.index("--index") + 1])
        seen.append((model, "wall", index))
        if index != 4:
            R.write(R.part_path(tmp_path, model, "wall", index), {})
        return subprocess.CompletedProcess(cmd, 1 if index == 4 else 0)

    monkeypatch.setattr(R.subprocess, "run", fake)
    codes = [R.main(["shard", "--shard", f"{k}/4", "--out", str(tmp_path), "--run-rows"]) for k in (1, 2, 3, 4)]
    assert sorted(seen) == sorted(parts) and max(codes) == 1
    seen.clear()
    for k in (1, 2, 3, 4):
        R.main(["shard", "--shard", f"{k}/4", "--out", str(tmp_path), "--run-rows"])
    assert sorted(seen) == sorted(p for p in parts if p[2] == 4)                  # only the failed ones again


def solve_of(stage, grid, value=0.1, ok=True):
    return dict(stage=stage, grid=grid, status="converged" if ok else "failed", value=value if ok else None,
                ratio=0.02)


def record(*grid, tight=0.1, tight_ok=True):
    """level 0, two ambient levels, one doubling, the grids given as (intervals, value), the tighter tolerance."""
    solves = [solve_of("level 0", 400, 0.2), solve_of("ambient 0", 400, 0.1001), solve_of("ambient 1", 400),
              solve_of("domain x2", 800)]
    solves += [solve_of("grid", n, v, v is not None) for n, v in grid]
    if tight is not None:
        solves.append(solve_of("tolerance / 10", grid[-1][0], tight, tight_ok))
    return solves


def test_free_shear_record_is_put_together_from_the_solver_own_record():
    rec, chain, why = R.assemble(record((800, 0.1)), "turbulent", "", 1e-8)
    assert why is None and [e["grid"] for e in chain] == [400, 800]
    assert rec["ambient_sequence"] == [0.1001, 0.1] and rec["domain_sequence"] == [0.1, 0.1]
    assert (rec["grids"], rec["values"], rec["value_tight"], rec["nut_max"]) == ([400, 800], [0.1, 0.1], 0.1, 0.02)
    with pytest.raises(RuntimeError, match="does not know"):
        R.assemble(record((800, 0.1)) + [solve_of("new stage", 800)], "turbulent", "", 1e-8)


def test_a_failed_grid_does_not_end_the_sequence():
    # 800 fails, so 1600 needs its own pair with 3200
    rec, chain, why = R.assemble(record((800, None), (1600, 0.1), (3200, 0.1)), "turbulent", "", 1e-8)
    assert why is None and rec["grids"] == [1600, 3200]
    name = "grid doubling to 25600 not met"
    rec, chain, why = R.assemble(record((800, 0.1), (1600, 0.1), (25600, None), tight=None), "unconverged", name, 1e-8)
    assert chain is None and why is None and rec["iteration_converged"] is False and rec["grid"] == 25600
    assert rec["attempts"] == ["the iteration did not converge on 25600 intervals"] and "grids" not in rec
    rec, chain, why = R.assemble(record((12800, 0.2), (25600, 0.1), tight=None), "unconverged", name, 1e-8)
    assert why is None and rec["grids"] == [12800, 25600]                       # step 2 not met on the finest grid
    assert R.assemble(record((6400, None), tight=None), "unconverged", name, 1e-8)[2] is not None


def test_free_shear_failures_before_the_grids_and_at_step_3():
    solves = record((800, 0.1))[:2] + [solve_of("ambient 1", 400, ok=False)]
    rec, chain, why = R.assemble(solves, "unconverged", "ambient level 1 did not converge", 1e-8)
    assert chain is None and why is None and (rec["grid"], rec["iteration_converged"]) == (400, False)
    rec, chain, why = R.assemble(record((800, 0.1), tight_ok=False), "unconverged", "iteration tolerance (step 3)",
                                 1e-8)
    assert rec["iteration_converged"] is False and chain[-1]["grid"] == 800          # the finer grids still follow
    nine = [solve_of(f"ambient {j}", 400, 0.1 * 1.01 ** j) for j in range(9)]
    rec, chain, why = R.assemble(nine, "cannot run", "S still changes at ambient level 8", 1e-8)
    assert why is None and len(rec["ambient_sequence"]) == 9 and "grids" not in rec


class FakeFree:
    """a layer that only counts; the solve gives the value listed for its grid."""
    def __init__(self, values):
        self.values, self.record, self.stage = values, [], ""

    class Layer:
        def __init__(self, flow, model, width, n):
            self.n, self.x = n + 1, [width]

    @staticmethod
    def interpolate(old, U, g, new, edge):
        return dict(U), dict(g)

    def solve(self, layer, U, g, edge):
        v = self.values[layer.n - 1]
        self.record.append(solve_of(self.stage, layer.n - 1, v, v is not None))
        return v is not None


@pytest.mark.parametrize("values, labels", [
    ({1600: 0.1, 3200: 0.1}, []), ({1600: None, 3200: 0.1}, [R.FINER_FAILED]),
    ({1600: 0.2, 3200: None}, [R.FINER_FAILED, R.FINER_MOVED])])
def test_free_shear_goes_on_to_3200_and_labels(values, labels):
    free = FakeFree(values)
    pair = [solve_of("domain x2", 400), dict(solve_of("grid", 800), state=(FakeFree.Layer("", "", 1.0, 800), {}, {}, 0))]
    out = R.finer_grids(free, free, "plane_jet", "sa", pair, lambda v: 1e-4)
    assert out["grids"] == [400, 800, 1600, 3200] and out["values"][2:] == [values[1600], values[3200]]
    assert out["labels"] == labels


# ------------------------------------------------------------------------------------------ labels beside the answers

def test_wall_part_keeps_the_labels_and_names_a_missing_gap_mean(monkeypatch):
    curved = [r for r, row in ROWS.items() if row["flow"] == "curved_channel"][:2]
    finer = dict(main=[dict(start=k, grids=[200, 400], values=[1.0, 1.0], labels=[]) for k in (1, 2)])

    class Map:
        cases = staticmethod(lambda path: [({}, [ROWS[r] for r in curved])] if path == S.ROW_FILES[0] else [])
        limits = staticmethod(lambda group: {})

        @staticmethod
        def run_case(case, group, model, beside=None):
            beside[curved[0]] = dict(finer_grids=finer, gap_mean=0.5)
            beside[curved[1]] = dict(finer_grids=finer)
            return {r: {} for r in curved}

    monkeypatch.setattr(R, "load", lambda root, module: Map)
    out = R.wall_part("x", "sa", 0, ROWS)
    assert out[curved[0]]["gap_mean"] == 0.5 and out[curved[0]]["finer_grids"] == finer
    assert "gap_mean" not in out[curved[1]] and "no value" in out[curved[1]]["gap_mean_failed"]


def test_reference_document_prints_the_labels_beside_and_not_in_the_answers(tmp_path):
    finer = dict(main=[dict(start=k, grids=[400, 3200], values=[1.5, None], labels=["finer grid failed"])
                       for k in (1, 2)])
    root, out = make(tmp_path, {ANNULUS: record_row(ANNULUS, finer_grids=finer, gap_mean=0.25)})
    code, ans = run(tmp_path, root, out)
    beside = Path(str(ans) + ".beside.md")
    assert code == 0 and "LABEL: finer grid failed" in beside.read_text() and "gap mean" in beside.read_text()
    assert "finer" not in ans.read_text() and "gap_mean" not in ans.read_text()
    root, out = make(tmp_path)                                                    # no labels: no stale file
    assert run(tmp_path, root, out)[0] == 0 and not beside.exists()


# ---------------------------------------------------------------------------------------------------- several machines

def test_machines_share_the_parts_without_overlap(monkeypatch):
    plain, bent = "channel.Ub.Re186", next(r for r, row in ROWS.items() if row["flow"] == "curved_channel")
    fake = [("wall", i, [bent if i >= 5 else plain]) for i in range(10)]
    monkeypatch.setattr(R, "plan", lambda rows, root: fake)
    args = lambda m: type("A", (), dict(v1=False, wall_root="x", machine=m))
    shares = [R.all_parts(args(f"{m}/3")) for m in (1, 2, 3)]
    assert sorted(sum(shares, [])) == sorted(R.all_parts(args("1/1"))) and sum(map(len, shares)) == 30
    for of in (1, 2, 3):                                              # the five slow parts spread evenly
        held = [sum(p[0] == "sst" and p[2] >= 5 for p in R.all_parts(args(f"{m}/{of}"))[k::4])
                for m in range(1, of + 1) for k in range(4)]
        assert sum(held) == 5 and max(held) == (2 if of == 1 else 1)
    for bad in ("0/3", "4/3", "2"):
        with pytest.raises(SystemExit, match="--machine"):
            R.all_parts(args(bad))


def test_merge_refuses_other_solver_sources_and_conflicting_files(tmp_path):
    def put(d, name, sha, extra=0):
        R.write(tmp_path / d / "records" / name,
                dict(model="sa", solver="wall", provenance=dict(source_sha256=sha), rows={}, extra=extra))

    put("a", "sa_wall_000.json", "1")
    put("b", "sa_wall_001.json", "1")
    merge = lambda *src: R.main(["merge", "--out", str(tmp_path / "all"), *(str(tmp_path / d) for d in src)])
    assert merge("a", "b") == 0 and len(list((tmp_path / "all" / "records").glob("*.json"))) == 2
    put("c", "sa_wall_002.json", "2")
    with pytest.raises(SystemExit, match="other wall sources"):
        merge("c")
    put("d", "sa_wall_000.json", "1", extra=1)
    with pytest.raises(SystemExit, match="differs"):
        merge("d")
    assert len(list((tmp_path / "all" / "records").glob("*.json"))) == 2


def test_one_document_refuses_records_of_two_solver_versions(tmp_path, capsys):
    root, out = make(tmp_path)
    rec = json.loads((out / "sa_000.json").read_text())
    rec["provenance"]["source_sha256"]["src/turbmom/b1d.py"] = "0" * 64
    (out / "sa_000.json").write_text(json.dumps(rec))
    refused(tmp_path, root, out, "solved with another src/turbmom/b1d.py", capsys)


# ------------------------------------------------------------------------------- the real solvers, verification cases

def has(root, name):
    return (root / "src" / "turbmom" / name).is_file()


def verification(out, solver, case, model, *quantity):
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    subprocess.run([sys.executable, str(ROOT / "tools" / "b1d_run_rows.py"), "verification", "--solver", solver,
                    "--case", case, "--model", model, "--quantity", *(quantity or ["S"]), "--wall-root",
                    str(WALL_ROOT), "--free-root", str(FREE_ROOT), "--out", str(out)], check=True, env=env,
                   capture_output=True, timeout=900)
    return json.loads(out.read_text())


def words(records, kind, quantity):
    """every start of the records, read by the scorer with an invented 1 % row."""
    fake = lambda q: dict(w=0.01, value_centre=1.0, value_unit="fraction of the centre", flow_kind=kind, quantity=q)
    out = set()
    for q, solves in records.items():
        for name, solve in solves.items():
            for t in solve["starts"]:
                t = dict(t)
                said = t.pop("solver_status", None)
                word = A.start_word(t, fake(q), {p: fake(p) for p in quantity}, f"{q} {name}")
                assert said in (None, word)
                out.add(word)
    return out


@pytest.mark.skipif(not has(WALL_ROOT, "b1d.py"), reason="wall solver not checked out")
@pytest.mark.parametrize("case, model, quantity, kind", [
    ("channel", "sa", ("Ub_plus",), "wall"), ("rough_channel", "kw", ("dUplus",), "wall"),
    ("sink", "sa", ("Re_theta", "H"), "sink")])
def test_wall_solver_records_are_readable_and_repeat_bit_for_bit(tmp_path, case, model, quantity, kind):
    a = verification(tmp_path / "a.json", "wall", case, model, *quantity)
    assert words(a, kind, quantity) == {"turbulent"}
    verification(tmp_path / "b.json", "wall", case, model, *quantity)
    assert (tmp_path / "a.json").read_bytes() == (tmp_path / "b.json").read_bytes()


@pytest.mark.skipif(not has(FREE_ROOT, "b1d_free.py"), reason="free-shear solver not checked out")
def test_free_solver_record_agrees_with_the_solver_own_status(tmp_path):
    a = verification(tmp_path / "a.json", "free", "mixing_r03", "sa")
    assert words(a, "free", ("S",)) == {"turbulent"}
    code = (f"import sys; sys.path.insert(0, 'tools'); import b1d_run_rows as R; "
            f"free = R.load({str(FREE_ROOT)!r}, 'b1d_free'); "
            "rec, finer, why = R.free_start(free, 'mixing_r03', 'sa', 1.0, lambda s: 1e-3 * abs(s)); "
            "print(finer['grids'][-1] >= 3200, finer['labels'], why)")
    out = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    assert out.split() == ["True", "[]", "None"]


@pytest.mark.skipif(not has(WALL_ROOT, "b1d_rows_map.py"), reason="wall solver not checked out")
def test_plan_covers_the_119_scored_rows():
    code = ("import sys; sys.path.insert(0, 'tools'); import b1d_run_rows as R, b1d_score as S; "
            f"print([i for _, _, ids in R.plan(S.load_rows(), {str(WALL_ROOT)!r}) for i in ids])")
    out = subprocess.run([sys.executable, "-c", code], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    ids = eval(out)                                                               # noqa: S307  our own list
    assert len(ids) == len(set(ids)) and set(SCORED) <= set(ids)


@pytest.mark.skipif(not (has(WALL_ROOT, "b1d.py") and has(FREE_ROOT, "b1d_free.py")), reason="solvers not checked out")
def test_committed_logs_are_read_for_every_flow_and_model():
    logs = A.read_logs(WALL_ROOT, FREE_ROOT)
    for flow in sorted({r["flow"] for r in ROWS.values()}):
        for model in A.MODELS:
            sec = A.section8(logs, flow, model)
            assert sec["laminar"]["result"] != "not done" and sec["manufactured"]["result"] != "not done"
            diff = A.second_code(logs, flow, model)
            if flow in ("channel", "pipe", "couette"):
                assert diff is not None
