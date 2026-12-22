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

AT_COMMIT = A.at_commit
import b1d_run_rows as R  # noqa: E402
import b1d_score as S  # noqa: E402
from test_b1d_score import at, start  # noqa: E402

ROWS = S.load_rows()
SCORED = [r for r, row in ROWS.items() if row["scored"]]
F4 = ["injection.Cf_blown", "injection.Cf_suction"]
JET = "free_shear.S.plane_jet"
ANNULUS = "annulus_axial.Cf_i.alpha0.5"
FIRST = next(r for r in SCORED if ROWS[r]["flow"] == "channel" and ROWS[r]["quantity"] == "Ub+")
SINK = next(r for r in SCORED if ROWS[r]["flow"] == "sink_flow")
WALL_ROOT = Path(os.environ.get("B1D_WALL_ROOT", ROOT))
FREE_ROOT = Path(os.environ.get("B1D_FREE_ROOT", ROOT))


# ------------------------------------------------------------------------------------------------------ invented input

@pytest.fixture(autouse=True)
def no_solve_needs_permission_here(monkeypatch):
    """the runner tests here put stand-in solvers under frozen row names; the permission has tests/test_b1d_guard.py."""
    monkeypatch.setattr(R, "require_permission", lambda *a: None)


@pytest.fixture(autouse=True)
def invented_checkouts(monkeypatch):
    """the invented roots are not git checkouts: take "the file at the named commit" to be the file there.  The test of
    that rule itself uses a real one."""
    monkeypatch.setattr(A, "at_commit",
                        lambda root, commit, rel: hashlib.sha256((Path(root) / rel).read_bytes()).hexdigest())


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
        rec.setdefault("newton_shift", {n: 0.0 for n in names})
        rec.setdefault("failed_checks", [])
        if row["flow"] == "curved_channel":
            rec.setdefault("gap_mean", 1.0)
    return rec


CONSTANTS = ("CB1, CB2, SIG, KAP = 0.1355, 0.622, 2.0 / 3.0, 0.41\nSW2, BE2, BSTAR = 0.856, 0.0828, 0.09\n"
             "AL2 = BE2 / BSTAR - SW2 * KAP**2 / math.sqrt(BSTAR)\n")       # as b1d.py writes them


def tag(root, *files):
    parts = [f"{f} sha256:{hashlib.sha256((root / f).read_bytes()).hexdigest()}" for f in files]
    if A.FREE_CODE in files:
        now = A.constants_of(root / A.WALL_CODE)
        parts.append("b1d constants " + " ".join(f"{n}={now[n]!r}" for n in A.FREE_CONSTANTS))
    return " [solver " + "; ".join(parts) + "]"


def add_tags(root):
    """line 1 of every log the adapter reads names the checkout's solver files."""
    for rel in [*A.WALL_LOGS.values(), *A.FREE_LOGS.values(),
                *(f"validation/turbmom_b1d_sweep_{g}.log" for g in A.SWEEP_LOGS)]:
        free = "solver_free" in rel
        files = list(A.FREE_TAG if free else A.WALL_TAG)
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
        A.FREE_LOGS["mms_limiters"]: [head] + [x for c in free for m in ("sa", "sst") for x in (
            f"{c} {m} low  limiter fraction of domain []", "   f   err 1 1 1 1  order  2.00  PASS")]
        + ["failed: 0", "SUPPLEMENT", "anything"],
        A.FREE_LOGS["mms3"]: [head] + [x for c in free for m, s in (("kw", "low"), ("kw", "high"), ("kw", "partial"),
                                                                    ("sst", "high")) for x in (
            f"{c} {m} {s}", "   f   err400 1 err800 1 err1600 1  order  2.00  fitted  2.00  PASS")] + ["failed: 0"],
        A.FREE_LOGS["serr"]: [head, "anything"],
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
        (path / rel).write_text("# invented\n" + (CONSTANTS if rel == A.WALL_CODE else ""))
    add_tags(path)
    return path


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def provenance(root, solver):
    return dict(commit="0" * 40, script="invented", source_sha256={f: sha(root / f) for f in A.SOURCES[solver]},
                tool_sha256={f: sha(ROOT / f) for f in A.TOOLS})


RUN = dict(start="invented", end="invented", machine="invented", attempt=1, out="invented")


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
            rec = dict(format=A.RECORD_FORMAT, model=model, solver=solver, provenance=provenance(root, solver), run=RUN,
                       rows={rid: (changes or {}).get(rid) or record_row(rid)})
            if not bare:
                complete(rid, rec["rows"][rid])
            (out / f"{model}_{i:03d}.json").write_text(json.dumps(rec))
    return root, out


def run(tmp_path, root, out, models=("sa",)):
    ans = tmp_path / "answers.json"
    (tmp_path / "empty.jsonl").touch()                # not the repository's run list, which holds real runs
    code = A.main(["--records", str(out), "--model", *models, "--wall-root", str(root), "--free-root", str(root),
                   "--ledger", str(tmp_path / "empty.jsonl"), "-o", str(ans)])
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
    assert len(doc["answers"]) == 3 * 117 and list(doc["columns"]) == ["S-A", "k-omega 2006", "SST"]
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
    (A.FREE_LOGS["mms3"], lambda s: s.rsplit("failed", 1)[0], "summary of the pass criterion is missing")])
def test_bad_log_stops_the_run(tmp_path, capsys, rel, change, why):
    root, out = make(tmp_path)
    new = change((root / rel).read_text())
    (root / rel).unlink() if new is None else (root / rel).write_text(new)
    refused(tmp_path, root, out, why, capsys)


# -------------------------------------------------------------------------------------------------------------- runner

def test_rows_are_not_solved_without_the_flag(tmp_path):
    for argv in (["start", "--model", "sa", "--out", str(tmp_path)], ["shard", "--model", "sa", "--shard", "1/4", "--out",
                                                          str(tmp_path)],
                 ["part", "--model", "sa", "--solver", "free", "--index", "0", "--out", str(tmp_path)]):
        with pytest.raises(SystemExit, match="--run-rows"):
            R.main(argv)
    assert not list(tmp_path.iterdir())
    with pytest.raises(SystemExit, match="1 to 4"):
        R.main(["start", "--model", "sa", "--out", str(tmp_path), "--jobs", "5", "--run-rows"])
    with pytest.raises(SystemExit, match="n <= 4"):
        R.main(["shard", "--model", "sa", "--shard", "1/5", "--out", str(tmp_path), "--run-rows"])


def test_wall_only_has_no_free_shear_part(monkeypatch):
    plan = [("wall", 0, ["channel.Ub.Re186"]), ("free", 0, ["free_shear.S.plane_jet"])]
    monkeypatch.setattr(R, "plan", lambda rows, root: plan)
    args = lambda only: type("A", (), dict(v1=False, wall_root="x", machine="1/1", wall_only=only,
                                      model=R.MODELS))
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
    codes = [R.main(["shard", "--model", "sa", "kw", "sst", "--shard", f"{k}/4", "--out", str(tmp_path), "--run-rows"]) for k in (1, 2, 3, 4)]
    assert sorted(seen) == sorted(parts) and max(codes) == 1
    seen.clear()
    for k in (1, 2, 3, 4):
        R.main(["shard", "--model", "sa", "kw", "sst", "--shard", f"{k}/4", "--out", str(tmp_path), "--run-rows"])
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


def test_free_shear_finer_grids_after_a_failed_step_3_and_repeated_passes():
    moved = raw_of((400, 0.1), (800, 0.1), status="unconverged", why="iteration tolerance (step 3)", tight=0.2)
    moved["solves"].append(solve_of("finer grid", 1600, ok=False))       # printed only; it decides nothing
    rec, why = R.start_of(moved, 1e-8, 0.02)
    assert why is None and rec["grids"] == [400, 800] and rec["value_tight"] == 0.2
    # a check failed on the first pass after its grid solve: the second pass has one grid solve, on 25600
    two = raw_of((25600, 0.1), status="unconverged", why="grid doubling to 25600 not met", pair=False)
    two["solves"] = [solve_of("level 0", 6400), solve_of("grid", 12800, 0.1), solve_of("ambient 1", 12800, ok=False),
                     solve_of("level 0", 12800), *two["solves"][-4:]]
    rec, why = R.start_of(two, 1e-8, 0.02)
    assert why is None and rec["iteration_converged"] is False and rec["grid"] == 25600 and "grids" not in rec


def test_free_shear_only_the_finest_grid_passes_its_checks():
    why = "grid doubling to 25600 not met"
    raw = raw_of((25600, 0.1), status="unconverged", why=why, pair=False,
                 solves=[solve_of("level 0", 12800, ok=False), solve_of("level 0", 25600), solve_of("ambient 1", 25600),
                         solve_of("domain x2", 25600)])
    rec, unfinished = R.start_of(raw, 1e-8, None)
    assert unfinished is None and (rec["iteration_converged"], rec["grid"], rec["attempts"]) == (False, 25600, [why])
    last = "no grid up to 25600 passes its check solves; last: the domain did not settle at level 0"
    raw = raw_of((25600, 0.1), status="unconverged", why=last, pair=False, solves=[solve_of("level 0", 25600)])
    rec, unfinished = R.start_of(raw, 1e-8, None)
    assert unfinished is None and (rec["grid"], rec["attempts"]) == (25600, [last])


def test_free_shear_failed_checks_name_the_grid_checked_and_hold_no_value():
    bad = solve_of("ambient 2", 400, ok=False)
    bad["value"] = float("nan")                                          # a non-finite S is a failed solve
    solves = [solve_of("level 0", 200), solve_of("level 0", 200),        # no solve failed: the domain did not settle
              solve_of("level 0", 400), bad,
              solve_of("level 0", 800), solve_of("domain x2", 800), solve_of("domain x4", 800, ok=False),
              solve_of("level 0", 1600), solve_of("grid", 3200, ok=False), solve_of("tolerance / 10", 3200, ok=False),
              solve_of("level 0", 6400)]
    assert R.failed_checks(solves) == [
        "the domain did not settle at level 0 on 200 intervals", "ambient 2 on 400 intervals failed to iterate",
        "domain x4 on 1600 intervals failed to iterate", "tolerance / 10 on 3200 intervals failed to iterate",
        "the domain did not settle at level 0 on 6400 intervals"]
    assert [A.failure_fields(x)["kind"] for x in R.failed_checks(solves)] == [
        "level 0", "ambient", "doubled domain", "tighter tolerance", "level 0"]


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
    assert finer is None and worst == dict(residual=1e-12, scaled_residual=1e-12,
                                           failed_checks=["domain x2 on 800 intervals failed to iterate"])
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
    (ANNULUS, lambda r: r.pop("newton_shift"), "no newton_shift of main"),
    (ANNULUS, lambda r: r.pop("failed_checks"), "no failed_checks"),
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
    assert A.missing_labels(ROWS[ANNULUS], record_row(ANNULUS, starts=s, failed_checks=[])) == ""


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
    args = lambda m: type("A", (), dict(v1=False, wall_root="x", machine=m, wall_only=False,
                                   model=R.MODELS))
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
    assert F4[0] not in ids and F4[1] in ids and len(ids) == 116 and "newton" not in ans.read_text()
    beside = Path(f"{ans}.beside.md").read_text()
    assert f"- {F4[0]} [sa] held: main correction 2e-05" in beside and "HELD: 1 rows" in beside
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
            beside[ANNULUS] = dict(finer_grids=rec["finer_grids"], newton_correction={"main": float("inf")},
                                   newton_shift={"main": float("inf")}, failed_checks=[])
            return {ANNULUS: rec["solves"]}

    monkeypatch.setattr(R, "load", lambda root, module: Map)
    out = R.wall_part("x", "sa", 0, ROWS)
    assert out[ANNULUS]["newton_correction"] == {"main": "inf"}
    R.write(tmp_path / "r.json", out)                                               # a record can hold it
    assert A.missing_labels(row, out[ANNULUS]) == ""
    assert A.held_rows({(ANNULUS, "sa"): (out[ANNULUS], {})}, ROWS) == {(ANNULUS, "sa"): {"main": float("inf")}}


# ------------------------------------------------------------------------------------- machine faults are not statuses

class CatchAll:
    """the shape of the wall solver: `level` turns any Exception into a failed grid."""
    def __init__(self, directory, broken=None, grids=(200, 400, 800)):
        import numpy as np
        calls = self.calls = []

        def solve(su, model, n, mult=1.0, tol=1e-8, guess=None):
            calls.append(n)
            if broken and n in broken:
                raise broken[n]
            return dict(n=n, x=np.zeros(2))

        self.solve = solve
        R.save_solves(self, directory)
        self.grids = grids

    def run(self):
        out = []
        for n in self.grids:
            try:
                out.append(self.solve("su", "sa", n)["n"])
            except Exception as exc:                        # noqa: BLE001  what the solvers do today
                out.append(f"{type(exc).__name__}: {exc}")
        return out


@pytest.mark.parametrize("bad", [(0, 1, 2), (1,)])                     # every save, or one grid's only
def test_a_full_disk_is_not_a_status(tmp_path, monkeypatch, bad):
    real, saves = Path.write_bytes, []

    def full(self, data):
        if self.suffix != ".tmp":
            return real(self, data)
        saves.append(self)
        if len(saves) - 1 in bad:
            raise OSError(28, "No space left on device")
        return real(self, data)

    monkeypatch.setattr(Path, "write_bytes", full)
    with pytest.raises(R.MachineFault, match="could not be saved.*No space left"):
        CatchAll(tmp_path).run()


@pytest.mark.parametrize("damaged", [slice(None), slice(1, 2)])       # every saved file, or one only
def test_a_truncated_saved_solve_is_not_a_status_and_is_done_again(tmp_path, damaged):
    assert CatchAll(tmp_path).run() == [200, 400, 800]
    for f in sorted(tmp_path.glob("*.pkl"))[damaged]:
        f.write_bytes(f.read_bytes()[:-7])
    for _ in range(3):                                     # each run meets one damaged file, removes it and stops
        with pytest.raises(R.MachineFault, match="damaged|unreadable"):
            CatchAll(tmp_path).run()
        if damaged == slice(1, 2):
            break
    again = CatchAll(tmp_path)
    assert again.run() == [200, 400, 800] and again.calls          # the removed one is solved again


@pytest.mark.parametrize("broken", [{200: MemoryError(), 400: MemoryError(), 800: MemoryError()},
                                    {800: MemoryError()}, {400: OSError(5, "Input/output error")},
                                    {400: RuntimeError("Not enough memory to factorise")}])
def test_memory_and_disk_errors_in_a_solve_are_not_statuses(tmp_path, broken):
    with pytest.raises(R.MachineFault):
        CatchAll(tmp_path, broken).run()
    assert not any(f.suffix == ".pkl" and b"Error" in f.read_bytes() for f in tmp_path.iterdir())


def test_a_numerical_failure_is_still_the_solver_business(tmp_path):
    run = CatchAll(tmp_path, {400: RuntimeError("Factor is exactly singular")})
    assert run.run()[1] == "RuntimeError: Factor is exactly singular"


@pytest.mark.parametrize("text", ["200 intervals: MemoryError: ", "OSError: [Errno 28] No space left on device"])
def test_a_fault_a_solver_recorded_itself_stops_the_part(text):
    rec = dict(solves=dict(main=dict(starts=[dict(start=1, iteration_converged=False, grid=25600, attempts=[text])])))
    with pytest.raises(R.MachineFault, match="machine fault"):
        R.refuse_faults(rec)
    R.refuse_faults(dict(attempts=["800 intervals: iteration did not converge"]))


# ------------------------------------------------------------------------------------- unfinished, correction, commit

def test_a_failed_iteration_below_the_finest_grid_is_unfinished(tmp_path, capsys):
    v = at(ANNULUS)
    coarse = dict(start=2, iteration_converged=False, grid=400, attempts=["invented"])
    root, out = make(tmp_path, {ANNULUS: record_row(ANNULUS, starts=[raw(1, ANNULUS, v), coarse])})
    refused(tmp_path, root, out, "stops after a failed iteration on 400 intervals", capsys)


@pytest.mark.parametrize("trace", [
    dict(finer_grids={"main": [dict(start=k, grids=[200, 400], values=[1.0, None], labels=[]) for k in (1, 2)]}),
    dict(finer_grids={"main": []})])
def test_a_missing_correction_is_refused_whenever_something_converged(trace):
    failed = [dict(start=k, iteration_converged=False, grid=25600, attempts=["tight"]) for k in (1, 2)]
    rec = record_row(ANNULUS, starts=failed, newton_correction={"main": None}, **trace)
    lacks = A.missing_labels(ROWS[ANNULUS], rec)
    assert ("newton_correction of main" in lacks) == bool(trace["finer_grids"]["main"])
    swept = [dict(t, ambient_sequence=[690.0]) for t in failed]
    assert "newton_correction of main" in A.missing_labels(ROWS[ANNULUS], record_row(ANNULUS, starts=swept))


def test_finer_grids_are_wanted_from_the_start_that_can_run():
    starts = [raw(1, ANNULUS, at(ANNULUS)), dict(start=2, iteration_converged=True, ambient_sequence=[1.0, 2.0])]
    rec = record_row(ANNULUS, starts=starts, newton_correction={"main": 1e-9}, newton_shift={"main": 0.0},
                     failed_checks=[])
    assert "finer_grids of main" in A.missing_labels(ROWS[ANNULUS], rec)
    rec["finer_grids"] = {"main": [dict(start=1, grids=[200, 400], values=[1.0, 1.0], labels=[])]}
    assert A.missing_labels(ROWS[ANNULUS], rec) == ""


def git(root, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@invalid", *args], cwd=root, check=True,
                   capture_output=True)


def test_a_source_that_differs_from_its_commit_is_refused(tmp_path):
    (tmp_path / "f.py").write_text("one\n")
    git(tmp_path, "init", "-q")
    git(tmp_path, "add", "f.py")
    git(tmp_path, "commit", "-qm", "x")
    assert R.committed(tmp_path, "f.py") == sha(tmp_path / "f.py") == AT_COMMIT(tmp_path, "HEAD", "f.py")
    assert AT_COMMIT(tmp_path, "0" * 40, "f.py") is None
    (tmp_path / "f.py").write_text("two\n")
    with pytest.raises(RuntimeError, match="differs from the checkout's HEAD"):
        R.committed(tmp_path, "f.py")


def test_record_of_an_edited_runner_or_another_commit_is_refused(tmp_path, capsys, monkeypatch):
    root, out = make(tmp_path)
    path = out / "sa_000.json"
    good = path.read_text()
    rec = json.loads(good)
    rec["provenance"]["tool_sha256"]["tools/b1d_run_rows.py"] = "0" * 64
    path.write_text(json.dumps(rec))
    refused(tmp_path, root, out, "tools/b1d_run_rows.py is not the committed file", capsys)
    path.write_text(good)
    monkeypatch.setattr(A, "at_commit", lambda root, commit, rel: "other")
    refused(tmp_path, root, out, "differs from the commit the record names", capsys)


# ------------------------------------------------------------------------------- held rows: published, and released

def publish_call(tmp_path, ans, run_dir=None, out="scores.md"):
    import b1d_publish as P
    (tmp_path / "publishes.jsonl").touch()
    return P.main([str(ans), "--run", str(run_dir or tmp_path), "--publish-log", str(tmp_path / "publishes.jsonl"),
                   "-o", str(tmp_path / out)])


@pytest.fixture
def one_model_may_be_published(monkeypatch):
    """most tests publish S-A alone; that S-A and k-omega go together has its own test."""
    import b1d_publish as P
    monkeypatch.setattr(P, "TOGETHER", ())


def publish(tmp_path, ans):
    assert publish_call(tmp_path, ans) == 0
    return (tmp_path / "scores.md").read_text()


def test_the_published_file_names_held_rows_above_the_tables(tmp_path, one_model_may_be_published):
    jets = [r for r in SCORED if ROWS[r]["family"] == "F7"]
    finer = dict(main=[dict(start=k, grids=[400, 3200], values=[1.0, None], labels=["finer grid failed"])
                       for k in (1, 2)])
    held_grids = dict(main=[dict(start=k, grids=[400, 3200], values=[0.00777123, None], labels=["finer grid failed"])
                            for k in (1, 2)])
    root, out = make(tmp_path, {F4[0]: record_row(F4[0], newton_correction={"main": 2e-5}, finer_grids=held_grids,
                                                  failed_checks=["start 1: invented check on 400"]),
                                ANNULUS: record_row(ANNULUS, finer_grids=finer)}, drop=jets)
    ans = tmp_path / "answers.json"
    assert A.main(["--records", str(out), "--model", "sa", "--wall-root", str(root), "--wall-only", "-o",
                   str(ans)]) == 0
    text = publish(tmp_path, ans)
    above = text[:text.index("\n# B1D scores")]
    assert above.startswith("# B1D published scores (wall-bounded 1-D; wall rows only; partial: F4, F7 left out; "
                            "1 rows held)")
    assert f"- {F4[0]} [S-A]: **held**" in above and "correction main 2e-05" in above
    assert sha(next(p for p in out.glob("*.json") if F4[0] in p.read_text())) in above
    assert "F4 transpiration [S-A]: 1 rows held" in above
    assert "F7 free shear [S-A]: 5 rows free shear not solved (wall rows alone)" in above
    assert f"{ANNULUS} [S-A] main start 1: finer grid failed" in above and "NOT IN THE RUN LIST" in above
    assert "## Every grid's value" in text
    assert "0.00777123" not in text and f"{F4[0]} [sa] main start" not in text          # nothing of a held row's values
    assert f"{F4[0]} [S-A] start 1: invented check on 400" in above
    blind = json.loads(Path(f"{ans}.held_blind.json").read_text())["held"]
    assert [b["row"] for b in blind] == [F4[0]] and blind[0]["held_solves"] == ["main"]
    assert blind[0]["record_sha256"] == sha(next(p for p in out.glob("*.json") if F4[0] in p.read_text()))
    raw_text = Path(f"{ans}.held_blind.json").read_text()
    row = ROWS[F4[0]]
    for secret in ("values", "value_tight", "value_centre", '"w"', "nut_max", "0.00777123", repr(at(F4[0])),
                   repr(row["value_centre"])):
        assert secret not in raw_text, secret
    notes = Path(f"{ans}.notes.json")
    ans.write_text(ans.read_text() + " ")
    import b1d_publish as P
    assert publish_call(tmp_path, ans, out="x.md") == 2 and notes.exists()


def rulings(tmp_path, *entries):
    path = tmp_path / "rulings.json"
    path.write_text(json.dumps(dict(rulings=list(entries))))
    return path


@pytest.mark.parametrize("verdict, status, shift", [("accept", "pass", 0.099), ("unconverged", "unconverged", 0.1),
                                                    ("unconverged", "unconverged", "inf")])
def test_a_held_row_is_released_by_a_ruling_about_its_record(tmp_path, verdict, status, shift, one_model_may_be_published):
    root, out = make(tmp_path, {F4[0]: record_row(F4[0], newton_correction={"main": 2e-5},
                                                  newton_shift={"main": shift})})
    record = next(p for p in out.glob("*.json") if F4[0] in p.read_text())
    entry = dict(row=F4[0], model="sa", solve="main", record_sha256=sha(record), ruling=verdict,
                 report="reports/turbmom_ops/judge/b1d_row_runner_audit.md")
    ans = tmp_path / "answers.json"
    argv = ["--records", str(out), "--model", "sa", "--wall-root", str(root), "--free-root", str(root), "-o", str(ans)]
    assert A.main(argv + ["--rulings", str(rulings(tmp_path, entry))]) == 0
    result = S.build(S.read_answers(ans), ROWS)
    assert row_of(result, F4[0])["status"] == status
    text = publish(tmp_path, ans)
    assert f"main: {verdict} (correction 2e-05" in text and "## Held rows: 0" in text


@pytest.mark.parametrize("change, why", [
    (dict(ruling="unconverged"), "but the recorded shift is 0.0"),
    (dict(record_sha256="0" * 64), "about another record"), (dict(solve="rough"), "not held"),
    (dict(ruling="maybe"), "accept or unconverged"), (dict(report="no/such.md"), "not in the repository")])
def test_a_ruling_that_does_not_fit_is_refused(tmp_path, capsys, change, why):
    root, out = make(tmp_path, {F4[0]: record_row(F4[0], newton_correction={"main": 2e-5})})
    record = next(p for p in out.glob("*.json") if F4[0] in p.read_text())
    entry = dict(row=F4[0], model="sa", solve="main", record_sha256=sha(record), ruling="accept",
                 report="reports/turbmom_ops/judge/b1d_row_runner_audit.md")
    entry.update(change)
    ans = tmp_path / "answers.json"
    assert A.main(["--records", str(out), "--model", "sa", "--wall-root", str(root), "--free-root", str(root),
                   "--rulings", str(rulings(tmp_path, entry)), "-o", str(ans)]) == 2 and not ans.exists()
    assert why in capsys.readouterr().err


def test_answers_carry_the_hash_of_each_record(tmp_path):
    root, out = make(tmp_path)
    code, ans = run(tmp_path, root, out)
    answers = json.loads(ans.read_text())["answers"]
    assert code == 0 and {a["provenance"]["script"].split("record sha256:")[1].split(";")[0] for a in answers} \
        == {sha(p) for p in out.glob("*.json")}


def test_a_changed_adapter_needs_new_answers_and_no_new_solve(tmp_path, monkeypatch, capsys,
                                                              one_model_may_be_published):
    root, out = make(tmp_path)
    code, ans = run(tmp_path, root, out)
    assert json.loads(ans.read_text())["answers"][0]["provenance"]["script"].endswith(A.tool_stamp())
    records = {p.name: p.read_bytes() for p in out.glob("*.json")}
    changed = A.tool_stamp().replace("sha256:", "sha256:0", 1)
    monkeypatch.setattr(A, "tool_stamp", lambda: changed)
    assert publish_call(tmp_path, ans) == 2
    assert "no row is solved again" in capsys.readouterr().err
    assert run(tmp_path, root, out)[0] == 0 and publish_call(tmp_path, ans) == 0
    assert records == {p.name: p.read_bytes() for p in out.glob("*.json")}


def test_an_empty_or_missing_run_list_is_refused(tmp_path, capsys):
    root, out = make(tmp_path)
    ans = tmp_path / "answers.json"
    argv = ["--records", str(out), "--model", "sa", "--wall-root", str(root), "--free-root", str(root), "-o", str(ans)]
    for bad in ("", str(tmp_path / "no.jsonl")):
        assert A.main(argv + ["--ledger", bad]) == 2 and "no run list" in capsys.readouterr().err
        for command in ("start", "shard", "part", "merge"):
            with pytest.raises(SystemExit, match="no run list"):
                R.main([command, "--out", str(tmp_path / "o"), "--run-rows", "--ledger", bad])
        with pytest.raises(A.AdapterError, match="no run list"):
            R.run_part(type("A", (), dict(out=str(tmp_path / "o"), ledger=bad)), "wall", "sa", 0)
    assert not ans.exists() and not (tmp_path / "o").exists() and not (tmp_path / "no.jsonl").exists()


def hold(path):
    """take the lock a running part holds."""
    import fcntl
    path.parent.mkdir(exist_ok=True)
    held = open(path, "ab")                                                 # noqa: SIM115  closed by the caller
    fcntl.flock(held, fcntl.LOCK_EX)
    return held


def test_a_model_with_a_part_running_is_left_out_whole(tmp_path, capsys, one_model_may_be_published):
    d = tmp_path / "d"
    d.mkdir()
    root, out = make(d, models=("sa", "sst"))
    (tmp_path / "list").touch()
    ans, text = tmp_path / "answers.json", tmp_path / "scores.md"
    lock = d / "running" / "sst_wall_000.lock"
    lock.parent.mkdir()
    lock.touch()
    assert A.running_parts(d) == []                                     # a file left by a finished or killed part
    assert run(tmp_path, root, out, ("sa", "sst"))[0] == 0
    assert set(json.loads(ans.read_text())["columns"]) == {"S-A", "SST"} and publish_call(tmp_path, ans, d) == 0
    held = hold(lock)
    assert A.running_models(d) == {"sst"}
    assert publish_call(tmp_path, ans, d) == 2 and "are running" in capsys.readouterr().err
    assert run(tmp_path, root, out, ("sa", "sst"))[0] == 0
    doc = json.loads(ans.read_text())
    assert set(doc["columns"]) == {"S-A"} and {a["column"] for a in doc["answers"]} == {"S-A"}
    assert publish_call(tmp_path, ans, d) == 0
    lines = text.read_text().split("\n")
    assert "**SST: still running, not shown.**" in lines[:8] and "**k-omega 2006: not finished, not shown.**" in lines[:8]
    assert run(tmp_path, root, out, ("sst",))[0] == 2
    assert "every model named has a part still running" in capsys.readouterr().err
    merge = ["merge", "--out", str(tmp_path / "all"), str(d), "--ledger", str(tmp_path / "list")]
    assert R.main(merge) == 0 and A.running_models(tmp_path / "all") == {"sst"}
    assert run(tmp_path, root, tmp_path / "all" / "records", ("sa", "sst"))[0] == 0
    assert set(json.loads(ans.read_text())["columns"]) == {"S-A"}
    held.close()
    assert R.main(merge) == 0 and A.running_models(tmp_path / "all") == set()
    assert run(tmp_path, root, out, ("sa",))[0] == 0 and publish_call(tmp_path, ans, d) == 0
    assert "**SST: left out by choice, not shown.**" in text.read_text()
    assert str(tmp_path) not in Path(f"{ans}.notes.json").read_text()       # no local path in what is committed


def test_a_moved_run_directory_does_not_hide_a_running_part(tmp_path, capsys, one_model_may_be_published):
    d = tmp_path / "d"
    d.mkdir()
    root, out = make(d)
    assert run(tmp_path, root, out)[0] == 0
    ans = tmp_path / "answers.json"
    assert publish_call(tmp_path, ans, d) == 0
    d.rename(tmp_path / "moved")
    moved = tmp_path / "moved"
    assert publish_call(tmp_path, ans, d) == 2 and "not the directory" in capsys.readouterr().err
    held = hold(moved / "running" / "sa_wall_000.lock")                    # a lock in the directory, where it now is
    assert publish_call(tmp_path, ans, moved) == 2 and "are running" in capsys.readouterr().err
    held.close()
    (moved / "running" / "sa_wall_000.lock").unlink()
    run_id = (moved / "out_id").read_text().strip()
    everywhere = A.global_lock(run_id, "sa")                                # and the one a part holds outside it
    everywhere.touch()
    with open(everywhere, "rb") as held:
        import fcntl
        fcntl.flock(held, fcntl.LOCK_SH)
        assert publish_call(tmp_path, ans, moved) == 2 and "are running" in capsys.readouterr().err
    assert publish_call(tmp_path, ans, moved) == 0
    everywhere.unlink()


def test_a_part_holds_both_locks_while_it_solves(tmp_path, monkeypatch):
    seen = []
    monkeypatch.setattr(R, "part_rows", lambda *a: [ANNULUS])
    monkeypatch.setattr(R, "provenance", lambda root, solver: dict(source_sha256={}))

    def solve(*a, **k):
        seen.append(A.running_models(tmp_path / "a"))
        seen.append(A.running_models(tmp_path / "nowhere", [R.out_id(tmp_path / "a")]))
        return {ANNULUS: record_row(ANNULUS)}

    monkeypatch.setattr(R, "wall_part", solve)
    R.run_part(part_args(tmp_path, "a"), "wall", "sa", 0)
    assert seen == [{"sa"}, {"sa"}] and A.running_models(tmp_path / "a", [R.out_id(tmp_path / "a")]) == set()
    A.global_lock(R.out_id(tmp_path / "a"), "sa").unlink()


def test_s_a_and_k_omega_are_published_together_and_every_call_is_listed(tmp_path, capsys):
    root, out = make(tmp_path, models=("sa", "kw"))
    ans = tmp_path / "answers.json"
    for alone in ("sa", "kw"):
        assert run(tmp_path, root, out, (alone,))[0] == 0
        assert publish_call(tmp_path, ans) == 2 and "published together" in capsys.readouterr().err
        assert not (tmp_path / "scores.md").exists()
    assert run(tmp_path, root, out, ("sa", "kw"))[0] == 0 and publish_call(tmp_path, ans) == 0
    calls = [json.loads(x) for x in (tmp_path / "publishes.jsonl").read_text().splitlines()]
    assert [(c["models"], c["result"]) for c in calls] == [(["sa"], "refused"), (["kw"], "refused"),
                                                           (["sa", "kw"], "done")]
    assert all(c["time"] and c["commit"] for c in calls)
    text = (tmp_path / "scores.md").read_text()
    tail = text[text.index("## Every publish call"):]
    assert tail.count(": refused (") == 2 and tail.count(": done") == 1 and str(tmp_path) not in text
    import b1d_publish as P
    assert P.main([str(ans), "--run", str(tmp_path), "--publish-log", str(tmp_path / "no"), "-o",
                   str(tmp_path / "y.md")]) == 2 and not (tmp_path / "no").exists()


def test_the_accidental_run_shows_as_an_earlier_solve_with_one_sentence_at_the_top(tmp_path, capsys,
                                                                             one_model_may_be_published):
    listed = (ROOT / A.RUN_LIST).read_text().splitlines()
    # The accidental run's own lines only: the official run of the same day also names it, as the run it repeats.
    imported = [x for x in listed if json.loads(x)["out"] == A.ACCIDENT]
    assert len(imported) == 52
    root, out = make(tmp_path)
    mine = [dict(event="written", model=json.loads(p.read_text())["model"], rows=list(json.loads(p.read_text())["rows"]),
                 out="official", time="later", record_sha256=sha(p), repeat_of=A.ACCIDENT, reason="scored run")
            for p in out.glob("*.json")]
    (tmp_path / "list.jsonl").write_text("\n".join(imported + [json.dumps(e) for e in mine]) + "\n")
    ans = tmp_path / "answers.json"
    assert A.main(["--records", str(out), "--model", "sa", "--wall-root", str(root), "--free-root", str(root),
                   "--ledger", str(tmp_path / "list.jsonl"), "-o", str(ans)]) == 0
    text = publish(tmp_path, ans)
    head = text[:text.index("\n# B1D scores")]
    assert f"by accident (run {A.ACCIDENT};" in "".join(head.split("\n")[:9])
    assert f"- {FIRST} [S-A], record used" in head and f"run {A.ACCIDENT} at" in head


def test_sink_rows_with_a_failed_check_and_different_accepted_grids_are_held(tmp_path, capsys):
    pair = sorted(r for r in SCORED if ROWS[r]["flow"] == "sink_flow"
                  and ROWS[r]["case_inputs"]["K"] == ROWS[SINK]["case_inputs"]["K"])
    assert {ROWS[r]["quantity"] for r in pair} == {"Re_theta", "H"}
    later = record_row(pair[1], failed_checks=["start 1: ambient step 2 failed to iterate at 200 intervals"])
    for t in later["solves"]["main"]["starts"]:
        t["grids"] = [800, 1600]
    first = record_row(pair[0], failed_checks=list(later["failed_checks"]))
    for failed, grids_differ, held in ((True, True, True), (False, True, False), (True, False, False)):
        a, b = json.loads(json.dumps(first)), json.loads(json.dumps(later))
        if not failed:
            a["failed_checks"], b["failed_checks"] = [], []
        if not grids_differ:
            for t, u in zip(b["solves"]["main"]["starts"], a["solves"]["main"]["starts"]):
                t["grids"] = u["grids"]
        records = {(pair[0], "sa"): (a, {}, "x"), (pair[1], "sa"): (b, {}, "y")}
        got = A.held_rows(records, ROWS)
        assert got == ({(r, "sa"): {"main": A.AMBIENT_HELD} for r in pair} if held else {}), (failed, grids_differ)
        assert not held or A.AMBIENT_HELD in A.held_notes(got)
    rulings = {(r, "sa", "main"): dict(row=r, model="sa", solve="main", record_sha256=h, ruling="accept", report="x")
               for r, h in ((pair[0], "x"), (pair[1], "y"))}
    records = {(pair[0], "sa"): (dict(first, newton_shift={"main": 0.0}), {}, "x"),
               (pair[1], "sa"): (dict(later, newton_shift={"main": 0.0}), {}, "y")}
    assert A.ruled(records, ROWS, rulings)[1] == {}                        # the judge releases it


def test_start_takes_the_models_to_solve_and_has_no_default(tmp_path, monkeypatch):
    for argv in (["start"], ["shard", "--shard", "1/4"]):
        with pytest.raises(SystemExit, match="no default"):
            R.main([*argv, "--out", str(tmp_path), "--run-rows", "--wall-only"])
    assert not list(tmp_path.iterdir())
    plan = [("wall", 0, ["channel.Ub.Re186"]), ("wall", 1, ["curved_channel.x"])]
    monkeypatch.setattr(R, "plan", lambda rows, root: plan)
    monkeypatch.setattr(R.S, "load_rows", lambda: {"channel.Ub.Re186": {"flow": "channel"},
                                                  "curved_channel.x": {"flow": "curved_channel"}})
    args = type("A", (), dict(v1=False, wall_root="x", machine="1/1", wall_only=True, model=["sa", "kw"]))
    assert {p[0] for p in R.all_parts(args)} == {"sa", "kw"} and len(R.all_parts(args)) == 4
    assert R.slow_set(args) == set()                                      # no SST, no shard kept for it
    launched = []
    monkeypatch.setattr(R.subprocess, "run", lambda cmd, **k: launched.append(cmd))
    (tmp_path / "list").touch()
    R.main(["start", "--model", "sa", "kw", "--wall-only", "--out", str(tmp_path / "o"), "--ledger",
            str(tmp_path / "list"), "--run-rows"])
    assert len(launched) == 4
    for cmd in launched:
        i = cmd.index("--model")
        assert cmd[i:i + 3] == ["--model", "sa", "kw"] and "sst" not in cmd


def test_the_blind_file_holds_no_text_of_the_solver(tmp_path):
    secret = "value 86.90 vs 79.0"
    stuck = [raw(1, F4[0], at(F4[0])),
             dict(start=2, iteration_converged=False, grid=25600,
                  attempts=[f"200 intervals: {secret}",
                            f"start 2: ambient value 3 failed to iterate at 400 intervals {secret}", secret])]
    checks = [f"start 1: tighter tolerance failed to iterate at 400 intervals: {secret}",
              f"start 2, 800 intervals, doubled domain on 1600: {secret}", "start 1: level 0 on 100 intervals",
              f"start 9: {secret} on 8690 intervals",
              "start 1: ambient step 3 failed to iterate at 400 intervals",          # the wall solver's texts
              f"start 2: doubled domain failed to iterate, check of the grid of 800 intervals: {secret}"]
    root, out = make(tmp_path, {F4[0]: record_row(F4[0], starts=stuck, newton_correction={"main": 2e-5},
                                                  failed_checks=checks)})
    code, ans = run(tmp_path, root, out)
    assert code == 0
    text = Path(f"{ans}.held_blind.json").read_text()
    assert "86.90" not in text and "8690" not in text
    row = json.loads(text)["held"][0]
    assert row["failed_checks"] == [dict(solve=None, start=1, grid=400, kind="tighter tolerance"),
                                    dict(solve=None, start=2, grid=800, kind="doubled domain"),
                                    dict(solve=None, start=1, grid=100, kind="level 0"),
                                    dict(solve=None, start=None, grid=None, kind="grid"),
                                    dict(solve=None, start=1, grid=400, kind="ambient"),
                                    dict(solve=None, start=2, grid=800, kind="doubled domain")]
    assert row["solves"]["main"][1]["attempts"] == [dict(solve="main", start=None, grid=200, kind="grid"),
                                                    dict(solve="main", start=2, grid=400, kind="ambient"),
                                                    dict(solve="main", start=None, grid=None, kind="other")]


def with_free_lines(tmp_path, key, head, row, serr):
    """the invented checkout with one more block in a manufactured log."""
    root, out = make(tmp_path, models=("kw", "sst"))
    path = root / A.FREE_LOGS[key]
    lines = path.read_text().split("\n")
    end = next(i for i, x in enumerate(lines) if x.startswith("failed:"))
    lines[end:end + 1] = ([head] if head else []) + [row, f"failed: {int('FAIL' in row)}"]
    path.write_text("\n".join(lines))
    if not serr:
        (root / A.FREE_LOGS["serr"]).unlink()
    return root, out


BAD3 = "   f   err400 1 err800 1 err1600 1  order  1.00  fitted  1.00  FAIL"


@pytest.mark.parametrize("key, head, row, serr, column, barred", [
    ("mms3", "plane_jet kw high", BAD3, True, "k-omega 2006", False),       # a ruled line
    ("mms3", "plane_jet kw high", BAD3, False, "k-omega 2006", True),       # ... its condition not yet met
    ("mms3", "plane_wake sst high", BAD3, False, "SST", False),             # no such condition for SST
    ("mms3", "plane_jet kw low", BAD3, True, "k-omega 2006", True),         # not on the list
    ("mms3", "plane_jet sst high", BAD3, True, "SST", True),
    ("mms3", "plane_jet kw high  (NOT CONVERGED on n=400)", BAD3, True, "k-omega 2006", True),
    ("mms", None, "plane_jet  kw  k  1 1 1 1  order  2.00 FAIL", True, "k-omega 2006", True),
    ("mms_limiters", "plane_jet kw high  limiter fraction of domain []",
     "   f   err 1 1 1 1  order  0.50  FAIL", True, "k-omega 2006", False)])   # superseded by mms3
def test_only_the_ruled_fail_lines_bar_no_row(tmp_path, key, head, row, serr, column, barred, one_model_may_be_published):
    root, out = with_free_lines(tmp_path, key, head, row, serr)
    code, ans = run(tmp_path, root, out, ("kw", "sst"))
    assert code == 0
    flow = (head or row).split()[0]
    check = json.loads(ans.read_text())["columns"][column]["section8"][flow]["manufactured"]
    assert check["result"] == ("fail" if barred else "pass")
    text = publish(tmp_path, ans)
    listed = f"- {flow} {(head or row).split()[1]} " in text[:text.index("\n# B1D scores")]
    assert listed == (key != "mms_limiters" and (not barred))


def test_a_free_log_is_tied_to_the_constants_not_to_the_hash_of_b1d(tmp_path):
    root = fake_root(tmp_path / "root")
    code = root / A.WALL_CODE
    assert set(A.constants_of(ROOT / A.WALL_CODE)) == set(A.FREE_CONSTANTS) if (ROOT / A.WALL_CODE).is_file() else True
    code.write_text(code.read_text() + "# a change that touches no constant\n")
    assert A.tagged(root, A.FREE_LOGS["exact"], *A.FREE_TAG)
    log = root / A.FREE_LOGS["exact"]
    text = log.read_text()
    log.write_text(text.replace("; b1d constants ", "; b1d.py constants "))       # the wording the solver writes
    assert A.tagged(root, A.FREE_LOGS["exact"], *A.FREE_TAG)
    log.write_text(text)
    code.write_text(code.read_text().replace("0.1355", "0.1356"))
    with pytest.raises(A.AdapterError, match="made with CB1=0.1355"):
        A.tagged(root, A.FREE_LOGS["exact"], *A.FREE_TAG)
    lines = (root / A.FREE_LOGS["exact"]).read_text().split("\n")
    lines[0] = lines[0].split("; b1d constants")[0] + "]"
    (root / A.FREE_LOGS["exact"]).write_text("\n".join(lines))
    with pytest.raises(A.AdapterError, match="does not give the constants"):
        A.tagged(root, A.FREE_LOGS["exact"], *A.FREE_TAG)


def test_a_missing_set_of_fields_is_not_done(tmp_path):
    root, out = make(tmp_path)
    path = root / A.FREE_LOGS["mms3"]
    path.write_text(path.read_text().replace("plane_jet kw partial", "round_wake kw partial"))
    logs = A.read_logs(root, root)
    assert A.section8(logs, "plane_jet", "kw")["manufactured"]["result"] == "not done"
    assert A.section8(logs, "plane_jet", "sa")["manufactured"]["result"] == "pass"


# ------------------------------------------------------------------------------------------- not run: machine fault

@pytest.mark.parametrize("last", [dict(event="failed", fault=True, error="MachineFault: invented"),
                                  dict(event="start")])
def test_a_row_lost_to_a_machine_fault_is_named_not_silently_missing(tmp_path, capsys, last, one_model_may_be_published):
    root, out = make(tmp_path, drop=(F4[1],))
    event = dict(model="sa", rows=[F4[1]], out="x", **last)
    ans = tmp_path / "answers.json"
    argv = ["--records", str(out), "--model", "sa", "--wall-root", str(root), "--free-root", str(root),
            "--ledger", str(tmp_path / "list.jsonl"), "-o", str(ans)]
    (tmp_path / "list.jsonl").write_text(json.dumps(event) + "\n")
    assert A.main(argv) == 0
    text = publish(tmp_path, ans)
    assert "1 rows not run: machine fault" in text and f"- {F4[1]} [S-A]: " in text
    assert "F4 transpiration [S-A]: 1 rows not run: machine fault" in text
    (tmp_path / "list.jsonl").write_text(json.dumps(dict(event, event="failed", fault=False)) + "\n")
    assert A.main(argv) == 2 and "no record" in capsys.readouterr().err          # any other failure: still refused


# ------------------------------------------------------------------------------------------- the run list, one solve

def part_args(tmp_path, out, **kw):
    (tmp_path / "runs.jsonl").touch()
    return type("A", (), dict(v1=False, wall_root="x", free_root="x", out=str(tmp_path / out),
                              ledger=str(tmp_path / "runs.jsonl"), **kw))


def test_a_row_is_not_solved_twice_without_naming_the_first_run(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "part_rows", lambda *a: [ANNULUS])
    monkeypatch.setattr(R, "provenance", lambda root, solver: dict(source_sha256={}))
    monkeypatch.setattr(R, "wall_part", lambda *a, **k: {ANNULUS: record_row(ANNULUS)})
    R.run_part(part_args(tmp_path, "a"), "wall", "sa", 0)
    first = R.out_id(tmp_path / "a")
    rec = json.loads(R.part_path(tmp_path / "a", "sa", "wall", 0).read_text())
    assert rec["run"]["attempt"] == 1 and rec["run"]["out"] == first and rec["run"]["machine"]
    for args in (part_args(tmp_path, "b"), part_args(tmp_path, "b", repeat_of="nope", reason="x"),
                 part_args(tmp_path, "b", repeat_of=first, reason=" ")):
        with pytest.raises(SystemExit, match="was solved before"):
            R.run_part(args, "wall", "sa", 0)
    R.part_path(tmp_path / "a", "sa", "wall", 0).unlink()                 # a deleted record counts as solved too
    with pytest.raises(SystemExit, match="was solved before"):
        R.run_part(part_args(tmp_path, "a"), "wall", "sa", 0)
    R.run_part(part_args(tmp_path, "b", repeat_of=first, reason="invented reason"), "wall", "sa", 0)
    events = A.read_runs([tmp_path / "runs.jsonl"])
    assert [e["event"] for e in events] == ["start", "written", "start", "written"]
    assert events[-1]["repeat_of"] == first and events[-1]["reason"] == "invented reason"
    entry = (record_row(ANNULUS), {}, events[-1]["record_sha256"])
    notes = A.publish_notes({(ANNULUS, "sa"): entry}, ROWS, ["sa"], False, {}, [], events)
    assert len(notes["repeats"][0]["runs"]) == 2 and not notes["not_in_run_list"]


def test_a_failed_part_is_listed_and_can_be_done_again_without_deleting_a_log(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "part_rows", lambda *a: [ANNULUS])
    monkeypatch.setattr(R, "provenance", lambda root, solver: dict(source_sha256={}))

    def broken(*a, **k):
        raise R.MachineFault("invented fault")

    monkeypatch.setattr(R, "wall_part", broken)
    with pytest.raises(R.MachineFault):
        R.run_part(part_args(tmp_path, "a"), "wall", "sa", 0)
    assert not R.part_path(tmp_path / "a", "sa", "wall", 0).exists()
    monkeypatch.setattr(R, "wall_part", lambda *a, **k: {ANNULUS: record_row(ANNULUS)})
    R.run_part(part_args(tmp_path, "a"), "wall", "sa", 0)
    events = A.read_runs([tmp_path / "runs.jsonl"])
    assert [(e["event"], e["attempt"]) for e in events] == [("start", 1), ("failed", 1), ("start", 2), ("written", 2)]
    assert events[1]["fault"] and events[2]["repeat_after_fault"]
    monkeypatch.setattr(R, "shard_parts", lambda args, k, n: [("sa", "wall", 1)])
    args = type("A", (), dict(jobs=4, wall_only=True, v1=False, model=["sa"]))
    (tmp_path / "shard1of4-wall-sa.log").write_text("x\nDONE exit 1\n")
    assert R.shard_log(args, tmp_path, 1)[1].name == "shard1of4-wall-sa.a2.log"
    args.wall_only = False                                      # the free parts are not hidden behind a wall-only log
    assert R.shard_log(args, tmp_path, 1)[1].name == "shard1of4-sa.log"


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


FAULTS = """
import sys, json, pickle
from pathlib import Path
sys.path.insert(0, 'tools')
import b1d_run_rows as R
b1d = R.load(sys.argv[1], 'b1d')
case = json.loads((Path(sys.argv[1]) / 'reports/turbmom_ops/b1d/solver_cases.json').read_text())['cases']['channel']
fault, saved = sys.argv[2], Path(sys.argv[3])
real, write = b1d.solve, Path.write_bytes
if fault.startswith('memory'):
    def solve(su, model, n, *a, **k):
        if fault == 'memory' or n == 800:
            raise MemoryError()
        return real(su, model, n, *a, **k)
    b1d.solve = solve
if fault == 'disk':
    def full(self, data):
        raise OSError(28, 'No space left on device')
    Path.write_bytes = full
R.save_solves(b1d, saved)
try:
    r = b1d.records(case, 'sa', 1.0, {'Ub_plus': lambda v: 1e-3 * abs(v)}, finer={})
    print('record', r['Ub_plus']['main']['iteration_converged'])
except R.MachineFault as exc:
    print('fault', str(exc)[:80])
"""


@pytest.mark.skipif(not has(WALL_ROOT, "b1d.py"), reason="wall solver not checked out")
def test_the_real_wall_solver_lets_every_fault_through(tmp_path):
    def play(fault):
        return subprocess.run([sys.executable, "-c", FAULTS, str(WALL_ROOT), fault, str(tmp_path / "s")], cwd=ROOT,
                              capture_output=True, text=True, check=True, timeout=600).stdout.split()[:2]

    assert play("disk")[0] == "fault" and play("memory")[0] == "fault" and play("memory800")[0] == "fault"
    assert play("none") == ["record", "True"]
    for f in (tmp_path / "s").glob("*.pkl"):
        f.write_bytes(f.read_bytes()[:-9])
    assert play("none")[0] == "fault"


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
    serr = tmp_path / "free" / A.FREE_LOGS["serr"]           # still to come: an invented stand-in, tagged
    if not serr.is_file():
        serr.write_text("invented\n")
    for sub in ("wall", "free"):
        for rel in [*(A.WALL_LOGS.values() if sub == "wall" else A.FREE_LOGS.values()),
                    *(f"validation/turbmom_b1d_sweep_{g}.log" for g in A.SWEEP_LOGS if sub == "wall")]:
            files = [*A.WALL_TAG, A.WALL_SECOND] if sub == "wall" else [*A.FREE_TAG, A.FREE_SECOND]
            lines = (tmp_path / sub / rel).read_text().split("\n")
            lines[0] = lines[0].split(" [solver ")[0] + tag(tmp_path / sub, *files)
            (tmp_path / sub / rel).write_text("\n".join(lines))
    logs = A.read_logs(tmp_path / "wall", tmp_path / "free")
    met = {(x["flow"], x["model"], x["fields"], x["quantity"]) for x in logs["ruled_fails"]}
    assert met == A.FREE_RULED_FAILS and len(met) == 21                  # the report's lines, all and no other
    for flow in ("plane_jet", "round_jet", "plane_wake", "mixing_layer"):
        for model in A.MODELS:
            assert A.section8(logs, flow, model)["manufactured"]["result"] == "pass", (flow, model)
    for flow in sorted({r["flow"] for r in ROWS.values()}):
        for model in A.MODELS:
            sec = A.section8(logs, flow, model)
            assert sec["laminar"]["result"] != "not done" and sec["manufactured"]["result"] != "not done"
            diff = A.second_code(logs, flow, model)
            if flow in ("channel", "pipe", "couette"):
                assert diff is not None
