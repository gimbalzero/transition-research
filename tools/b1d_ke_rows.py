#!/usr/bin/env python3
"""Solve the B1D rows with the further yardstick "ke" (Launder-Sharma; reports/turbmom_ops/b1d/baseline_ke.md).

    python tools/b1d_ke_rows.py plan
    python tools/b1d_ke_rows.py start --out DIR --free-root R2                # trial: off-row stand-ins
    python tools/b1d_ke_rows.py start --out DIR --free-root R2 --run-rows     # the rows: needs permission
    python tools/b1d_ke_rows.py part --solver wall --index 0 --out DIR [--run-rows]

Without --run-rows every command runs on stand-in rows of off-row cases.  With it, a frozen row is solved only with the
permission of the launch: the same file, lock and frozen-row recognition as tools/b1d_run_rows.py (imported, not
edited), which must name this checkout, its commit, the model "ke" and the output directory.  R2 is a checkout that
holds src/turbmom/b1d_free.py (not needed once that solver is merged).  Records go to DIR/ke_records/ with their own
run list: nothing here is a record the frozen adapter or publisher reads.

Beside every row solved in r (pipe, annulus, rotating pipe, curved channel, supersonic pipe) the value with the tensor
form of E is solved and stored ("e_tensor"): printed, never scored.  Sink rows store the accepted ambient level and, from
six reductions on, the floor test at that level.  Rough walls are recorded as "cannot run".  Nothing here compares a
solution with a centre or a band.  Injection/suction (F4) is held back (HELD_BACK) and never solved here.
"""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import importlib.util
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_run_rows as R  # noqa: E402  the lock, the frozen rows, the run list, the saved solves, the free part
import b1d_score as S  # noqa: E402
from b1d_adapter import RUN_LIST, AdapterError, ledger_of, missing_labels, out_id, read_runs, scrub, unfinished_starts  # noqa: E402

MODEL = "ke"
COLUMN = "Launder-Sharma k-epsilon"
FORMAT = "b1d-ke-1"
LEDGER = "reports/turbmom_ops/b1d/ke_runs.jsonl"                  # append-only; committed with the values
OWN_WALL, OWN_FREE, OWN_TOOL = "src/turbmom/b1d_ke.py", "src/turbmom/b1d_ke_free.py", "tools/b1d_ke_rows.py"
NO_FORM = "no defined form"
R_FLOWS = ("pipe", "annulus", "rotating_pipe", "curved_channel", "compressible_pipe")     # solved in r
# Taken out of the launch (coordinator, 2026-12-22) until the cause of the first code's grid drift with transpiration is
# known (baseline_ke.md section 12): these rows are not solved and read "not run".
HELD_BACK = ("F4",)
AMBIENT_FLOOR_TEST = 6                                            # reductions from which k outside is below the floor

# off-row stand-ins: (family, flow as in the row files, case_inputs, {quantity group: (quantity, guess for the start)})
TRIAL = (("F1", "channel", {"Re_tau": 700}, {"channel.Ub": ("Ub+", 20.0)}),
         ("F1", "annulus_axial", {"alpha": 0.3, "R_b": 8000},
          {"annulus_axial.Cf_inner": ("Cf", 0.0070), "annulus_axial.Cf_outer": ("Cf", 0.0062)}),
         ("F3", "curved_channel", {"Re_b": 15000, "r_c_over_H": 8.0},
          {"curved_channel.Cf_convex": ("Cf", 0.0055), "curved_channel.Cf_concave": ("Cf", 0.0065)}),
         ("F5", "rough_wall", {"r_over_k": 45, "Re_D": 500000}, {"rough_wall.lambda": ("lambda", 0.03)}),
         ("F8", "sink_flow", {"K": 2.0e-6}, {"sink_flow.Re_theta": ("Re_theta", 450.0), "sink_flow.H": ("H", 1.55)}))


def trial_rows():
    rows = {}
    for n, (family, flow, inputs, values) in enumerate(TRIAL):
        for group, (quantity, centre) in values.items():
            rid = f"trial{n}.{group}"
            rows[rid] = dict(row_id=rid, family=family, flow=flow, flow_kind="sink" if flow == "sink_flow" else "wall",
                             quantity=quantity, quantity_group=group,
                             value_unit="fraction of the centre", value_centre=centre, w=0.05,
                             case_inputs=dict(inputs), parameters={}, scored=False)
    rows["trialF.mixing_r03"] = dict(row_id="trialF.mixing_r03", family="F7", flow="mixing_r03", flow_kind="free",
                                     quantity="S", quantity_group="S", value_unit="fraction of the centre",
                                     value_centre=0.07, w=0.05, case_inputs={}, parameters={}, scored=False)
    return rows


def the_rows(run_rows):
    if run_rows:
        return S.load_rows()
    rows = trial_rows()
    frozen = [i for i, r in rows.items() if R.is_frozen(i, r)]
    if frozen:
        raise SystemExit(f"refused: trial stand-ins with the inputs of frozen rows: {', '.join(frozen)}")
    return rows


def cases(rows):
    """wall cases: [(case with its starting guess, [rows])], grouped as the solver's row map groups them."""
    rows_map = R.load(ROOT, "b1d_rows_map")
    groups = {}
    for row in rows.values():
        if row["family"] != "F7" and row["family"] not in HELD_BACK:
            case = rows_map.case_inputs(row)
            groups.setdefault(json.dumps(case, sort_keys=True), (case, []))[1].append(row)
    return [(dict(case, **rows_map.start_guess(case, {rows_map.quantity_key(r): r["value_centre"] for r in group})),
             group) for case, group in groups.values()]


def free_ids(rows):
    return [i for i, r in rows.items() if r["family"] == "F7"]


def parts(args):
    """[(solver, index)]."""
    rows = the_rows(args.run_rows)
    out = [("wall", i) for i in range(len(cases(rows)))]
    return out + ([] if args.wall_only else [("free", i) for i in range(len(free_ids(rows)))])


def part_ids(args, solver, index):
    rows = the_rows(args.run_rows)
    return [r["row_id"] for r in cases(rows)[index][1]] if solver == "wall" else [free_ids(rows)[index]]


def part_path(out, solver, index):
    return Path(out) / "ke_records" / f"{solver}_{index:03d}.json"


def check_out(out):
    """this column never shares a directory with the records of a run of the reference models."""
    if (Path(out) / "records").exists():
        raise SystemExit("refused: --out holds records of the reference runner; this column is kept apart")


def ledgers(args):
    local = Path(args.out) / "ke_runs.jsonl"
    if not args.run_rows:
        return [local]                                             # a trial does not write in the committed list
    try:
        shared = ledger_of(args.ledger)
    except AdapterError as e:
        raise SystemExit(f"refused: {e}") from None
    if shared.resolve() == (ROOT / RUN_LIST).resolve():
        raise SystemExit("refused: this column has its own run list, not the one of the reference runs")
    return [local, shared]


def load_free(free_root):
    """the frozen free-shear solver from free_root, and this checkout's extension of it."""
    free = R.load(free_root, "b1d_free")
    if "turbmom.b1d_ke_free" not in sys.modules:
        spec = importlib.util.spec_from_file_location("turbmom.b1d_ke_free", ROOT / OWN_FREE)
        ke = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = ke
        spec.loader.exec_module(ke)
    return free


def provenance(solver, free_root):
    prov = R.provenance(ROOT if solver == "wall" else free_root, solver)
    prov["source_sha256"][OWN_WALL if solver == "wall" else OWN_FREE] = R.committed(
        ROOT, OWN_WALL if solver == "wall" else OWN_FREE)
    prov["tool_sha256"][OWN_TOOL] = R.committed(ROOT, OWN_TOOL)
    prov["script"] = OWN_TOOL
    return prov


def rough_record(group):
    """rows the model has no defined form for (baseline_ke.md section 6): nothing is solved."""
    cannot = lambda: {"starts": [dict(start=k, iteration_converged=False, cannot_run=NO_FORM) for k in (1, 2)]}
    return {r["row_id"]: dict(R.row_header(r), solves={name: cannot() for name in S.solve_names(r)}, failed_checks=[])
            for r in group}


def tensor_values(b1d, ke, rows_map, case, group):
    """{row_id: value or why not} with the tensor form of E: first start, SPEC's grid doubling.  Printed, never scored."""
    ke.KEProblem.e_form = "tensor"
    try:
        side = b1d.records(case, MODEL, 1.0, rows_map.limits(group))
    finally:
        ke.KEProblem.e_form = "normal"
    out = {}
    for row in group:
        start = side[rows_map.quantity_key(row)]["main"]
        ok = start.get("iteration_converged") and "value_tight" in start
        out[row["row_id"]] = dict(value=start["values"][1]) if ok else \
            dict(failed="; ".join(start.get("attempts", [])) or "no accepted grid pair")
    return out


def floor_test(b1d, ke, case, level, n):
    """sink flow at the accepted ambient level: the outputs on n intervals with three values of the k floor."""
    keep, out = ke.SINK_K_FLOOR, {}
    try:
        for floor in (keep, keep / 100, keep * 100):
            ke.SINK_K_FLOOR, sol, m = floor, None, 200
            while m <= n:
                sol = b1d.solve(b1d.setup(case, kinf=2.25e-7 / 10**level), MODEL, m, 1.0, 1e-8, guess=sol)
                m *= 2
            out[f"{floor:.0e}"] = b1d.outputs(case, sol) if sol.converged else "did not converge"
    finally:
        ke.SINK_K_FLOOR = keep
    return out


def solve_wall(case, group, saved=None):
    b1d, rows_map, ke = R.load(ROOT, "b1d"), R.load(ROOT, "b1d_rows_map"), R.load(ROOT, "b1d_ke")
    if group[0]["family"] == "F5":
        return rough_record(group)
    plain = b1d.solve                    # the saved solves are keyed without the form of E or the floor: not for those
    if saved is not None:
        R.save_solves(b1d, saved)
    captured, beside = {}, {}
    R.capture_finer(b1d, captured)
    solved = rows_map.run_case(case, group, MODEL, beside=beside)
    out = {}
    for row in group:
        rid = row["row_id"]
        rec = out[rid] = dict(R.row_header(row), solves=solved[rid], column=COLUMN)
        note = beside.get(rid, {})
        rec.update({k: note[k] for k in ("finer_grids", "gap_mean", "gap_mean_failed", "newton_correction",
                                         "newton_shift", "failed_checks") if k in note})
        q = rows_map.quantity_key(row)
        if "finer_grids" not in rec and captured:
            found = [captured[m][q] for m in sorted(captured) if q in captured[m]]
            if found:
                rec["finer_grids"] = {s: [f[s] for f in found] for s in found[0]}
        for key in ("newton_correction", "newton_shift"):
            if isinstance(rec.get(key), dict):
                rec[key] = {n: float(v) if v is not None and math.isfinite(v) else None if v is None else "inf"
                            for n, v in rec[key].items()}
        if row["flow"] == "curved_channel" and "gap_mean" not in rec:
            rec.setdefault("gap_mean_failed", "the solver gave no value")
        missing = missing_labels(row, rec)
        if missing:
            raise RuntimeError(f"{rid}: the solver gave no {missing}; no record is written")
    b1d.solve = plain
    if case["flow"] in R_FLOWS:
        for rid, value in tensor_values(b1d, ke, rows_map, case, group).items():
            out[rid]["e_tensor"] = value
    if case["flow"] == "sink":
        for row in group:
            rec = out[row["row_id"]]
            starts = rec["solves"]["main"]["starts"]
            levels = [len(t["ambient_sequence"]) - 1 if t.get("ambient_sequence") else None for t in starts]
            rec["ambient_level"] = levels
            if levels[0] is not None and levels[0] >= AMBIENT_FLOOR_TEST and "grids" in starts[0]:
                rec["floor_test"] = floor_test(b1d, ke, case, levels[0], starts[0]["grids"][1])
    return out


def run_part(args, solver, index):
    check_out(args.out)
    lists = ledgers(args)
    rows = the_rows(args.run_rows)
    ids = part_ids(args, solver, index)
    R.require_permission(args, [MODEL], ids, rows)                                   # every route solves here
    lock = Path(args.out) / "running" / f"{MODEL}_{solver}_{index:03d}.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with open(lock, "ab") as held:
        try:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit(f"refused: {solver} {index:03d} is running in another process") from None
        _solve_and_record(args, solver, index, rows, ids, lists)


def _solve_and_record(args, solver, index, rows, ids, lists):
    events = read_runs(lists)
    mine, path = out_id(args.out), part_path(args.out, solver, index)
    if path.exists():
        return
    before = [e for e in events if e["event"] == "written" and set(e["rows"]) & set(ids)]
    if before and not (args.repeat_of in {e["out"] for e in before} and args.reason and args.reason.strip()):
        raise SystemExit(f"refused: {solver} {index:03d} was solved before (run "
                         f"{', '.join(sorted({e['out'] for e in before}))}); give --repeat-of <that run> and --reason")
    event = dict(model=MODEL, solver=solver, index=index, rows=ids, out=mine, machine=R.machine(),
                 trial=not args.run_rows,
                 attempt=1 + sum(e["event"] == "start" and e["rows"] == ids and e["out"] == mine for e in events))
    if before:
        event.update(repeat_of=args.repeat_of, reason=args.reason)
    began = R.now()
    R.append_run(lists, dict(event, event="start", time=began))
    try:
        prov = provenance(solver, args.free_root)
        saved = None
        if solver == "wall":
            case, group = cases(rows)[index]
            made = hashlib.sha256(json.dumps([prov["source_sha256"], case], sort_keys=True).encode()).hexdigest()[:12]
            saved = Path(args.out) / "solves" / f"wall_{index:03d}_{made}"
            solved = solve_wall(case, group, saved=saved)
        else:
            load_free(args.free_root)
            solved = R.free_part(args.free_root, MODEL, index, rows)
            for rec in solved.values():
                rec["column"] = COLUMN
        R.refuse_faults(solved)
        left = [f"{rid}: {x}" for rid, r in solved.items() for x in unfinished_starts(r)]
        if left:
            raise RuntimeError(f"SPEC section 4 is not finished, no record is written: {'; '.join(left)}")
        record = dict(format=FORMAT, model=MODEL, column=COLUMN, solver=solver, trial=not args.run_rows,
                      provenance=prov, rows=solved,
                      run=dict(start=began, end=R.now(), machine=event["machine"], attempt=event["attempt"], out=mine))
        R.write(path, record)
    except BaseException as exc:
        fault = isinstance(exc, (R.MachineFault, MemoryError, OSError, KeyboardInterrupt))
        R.append_run(lists, dict(event, event="failed", fault=fault, time=R.now(),
                                 error=scrub(f"{type(exc).__name__}: {exc}")[:500]))
        raise
    R.append_run(lists, dict(event, event="written", time=R.now(),
                             record_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    if saved is not None:
        R.shutil.rmtree(saved, ignore_errors=True)


def permit_all(args, todo):
    """nothing is launched that would be refused."""
    rows = the_rows(args.run_rows)
    for solver, index in todo:
        R.require_permission(args, [MODEL], part_ids(args, solver, index), rows)


def common_args(args):
    out = ["--out", str(Path(args.out).resolve()), "--ledger", str(Path(args.ledger).resolve()), "--free-root",
           str(Path(args.free_root).resolve())]
    out += (["--run-rows"] if args.run_rows else []) + (["--wall-only"] if args.wall_only else [])
    return out + (["--repeat-of", args.repeat_of, "--reason", args.reason or ""] if args.repeat_of else [])


def run_shard(args):
    k, n = (int(x) for x in args.shard.split("/"))
    if not 1 <= k <= n <= R.MAX_JOBS:
        raise SystemExit(f"--shard k/n with n <= {R.MAX_JOBS}")
    check_out(args.out)
    ledgers(args)
    todo = parts(args)[k - 1::n]
    permit_all(args, todo)
    failed = 0
    for solver, index in todo:
        if part_path(args.out, solver, index).exists():
            continue
        cmd = [sys.executable, str(Path(__file__).resolve()), "part", *common_args(args), "--solver", solver,
               "--index", str(index)]
        code = subprocess.run(cmd).returncode
        print(f"{solver} {index:03d}: {'written' if code == 0 else f'FAILED ({code})'}", flush=True)
        failed += bool(code)
    return 1 if failed else 0


def start(args):
    if not 1 <= args.jobs <= R.MAX_JOBS:
        raise SystemExit(f"--jobs 1 to {R.MAX_JOBS}")
    check_out(args.out)
    ledgers(args)
    permit_all(args, parts(args))
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    print(f"run {out_id(out)} ({out}){'' if args.run_rows else ', trial: off-row stand-ins'}")
    for k in range(1, args.jobs + 1):
        base = f"ke-shard{k}of{args.jobs}{'-wall' if args.wall_only else ''}{'' if args.run_rows else '-trial'}"
        attempt = 1
        while True:                                   # a finished run that left parts unwritten gets a new log
            name = base if attempt == 1 else f"{base}.a{attempt}"
            log = out / f"{name}.log"
            finished = log.exists() and any(x.startswith("DONE exit") for x in log.read_text().splitlines())
            if not (finished and any(not part_path(out, *p).exists() for p in parts(args)[k - 1::args.jobs])):
                break
            attempt += 1
        subprocess.run([str(ROOT / "tools" / "run_resumable.sh"), str(out / name), str(log),
                        str(out / "ke_records" / "*.json"), "--", sys.executable, str(Path(__file__).resolve()),
                        "shard", "--shard", f"{k}/{args.jobs}", *common_args(args)], cwd=ROOT, check=True)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("plan", "start", "shard", "part"))
    ap.add_argument("--out")
    ap.add_argument("--ledger", default=str(ROOT / LEDGER), help="with --run-rows: the append-only list of these runs")
    ap.add_argument("--free-root", default=str(ROOT))
    ap.add_argument("--wall-only", action="store_true", help="no free-shear rows: they stay \"not run\"")
    ap.add_argument("--run-rows", action="store_true", help="the rows instead of the off-row stand-ins")
    ap.add_argument("--repeat-of")
    ap.add_argument("--reason")
    ap.add_argument("--jobs", type=int, default=R.MAX_JOBS)
    ap.add_argument("--shard")
    ap.add_argument("--solver", choices=("wall", "free"))
    ap.add_argument("--index", type=int)
    args = ap.parse_args(argv)
    if args.command == "plan":
        for run_rows in (False, True):
            rows = the_rows(run_rows)
            print("rows (--run-rows):" if run_rows else "trial (off-row stand-ins):")
            for i, (case, group) in enumerate(cases(rows)):
                print(f"  wall {i:03d} {case['flow']}: {' '.join(r['row_id'] for r in group)}")
            for i, rid in enumerate(free_ids(rows)):
                print(f"  free {i:03d}: {rid}")
        return 0
    if not args.out:
        raise SystemExit("give --out")
    if args.command == "start":
        return start(args)
    if args.command == "shard":
        return run_shard(args)
    if args.index is None or args.solver is None:
        raise SystemExit("part takes --solver and --index")
    run_part(args, args.solver, args.index)
    return 0


if __name__ == "__main__":
    sys.exit(main())
