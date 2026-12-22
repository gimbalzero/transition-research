"""tools/b1d_adapter.py and tools/b1d_run_rows.py on invented records and invented logs.  The tests that need the
solvers run committed verification cases only (none is a benchmark row) and are skipped where the solvers are not
checked out: set B1D_WALL_ROOT and B1D_FREE_ROOT to run them before the solvers are merged."""
import copy
import hashlib
import json
import os
import shutil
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


def complete(rid, rec):
    """add what a runner's record carries beside the numbers, unless the test set it."""
    row, names = ROWS[rid], list(rec["solves"])
    grid = lambda k: dict(start=k, grids=[200, 400], values=[1.0, 1.0], labels=[])
    if row["family"] == "F7":
        for t in rec["solves"]["main"]["starts"]:
            t.setdefault("solver_status", "turbulent")
        rec.setdefault("finer_grids", {"main": [grid(1), grid(2)]})
        rec.setdefault("residuals", {"main": [dict(start=k, residual=1e-12, scaled_residual=1e-12) for k in (1, 2)]})
    else:
        rec.setdefault("finer_grids", {n: [grid(1), grid(2)]
                                       for n in names + (["dU"] if row["quantity"] == "dU+" else [])})
        rec.setdefault("newton_correction", {n: 1e-9 for n in names})
        if row["flow"] == "curved_channel":
            rec.setdefault("gap_mean", 1.0)
    return rec


def tag(root, *files):
    return " [solver " + "; ".join(f"{f} sha256:{hashlib.sha256((root / f).read_bytes()).hexdigest()}"
                                   for f in files) + "]"


def add_tags(root):
    """line 1 of every log the adapter reads names the checkout's solver files."""
    for rel in [*A.WALL_LOGS.values(), *A.FREE_LOGS.values(),
                *(f"validation/turbmom_b1d_sweep_{g}.log" for g in A.SWEEP_LOGS)]:
        free = "solver_free" in rel
        files = [A.FREE_CODE] if free else [A.WALL_CODE]
        if "compare" in rel or "sweep" in rel or "f5t" in rel:
            files.append(A.FREE_SECOND if free else A.WALL_SECOND)
        lines = (root / rel).read_text().split("\n")
        lines[0] = lines[0].split(" [solver ")[0] + tag(root, *files)
        (root / rel).write_text("\n".join(lines))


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
    for rel in [f for files in A.SOURCES.values() for f in files] + [A.WALL_SECOND, A.FREE_SECOND]:
        (path / rel).parent.mkdir(parents=True, exist_ok=True)
        (path / rel).write_text("# invented\n")
    add_tags(path)
    return path


def provenance(root, solver):
    return dict(commit="0" * 40, script="invented",
                source_sha256={f: hashlib.sha256((root / f).read_bytes()).hexdigest() for f in A.SOURCES[solver]})


def make(tmp_path, changes=None, models=("sa",), drop=(), bare=False):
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
            if not bare:
                complete(rid, rec["rows"][rid])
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
        JET: record_row(JET, starts=[raw(k, JET, j, ambient_sequence=moving, solver_status="cannot run")
                                     for k in (1, 2)]),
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
    add_tags(root)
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
    (A.WALL_LOGS["laminar"], lambda s: s.replace("\n", "\nTraceback\n", 1), "line not understood"),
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


def test_wall_only_has_no_free_shear_part(monkeypatch):
    plan = [("wall", 0, ["channel.Ub.Re186"]), ("free", 0, ["free_shear.S.plane_jet"])]
    monkeypatch.setattr(R, "plan", lambda rows, root: plan)
    args = lambda only: type("A", (), dict(v1=False, wall_root="x", machine="1/1", wall_only=only))
    assert {p[1] for p in R.all_parts(args(True))} == {"wall"} and len(R.all_parts(args(False))) == 6


def test_shards_cover_every_part_once_and_skip_what_is_written(tmp_path, monkeypatch):
    parts = [(m, "wall", i) for i in range(5) for m in R.MODELS]
    monkeypatch.setattr(R, "all_parts", lambda args: parts)
    monkeypatch.setattr(R, "slow_set", lambda args: set())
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
                residual=1e-12 if ok else None, scaled_residual=1e-12 if ok else None,
                newton_step=1e-12 if ok else None, tol=1e-8)


def raw_of(*grid, status="turbulent", why="", pair=True, tight=0.1, solves=None):
    """FreeRun.raw() of an invented run: level 0, two ambient levels, one doubling, the grids, the tighter solve."""
    head = [solve_of("level 0", 400, 0.2), solve_of("ambient 0", 400, 0.1001), solve_of("ambient 1", 400),
            solve_of("domain x2", 800)]
    head += [solve_of("grid", n, v, v is not None) for n, v in grid]
    if pair and tight is not False:
        head.append(solve_of("tolerance / 10", grid[-1][0], tight, tight is not None))
    return dict(status=status, why=why, ambient_sequence=[(0, 0.1001), (1, 0.1)],
                domain_sequence=[(1, 0.1), (2, 0.1)], value_tight=tight if pair else None,
                pair=dict(grids=[grid[-2][0], grid[-1][0]], values=[grid[-2][1], grid[-1][1]]) if pair else None,
                finer_grids=None, solves=solves or head)


def test_free_shear_record_is_put_together_from_the_solver_raw_record():
    rec, why = R.start_of(raw_of((400, 0.1), (800, 0.1)), 1e-8, 0.02)
    assert why is None and rec["ambient_sequence"] == [0.1001, 0.1] and rec["domain_sequence"] == [0.1, 0.1]
    assert (rec["grids"], rec["values"], rec["value_tight"], rec["nut_max"]) == ([400, 800], [0.1, 0.1], 0.1, 0.02)


def test_free_shear_grids_not_met():
    name = "grid doubling to 25600 not met"
    kw = dict(status="unconverged", why=name, pair=False)
    rec, why = R.start_of(raw_of((12800, 0.2), (25600, 0.1), **kw), 1e-8, 0.02)
    assert why is None and rec["grids"] == [12800, 25600]                       # step 2 not met on the finest grid
    rec, why = R.start_of(raw_of((12800, 0.1), (25600, None), **kw), 1e-8, 0.02)
    assert why is None and rec["iteration_converged"] is False and rec["grid"] == 25600 and "grids" not in rec
    assert rec["attempts"] == ["the iteration did not converge on 25600 intervals"]
    assert R.start_of(raw_of((3200, 0.2), (6400, 0.1), **kw), 1e-8, 0.02)[1] is not None
    with pytest.raises(RuntimeError, match="without an accepted pair"):
        R.start_of(raw_of((800, 0.1), status="unconverged", why="something new", pair=False), 1e-8, 0.02)


def test_free_shear_failures_before_the_grids_and_at_step_3():
    bad = raw_of((800, 0.1), status="unconverged", why="ambient level 1 did not converge", pair=False,
                 solves=[solve_of("level 0", 400, 0.2), solve_of("ambient 1", 400, ok=False)])
    rec, why = R.start_of(bad, 1e-8, None)
    assert why is None and (rec["grid"], rec["iteration_converged"]) == (400, False)
    rec, why = R.start_of(raw_of((400, 0.1), (800, 0.1), status="unconverged", why="iteration tolerance (step 3)",
                                 tight=None), 1e-8, 0.02)
    assert rec["iteration_converged"] is False and rec["grid"] == 800
    nine = raw_of((800, 0.1), status="cannot run", why="S still changes at ambient level 8", pair=False,
                  solves=[solve_of("ambient 8", 400)])
    nine["ambient_sequence"] = [(j, 0.1 * 1.01 ** j) for j in range(9)]
    rec, why = R.start_of(nine, 1e-8, None)
    assert why is None and len(rec["ambient_sequence"]) == 9 and "grids" not in rec


class FakeRun:
    """a free-shear module whose one run returns the raw record given."""
    def __init__(self, raw):
        outer = self

        class Run:
            tol, layer = 1e-8, None

            def __init__(self, *a, **k):
                pass

            def run(self):
                return self

            def refine(self):
                return self

            def raw(self):
                return outer.value

        self.FreeRun, self.value = Run, raw


def test_runner_refuses_a_free_solve_without_residual_or_finer_grids():
    bad = raw_of((400, 0.1), (800, 0.1))
    del bad["solves"][2]["scaled_residual"]
    with pytest.raises(RuntimeError, match="no residual"):
        R.free_start(FakeRun(bad), "plane_jet", "sa", 1.0, abs)
    for key, value in (("scaled_residual", 1e-8), ("newton_step", 1e-6)):        # the solver's own criterion
        loose = raw_of((400, 0.1), (800, 0.1))
        loose["solves"][1][key] = value
        with pytest.raises(RuntimeError, match="residual criterion"):
            R.free_start(FakeRun(loose), "plane_jet", "sa", 1.0, abs)
    good = raw_of((800, 0.1), status="unconverged", why="doubled domain did not converge", pair=False,
                  solves=[solve_of("level 0", 400, 0.2), solve_of("domain x2", 800, ok=False)])
    rec, finer, why, worst = R.free_start(FakeRun(good), "plane_jet", "sa", 1.0, abs)
    assert finer is None and worst == dict(residual=1e-12, scaled_residual=1e-12)
    lost = raw_of((400, 0.1), (800, 0.1))
    lost["solves"] = lost["solves"][:4]
    lost.update(status="turbulent", pair=None, why="grid doubling to 25600 not met")
    with pytest.raises(RuntimeError):
        R.free_start(FakeRun(lost), "plane_jet", "sa", 1.0, abs)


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
    beside.write_text("stale")
    root, out = make(tmp_path)
    assert run(tmp_path, root, out)[0] == 0 and "stale" not in beside.read_text()


def test_delta_u_label_of_the_difference_is_printed(tmp_path):
    entry = lambda k, labels: dict(start=k, grids=[200, 400], values=[1.0, 1.1], labels=labels)
    finer = {n: [entry(k, ["finer grid moved more than the limit"] if n == "dU" else []) for k in (1, 2)]
             for n in ("smooth", "rough", "dU")}
    root, out = make(tmp_path, {BARROS: record_row(BARROS, finer_grids=finer)})
    code, ans = run(tmp_path, root, out)
    assert code == 0
    assert f"{BARROS} [sa] dU start 1: 200 1, 400 1.1  LABEL: finer grid moved" in Path(f"{ans}.beside.md").read_text()


# ------------------------------------------------------------------------------- records that may not pass silently

CURVED = next(r for r, row in ROWS.items() if row["flow"] == "curved_channel")
BARROS = "rough_channel.dU_trans.barros_p05.pt06"


@pytest.mark.parametrize("rid, change, why", [
    (ANNULUS, lambda r: r.pop("finer_grids"), "no finer_grids of main"),
    (ANNULUS, lambda r: r["finer_grids"]["main"].pop(), "no finer_grids of main"),
    (BARROS, lambda r: r["finer_grids"].pop("dU"), "no finer_grids of dU"),
    (CURVED, lambda r: r.pop("gap_mean"), "no gap_mean or gap_mean_failed"),
    (ANNULUS, lambda r: r.pop("newton_correction"), "no newton_correction of main"),
    (BARROS, lambda r: r["newton_correction"].pop("rough"), "no newton_correction of rough"),
    (ANNULUS, lambda r: r["newton_correction"].update(main=None), "no newton_correction of main"),
    (ANNULUS, lambda r: r["newton_correction"].update(main=-1.0), "no newton_correction of main"),
    (JET, lambda r: r.pop("residuals"), "no residual of start 1"),
    (JET, lambda r: r["residuals"]["main"][1].update(scaled_residual=None), "no residual of start 2"),
    (JET, lambda r: r["finer_grids"]["main"].pop(0), "no finer_grids of start 1"),
    (JET, lambda r: r["solves"]["main"]["starts"][0].pop("solver_status"), "no solver status")])
def test_a_record_without_its_labels_or_residuals_is_refused(tmp_path, capsys, rid, change, why):
    rec = complete(rid, record_row(rid))
    change(rec)
    as_changed = copy.deepcopy(rec)
    root, out = make(tmp_path, {rid: rec})
    for path in out.glob("*.json"):                       # make() would complete it again: write it as changed
        data = json.loads(path.read_text())
        if rid in data["rows"]:
            data["rows"][rid] = as_changed
            path.write_text(json.dumps(data))
    refused(tmp_path, root, out, why, capsys)


def test_gap_mean_failed_and_cannot_run_are_accepted(tmp_path):
    rec = complete(CURVED, record_row(CURVED))
    del rec["gap_mean"]
    rec["gap_mean_failed"] = "invented"
    assert A.missing_labels(ROWS[CURVED], rec) == ""
    s = [dict(start=k, iteration_converged=True, ambient_sequence=[]) for k in (1, 2)]    # no grid: cannot run
    assert A.missing_labels(ROWS[ANNULUS], record_row(ANNULUS, starts=s)) == ""


@pytest.mark.parametrize("change, why", [
    (lambda s: s.split(" [solver ")[0] + "\n" + s.split("\n", 1)[1], "does not name the solver files"),
    (lambda s: s.replace("sha256:", "sha256:0", 1), "solver tag not understood"),
    (lambda s: s.replace("; src/turbmom/b1d_second.py sha256:", "; src/turbmom/b1d_free.py sha256:", 1),
     "does not name src/turbmom/b1d_second.py")])
def test_a_log_must_name_the_solver_that_made_it(tmp_path, capsys, change, why):
    root, out = make(tmp_path)
    log = root / A.WALL_LOGS["compare"]
    log.write_text(change(log.read_text()))
    refused(tmp_path, root, out, why, capsys)


def test_a_log_made_by_older_code_is_refused(tmp_path, capsys):
    root, out = make(tmp_path)
    (root / A.WALL_SECOND).write_text("# the second code changed after the sweep\n")
    refused(tmp_path, root, out, "made with another src/turbmom/b1d_second.py", capsys)


# ------------------------------------------------------------------------------------------------- wall rows alone

def test_wall_rows_alone_leave_free_shear_not_run(tmp_path, capsys):
    jets = [r for r in SCORED if ROWS[r]["family"] == "F7"]
    root, out = make(tmp_path, drop=jets)
    ans = tmp_path / "answers.json"
    argv = ["--records", str(out), "--model", "sa", "--wall-root", str(root), "--free-root", str(root), "-o", str(ans)]
    assert A.main(argv) == 2 and "no record" in capsys.readouterr().err
    for rel in A.FREE_LOGS.values():
        (root / rel).unlink()                                                     # not needed, not read
    assert A.main(argv + ["--wall-only"]) == 0
    result = S.build(S.read_answers(ans), ROWS)
    assert all(row_of(result, r)["status"] == "not run" for r in jets)
    assert result["headline"]["without F7"]["columns"]["S-A"]["score"] == 1.0 and result["left_out"] == ["F7"]
    full_root, full = make(tmp_path / "full")
    assert A.main(["--records", str(full), "--model", "sa", "--wall-root", str(full_root), "--free-root", str(full_root),
                   "-o", str(ans),
                   "--wall-only"]) == 2
    assert "there are free-shear records" in capsys.readouterr().err


# ---------------------------------------------------------------------------------------------------- several machines

def test_machines_share_the_parts_without_overlap(monkeypatch):
    plain, bent = "channel.Ub.Re186", next(r for r, row in ROWS.items() if row["flow"] == "curved_channel")
    fake = [("wall", i, [bent if i >= 5 else plain]) for i in range(10)]
    monkeypatch.setattr(R, "plan", lambda rows, root: fake)
    args = lambda m: type("A", (), dict(v1=False, wall_root="x", machine=m, wall_only=False))
    shares = [R.all_parts(args(f"{m}/3")) for m in (1, 2, 3)]
    assert sorted(sum(shares, [])) == sorted(R.all_parts(args("1/1"))) and sum(map(len, shares)) == 30
    for of in (1, 2, 3):                        # the five slow parts: the last shard of each machine, and nothing else
        seen = []
        for m in range(1, of + 1):
            shards = [R.shard_parts(args(f"{m}/{of}"), k, 4) for k in (1, 2, 3, 4)]
            assert all(p[0] == "sst" and p[2] >= 5 for p in shards[3])
            assert not any(p[0] == "sst" and p[2] >= 5 for shard in shards[:3] for p in shard)
            assert sorted(sum(shards, [])) == sorted(R.all_parts(args(f"{m}/{of}")))
            seen += shards[3]
            one = R.shard_parts(args(f"{m}/{of}"), 1, 1)
            assert one[-len(shards[3]):] == shards[3]                  # one process: the slow ones come last
        assert len(seen) == 5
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


# ------------------------------------------------------------------------------------------ saved solves, held rows

class Sol:
    def __init__(self, n, x):
        self.prob = type("P", (), {})()
        self.prob.x, self.F, self.g = x, {"u": x * n}, {"G": 1.0}


def fake_b1d(calls):
    import numpy as np

    def solve(su, model, n, mult=1.0, tol=1e-8, guess=None):
        calls.append(n)
        if n == 800:
            raise ValueError("invented failure")
        return dict(n=n, start=None if guess is None else float(guess.F["u"][-1]))

    return type("M", (), dict(solve=staticmethod(solve))), np.linspace(0, 1, 5)


def test_a_saved_solve_is_not_made_again(tmp_path):
    calls = []

    def play():
        m, x = fake_b1d(calls)
        R.save_solves(m, tmp_path)
        out = [m.solve("su", "sa", 200), m.solve("su", "sa", 400, guess=Sol(200, x))]
        with pytest.raises(ValueError, match="invented failure"):
            m.solve("su", "sa", 800)
        out.append(m.solve("su", "sa", 400, guess=Sol(300, x)))             # other fields to start from: another solve
        return out

    first = play()
    assert calls == [200, 400, 800, 400]
    assert play() == first and len(calls) == 4                              # a failed solve is not repeated either


def test_a_row_with_a_large_newton_correction_is_held(tmp_path, capsys):
    root, out = make(tmp_path, {F4[0]: record_row(F4[0], newton_correction={"main": 2e-5}),
                                F4[1]: record_row(F4[1], newton_correction={"main": 1e-5})})   # at the limit: not held
    code, ans = run(tmp_path, root, out)
    assert code == 0
    doc = json.loads(ans.read_text())
    ids = {a["row_id"] for a in doc["answers"]}
    assert F4[0] not in ids and F4[1] in ids and len(ids) == 118 and "newton" not in ans.read_text()
    beside = Path(f"{ans}.beside.md").read_text()
    assert f"- {F4[0]} [sa] held: main 2e-05" in beside and "HELD: 1 rows" in beside
    result = S.build(doc, ROWS)
    assert row_of(result, F4[0])["status"] == "not run"
    assert result["families"]["F4"]["S-A"]["score"] is None                  # neither pass nor fail


def test_a_non_finite_correction_is_recorded_as_inf_and_held(tmp_path, monkeypatch):
    row = ROWS[ANNULUS]

    class Map:
        cases = staticmethod(lambda path: [({}, [row])] if path == S.ROW_FILES[0] else [])

        @staticmethod
        def run_case(case, group, model, beside=None):
            rec = complete(ANNULUS, record_row(ANNULUS))
            beside[ANNULUS] = dict(finer_grids=rec["finer_grids"], newton_correction={"main": float("inf")})
            return {ANNULUS: rec["solves"]}

    monkeypatch.setattr(R, "load", lambda root, module: Map)
    out = R.wall_part("x", "sa", 0, ROWS)
    assert out[ANNULUS]["newton_correction"] == {"main": "inf"}
    R.write(tmp_path / "r.json", out)                                               # a record can hold it
    assert A.missing_labels(row, out[ANNULUS]) == ""
    assert A.held_rows({(ANNULUS, "sa"): (out[ANNULUS], {})}) == {(ANNULUS, "sa"): {"main": float("inf")}}


# ------------------------------------------------------------------------------- the real solvers, verification cases

def has(root, name):
    return (root / "src" / "turbmom" / name).is_file()


def verification(out, solver, case, model, *quantity, saved=None):
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    subprocess.run([sys.executable, str(ROOT / "tools" / "b1d_run_rows.py"), "verification", "--solver", solver,
                    "--case", case, "--model", model, "--quantity", *(quantity or ["S"]), "--wall-root",
                    str(WALL_ROOT), "--free-root", str(FREE_ROOT), "--out", str(out),
                    *(["--saved", str(saved)] if saved else [])], check=True, env=env,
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
    verification(tmp_path / "b.json", "wall", case, model, *quantity, saved=tmp_path / "s")     # saving them
    assert (tmp_path / "a.json").read_bytes() == (tmp_path / "b.json").read_bytes()
    files = sorted((tmp_path / "s").glob("*.pkl"))
    for f in files[::2]:                                             # as after a restart with half of them saved
        f.unlink()
    verification(tmp_path / "c.json", "wall", case, model, *quantity, saved=tmp_path / "s")
    assert (tmp_path / "a.json").read_bytes() == (tmp_path / "c.json").read_bytes()
    assert sorted((tmp_path / "s").glob("*.pkl")) == files


@pytest.mark.skipif(not has(FREE_ROOT, "b1d_free.py"), reason="free-shear solver not checked out")
def test_free_solver_record_agrees_with_the_solver_own_status(tmp_path):
    a = verification(tmp_path / "a.json", "free", "mixing_r03", "sa")
    assert words(a, "free", ("S",)) == {"turbulent"}
    code = (f"import sys; sys.path.insert(0, 'tools'); import b1d_run_rows as R; "
            f"free = R.load({str(FREE_ROOT)!r}, 'b1d_free'); "
            "rec, finer, why, worst = R.free_start(free, 'mixing_r03', 'sa', 1.0, lambda s: 1e-3 * abs(s)); "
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
def test_committed_logs_are_read_for_every_flow_and_model(tmp_path):
    """their formats, on tagged copies: whether each log is up to date with its solver is the adapter's own check."""
    for root, sub in ((WALL_ROOT, "wall"), (FREE_ROOT, "free")):
        shutil.copytree(root / "validation", tmp_path / sub / "validation")
        shutil.copytree(root / "src", tmp_path / sub / "src")
    for sub in ("wall", "free"):
        for rel in [*(A.WALL_LOGS.values() if sub == "wall" else A.FREE_LOGS.values()),
                    *(f"validation/turbmom_b1d_sweep_{g}.log" for g in A.SWEEP_LOGS if sub == "wall")]:
            files = [A.WALL_CODE, A.WALL_SECOND] if sub == "wall" else [A.FREE_CODE, A.FREE_SECOND]
            lines = (tmp_path / sub / rel).read_text().split("\n")
            lines[0] = lines[0].split(" [solver ")[0] + tag(tmp_path / sub, *files)
            (tmp_path / sub / rel).write_text("\n".join(lines))
    logs = A.read_logs(tmp_path / "wall", tmp_path / "free")
    for flow in sorted({r["flow"] for r in ROWS.values()}):
        for model in A.MODELS:
            sec = A.section8(logs, flow, model)
            assert sec["laminar"]["result"] != "not done" and sec["manufactured"]["result"] != "not done"
            diff = A.second_code(logs, flow, model)
            if flow in ("channel", "pipe", "couette"):
                assert diff is not None
