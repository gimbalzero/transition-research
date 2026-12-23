#!/usr/bin/env python3
"""Solve the rotation/curvature side columns (S-A-RC, SST-VRC) on family F3.  Side values: printed, never scored.

    python tools/b1d_rc_rows.py plan
    python tools/b1d_rc_rows.py start --model sa_rc sst_vrc --out DIR                # trial: off-row stand-ins
    python tools/b1d_rc_rows.py start --model sa_rc sst_vrc --out DIR --run-rows     # the F3 rows: needs permission
    python tools/b1d_rc_rows.py part --model sa_rc --index 0 --out DIR [--run-rows]

Without --run-rows every command runs on stand-in rows of off-row cases.  With it, a frozen row is solved only with
the permission of the launch: the same file, lock and frozen-row recognition as tools/b1d_run_rows.py (imported, not
edited), which must name this checkout, its commit, the models "sa_rc" / "sst_vrc" and the output directory.
SST-VRC on the rotating channel is tried to 3200 intervals (SPEC section 7; the other parts run as SPEC section 4).
Records go to DIR/side_records/ in their own format, with their own run list: nothing here is a record the adapter,
the scorer or the publisher reads.  The equations and the checks: reports/turbmom_ops/b1d/baseline_rc.md.
Nothing here compares a solution with a centre or a band.
"""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_run_rows as R  # noqa: E402  the lock, the frozen rows, the run list, the saved solves
import b1d_score as S  # noqa: E402
from b1d_adapter import RUN_LIST, AdapterError, ledger_of, missing_labels, out_id, read_runs, scrub, unfinished_starts  # noqa: E402

MODELS = {"sa_rc": "sa", "sst_vrc": "sst"}
# the printed names and what each column carries (judge's gate, reports/turbmom_ops/judge/b1d_baseline_rc_gate.md)
COLUMNS = {"sa_rc": "S-A-RC", "sst_vrc": "SST-VRC"}
CARRIES = {"sa_rc": None,
           "sst_vrc": "SST-VRC, from NASA's page; no published result reproduced; primary paper not read."}
CURVED_NOTE = "vorticity production (SST-V base): in the curved channel it differs from production by the strain rate"
CAP = {("sst_vrc", "rotating_channel"): 3200}                    # SPEC section 7: the one exception to 25600
CAP_NOTE = "not converged to 3200 intervals; SPEC's 25600 not tried"
# the highest rotation (Ro or N) at which the two codes were compared in a turbulent state and agreed within 0.1 %
# (validation/turbmom_b1d_rc_extremes.log).  SST-VRC on the rotating channel was never compared: every turbulent row
COMPARED_TO = {("sa_rc", "rotating_channel"): 1.90, ("sst_vrc", "rotating_channel"): 0.0,
               ("sa_rc", "rotating_pipe"): 0.97, ("sst_vrc", "rotating_pipe"): 1.84}
UNCOMPARED_NOTE = "no turbulent two-code comparison at this rotation"
FLOWS = ("rotating_channel", "rotating_pipe", "curved_channel")
FORMAT = "b1d-rc-side-1"
LEDGER = "reports/turbmom_ops/b1d/rc_runs.jsonl"                 # append-only; committed with the values
OWN_SOURCES = ("src/turbmom/b1d_rc.py",)
OWN_TOOL = "tools/b1d_rc_rows.py"

# off-row cases of baseline_rc.md section 6: (flow, inputs, guessed friction velocity, only to start the iteration)
TRIAL = (("rotating_channel", {"Re_b": 20000, "Ro": 1.0}, 0.05),
         ("rotating_pipe", {"Re_b": 50000, "N": 0.7}, 0.05),
         ("curved_channel", {"Re_b": 30000, "r_c_over_H": 5.0}, 0.055),
         ("curved_channel", {"Re_b": 15000, "r_c_over_H": 8.0}, 0.055))


def trial_rows():
    """stand-in rows: the centre holds only the starting guess in the row's own quantity, the band a placeholder."""
    rows = {}
    for n, (flow, inputs, ut) in enumerate(TRIAL):
        if flow == "rotating_channel":
            parts = [("Retau", f"{flow}.Retau_unstable", ut * inputs["Re_b"]),
                     ("Retau", f"{flow}.Retau_stable", ut * inputs["Re_b"])]
        elif flow == "rotating_pipe":
            parts = [("lambda", f"{flow}.lambda", 8 * ut**2)]
        else:
            parts = [("Cf", f"{flow}.Cf_convex", 2 * ut**2), ("Cf", f"{flow}.Cf_concave", 2 * ut**2)]
        for quantity, group, centre in parts:
            rid = f"trial{n}.{group}"
            rows[rid] = dict(row_id=rid, family="F3", flow=flow, flow_kind="wall", quantity=quantity,
                             quantity_group=group, value_unit="fraction of the centre", value_centre=centre, w=0.05,
                             case_inputs=dict(inputs), parameters={}, scored=False)
    return rows


def the_rows(run_rows):
    if run_rows:
        return {i: r for i, r in S.load_rows().items() if r["family"] == "F3"}
    rows = trial_rows()
    frozen = [i for i, r in rows.items() if R.is_frozen(i, r)]
    if frozen:
        raise SystemExit(f"refused: trial stand-ins with the inputs of frozen rows: {', '.join(frozen)}")
    return rows


def cases(rows):
    """[(case with its starting guess, [rows])], grouped as the solver's row map groups them."""
    rows_map = R.load(ROOT, "b1d_rows_map")
    groups = {}
    for row in rows.values():
        case = rows_map.case_inputs(row)
        groups.setdefault(json.dumps(case, sort_keys=True), (case, []))[1].append(row)
    return [(dict(case, **rows_map.start_guess(case, {rows_map.quantity_key(r): r["value_centre"] for r in group})),
             group) for case, group in groups.values()]


def parts(args):
    """[(model, index)]: index into the cases of all F3 (or all trial) rows, whatever --flows leaves out."""
    every = cases(the_rows(args.run_rows))
    wanted = [i for i, (case, _) in enumerate(every) if case["flow"] in args.flows]
    return [(m, i) for i in wanted for m in MODELS if m in args.model]


def part_path(out, model, index):
    return Path(out) / "side_records" / f"{model}_{index:03d}.json"


def check_out(out):
    """side values never share a directory with the records of a scored run."""
    if (Path(out) / "records").exists():
        raise SystemExit("refused: --out holds records of the reference runner; side values are kept apart")


def ledgers(args):
    local = Path(args.out) / "rc_runs.jsonl"
    if not args.run_rows:
        return [local]                                             # a trial does not write in the committed list
    try:
        shared = ledger_of(args.ledger)
    except AdapterError as e:
        raise SystemExit(f"refused: {e}") from None
    if shared.resolve() == (ROOT / RUN_LIST).resolve():
        raise SystemExit("refused: the side columns have their own run list, not the one of the scored runs")
    return [local, shared]


def provenance():
    prov = R.provenance(ROOT, "wall")
    prov["source_sha256"].update({f: R.committed(ROOT, f) for f in OWN_SOURCES})
    prov["tool_sha256"][OWN_TOOL] = R.committed(ROOT, OWN_TOOL)
    prov["script"] = OWN_TOOL
    return prov


def capped_unfinished(rec, cap):
    """unfinished_starts, except that a failed iteration on the capped grid itself is where this column stops."""
    if cap:
        rec = dict(rec, solves={n: dict(v, starts=[t for t in v["starts"] if not (
            t.get("iteration_converged") is False and t.get("grid") == cap)]) for n, v in rec["solves"].items()})
    return unfinished_starts(rec)


def notes(rec, model, case):
    """what is printed with a row's value."""
    flow, out = case["flow"], [CARRIES[model]] if CARRIES[model] else []
    if model == "sst_vrc" and flow == "curved_channel":
        out.append(CURVED_NOTE)
    if (model, flow) in CAP and any("value_tight" not in t for v in rec["solves"].values() for t in v["starts"]):
        out.append(CAP_NOTE)                                     # no accepted pair for that start
    turbulent = any(t.get("nut_max", 0) >= 1 for v in rec["solves"].values() for t in v["starts"])     # SPEC 4
    if turbulent and case.get("Ro", case.get("N", 0.0)) > COMPARED_TO.get((model, flow), math.inf):
        out.append(UNCOMPARED_NOTE)
    return out


def solve_case(case, group, model, saved=None):
    """the row records of one case, one model: b1d_rc.run_case, as tools/b1d_run_rows.wall_part without the
    inertial-frame side value (SPEC gives these columns one value per row)."""
    b1d, rows_map, rc = R.load(ROOT, "b1d"), R.load(ROOT, "b1d_rows_map"), R.load(ROOT, "b1d_rc")
    if saved is not None:
        R.save_solves(b1d, saved)
    captured, beside = {}, {}
    R.capture_finer(b1d, captured)
    cap = CAP.get((model, case["flow"]))
    solved = rc.run_case(case, group, MODELS[model], beside=beside, **({"nmax": cap} if cap else {}))
    out = {}
    for row in group:
        rid = row["row_id"]
        rec = out[rid] = dict(R.row_header(row), solves=solved[rid])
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
        rec.update(column=COLUMNS[model], notes=notes(rec, model, case))
    return out


def run_part(args, model, index):
    check_out(args.out)
    lists = ledgers(args)
    rows = the_rows(args.run_rows)
    case, group = cases(rows)[index]
    ids = [r["row_id"] for r in group]
    R.require_permission(args, [model], ids, rows)                                   # every route solves here
    lock = Path(args.out) / "running" / f"{model}_{index:03d}.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with open(lock, "ab") as held:
        try:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit(f"refused: {model} {index:03d} is running in another process") from None
        _solve_and_record(args, model, index, case, group, ids, lists)


def _solve_and_record(args, model, index, case, group, ids, lists):
    events = read_runs(lists)
    mine, path = out_id(args.out), part_path(args.out, model, index)
    if path.exists():
        return
    before = [e for e in events if e["event"] == "written" and e["model"] == model and set(e["rows"]) & set(ids)]
    if before and not (args.repeat_of in {e["out"] for e in before} and args.reason and args.reason.strip()):
        raise SystemExit(f"refused: {model} {index:03d} was solved before (run "
                         f"{', '.join(sorted({e['out'] for e in before}))}); give --repeat-of <that run> and --reason")
    event = dict(model=model, solver="wall", index=index, rows=ids, out=mine, machine=R.machine(),
                 trial=not args.run_rows,
                 attempt=1 + sum(e["event"] == "start" and e["model"] == model and e["rows"] == ids
                                 and e["out"] == mine for e in events))
    if before:
        event.update(repeat_of=args.repeat_of, reason=args.reason)
    began = R.now()
    R.append_run(lists, dict(event, event="start", time=began))
    try:
        prov = provenance()
        made = hashlib.sha256(json.dumps([prov["source_sha256"], case], sort_keys=True).encode()).hexdigest()[:12]
        saved = Path(args.out) / "solves" / f"{model}_{index:03d}_{made}"
        solved = solve_case(case, group, model, saved=saved)
        R.refuse_faults(solved)
        cap = CAP.get((model, case["flow"]))
        left = [f"{rid}: {x}" for rid, r in solved.items() for x in capped_unfinished(r, cap)]
        if left:
            raise RuntimeError(f"SPEC section 4 is not finished, no record is written: {'; '.join(left)}")
        record = dict(format=FORMAT, model=model, column=COLUMNS[model], grid_cap=cap, solver="wall", trial=not args.run_rows, provenance=prov, rows=solved,
                      run=dict(start=began, end=R.now(), machine=event["machine"], attempt=event["attempt"], out=mine))
        R.write(path, record)
    except BaseException as exc:
        fault = isinstance(exc, (R.MachineFault, MemoryError, OSError, KeyboardInterrupt))
        R.append_run(lists, dict(event, event="failed", fault=fault, time=R.now(),
                                 error=scrub(f"{type(exc).__name__}: {exc}")[:500]))
        raise
    R.append_run(lists, dict(event, event="written", time=R.now(),
                             record_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    R.shutil.rmtree(saved, ignore_errors=True)


def permit_all(args, todo):
    """nothing is launched that would be refused."""
    rows = the_rows(args.run_rows)
    every = cases(rows)
    for model, index in todo:
        R.require_permission(args, [model], [r["row_id"] for r in every[index][1]], rows)


def common_args(args):
    out = ["--model", *args.model, "--flows", *args.flows, "--out", str(Path(args.out).resolve()), "--ledger",
           str(Path(args.ledger).resolve())]
    out += ["--run-rows"] if args.run_rows else []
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
    for model, index in todo:
        if part_path(args.out, model, index).exists():
            continue
        cmd = [sys.executable, str(Path(__file__).resolve()), "part", *common_args(args), "--index", str(index)]
        cmd[cmd.index("--model") + 1:cmd.index("--flows")] = [model]
        code = subprocess.run(cmd).returncode
        print(f"{model} {index:03d}: {'written' if code == 0 else f'FAILED ({code})'}", flush=True)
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
        base = f"rc-shard{k}of{args.jobs}-{'-'.join(sorted(args.model))}{'' if args.run_rows else '-trial'}"
        attempt = 1
        while True:                                   # a finished run that left parts unwritten gets a new log
            name = base if attempt == 1 else f"{base}.a{attempt}"
            log = out / f"{name}.log"
            finished = log.exists() and any(x.startswith("DONE exit") for x in log.read_text().splitlines())
            if not (finished and any(not part_path(out, *p).exists() for p in parts(args)[k - 1::args.jobs])):
                break
            attempt += 1
        subprocess.run([str(ROOT / "tools" / "run_resumable.sh"), str(out / name), str(log),
                        str(out / "side_records" / "*.json"), "--", sys.executable, str(Path(__file__).resolve()),
                        "shard", "--shard", f"{k}/{args.jobs}", *common_args(args)], cwd=ROOT, check=True)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("plan", "start", "shard", "part"))
    ap.add_argument("--model", nargs="+", choices=tuple(MODELS), help="start, shard, part: named, no default")
    ap.add_argument("--flows", nargs="+", choices=FLOWS, default=list(FLOWS), help="a flow left out is \"not run\"")
    ap.add_argument("--out")
    ap.add_argument("--ledger", default=str(ROOT / LEDGER), help="with --run-rows: the append-only list of side runs")
    ap.add_argument("--run-rows", action="store_true", help="the F3 rows instead of the off-row stand-ins")
    ap.add_argument("--repeat-of")
    ap.add_argument("--reason")
    ap.add_argument("--jobs", type=int, default=R.MAX_JOBS)
    ap.add_argument("--shard")
    ap.add_argument("--index", type=int)
    args = ap.parse_args(argv)
    if args.command == "plan":
        for run_rows in (False, True):
            print("F3 rows (--run-rows):" if run_rows else "trial (off-row stand-ins):")
            for i, (case, group) in enumerate(cases(the_rows(run_rows))):
                print(f"  {i:03d} {case['flow']}: {' '.join(r['row_id'] for r in group)}")
        return 0
    if not args.model or not args.out:
        raise SystemExit("give --model (sa_rc sst_vrc) and --out")
    if args.command == "start":
        return start(args)
    if args.command == "shard":
        return run_shard(args)
    if args.index is None or len(args.model) != 1:
        raise SystemExit("part takes one --model and --index")
    run_part(args, args.model[0], args.index)
    return 0


if __name__ == "__main__":
    sys.exit(main())
