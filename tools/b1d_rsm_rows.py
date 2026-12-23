#!/usr/bin/env python3
"""Solve the SSG/LRR-omega yardstick on the six wall flows of B1D (channel, pipe, Couette, rotating channel, rotating
pipe, curved channel).

    python tools/b1d_rsm_rows.py plan
    python tools/b1d_rsm_rows.py start --out DIR                 # trial: off-row stand-ins
    python tools/b1d_rsm_rows.py start --out DIR --run-rows      # the rows: needs the permission of the launch
    python tools/b1d_rsm_rows.py part --index 0 --out DIR [--run-rows]

Without --run-rows every command runs on stand-in rows of off-row cases.  With it, a frozen row is solved only with the
permission of the launch: the same file, lock and frozen-row recognition as tools/b1d_run_rows.py (imported, not
edited), which must name this checkout, its commit, the model "ssglrr" and the output directory.  Records go to
DIR/rsm_records/ with their own run list, one file per case as soon as it is finished; a finished case is not solved
again.  The record holds the sha256 of every source and of this tool, which must be those of the HEAD commit.
The equations and the checks: reports/turbmom_ops/b1d/baseline_rsm.md.  Nothing here compares a solution with a centre
or a band.
"""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_run_rows as R  # noqa: E402  the lock, the frozen rows, the run list
import b1d_score as S  # noqa: E402
from b1d_adapter import RUN_LIST, AdapterError, ledger_of, out_id, read_runs, scrub, unfinished_starts  # noqa: E402

MODEL = "ssglrr"
COLUMN = "SSG/LRR-omega (SSGLRR-RSM-w2012)"
FORMAT = "b1d-rsm-side-1"
LEDGER = "reports/turbmom_ops/b1d/rsm_runs.jsonl"                 # append-only; committed with the values
SOURCES = ("src/turbmom/b1d.py", "src/turbmom/b1d_rows_map.py", "src/turbmom/b1d_rsm.py", "src/turbmom/b1d_ssglrr.py",
           "src/turbmom/b1d_ssglrr_rows.py")
OWN_TOOL = "tools/b1d_rsm_rows.py"
JOBS = 4

# off-row cases (b1d/solver_cases.json): (flow, inputs, guessed friction velocity, only to start the iteration)
TRIAL = (("channel", {"Re_tau": 700}, 1.0), ("pipe", {"Re_b": 60000}, 0.05), ("couette", {"Re_c": 15000}, 0.045),
         ("rotating_channel", {"Re_b": 20000, "Ro": 1.0}, 0.05), ("rotating_pipe", {"Re_b": 50000, "N": 0.7}, 0.05),
         ("curved_channel", {"Re_b": 30000, "r_c_over_H": 5.0}, 0.055))
QUANTITY = {"channel": (("Ub+", "Ub_plus"),), "pipe": (("lambda", "lambda"),), "couette": (("Cf", "Cf"),),
            "rotating_channel": (("Retau", "Retau_unstable"), ("Retau", "Retau_stable")),
            "rotating_pipe": (("lambda", "lambda"),), "curved_channel": (("Cf", "Cf_convex"), ("Cf", "Cf_concave"))}


def flows():
    return R.load(ROOT, "b1d_ssglrr_rows").FLOWS


def trial_rows():
    """stand-in rows: the centre holds only the starting guess in the row's own quantity, the band a placeholder."""
    rows = {}
    for n, (flow, inputs, ut) in enumerate(TRIAL):
        for quantity, key in QUANTITY[flow]:
            centre = {"Ub+": 1 / ut if ut < 1 else 20.0, "lambda": 8 * ut**2, "Cf": 2 * ut**2,
                      "Retau": ut * inputs.get("Re_b", 0)}[quantity]
            rid = f"trial{n}.{flow}.{key}"
            rows[rid] = dict(row_id=rid, family="F1", flow=flow, flow_kind="wall", quantity=quantity,
                             quantity_group=f"{flow}.{key}", value_unit="fraction of the centre", value_centre=centre,
                             w=0.05, case_inputs=dict(inputs), parameters={}, scored=False)
    return rows


def the_rows(run_rows):
    if run_rows:
        return {i: r for i, r in S.load_rows().items() if r["flow"] in flows()}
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


def part_path(out, index):
    return Path(out) / "rsm_records" / f"{MODEL}_{index:03d}.json"


def check_out(out):
    if (Path(out) / "records").exists() or (Path(out) / "side_records").exists():
        raise SystemExit("refused: --out holds records of another runner; these values are kept apart")


def ledgers(args):
    local = Path(args.out) / "rsm_runs.jsonl"
    if not args.run_rows:
        return [local]
    try:
        shared = ledger_of(args.ledger)
    except AdapterError as e:
        raise SystemExit(f"refused: {e}") from None
    if shared.resolve() == (ROOT / RUN_LIST).resolve():
        raise SystemExit("refused: this column has its own run list, not the one of the scored runs")
    return [local, shared]


def provenance():
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                            check=True).stdout.strip()
    return dict(commit=commit, script=OWN_TOOL, source_sha256={f: R.committed(ROOT, f) for f in SOURCES},
                tool_sha256={f: R.committed(ROOT, f) for f in (OWN_TOOL, "tools/b1d_run_rows.py", "tools/b1d_score.py",
                                                              "tools/b1d_adapter.py")})


def solve_case(case, group, log=None):
    rows_map, mine = R.load(ROOT, "b1d_rows_map"), R.load(ROOT, "b1d_ssglrr_rows")
    solved = mine.run_case(case, group, rows_map.limits(group), rows_map.quantity_key, log=log)
    out = {}
    for row in group:
        rid = row["row_id"]
        out[rid] = dict(R.row_header(row), column=COLUMN, **solved[rid])
    return out


def run_part(args, index):
    check_out(args.out)
    lists = ledgers(args)
    rows = the_rows(args.run_rows)
    case, group = cases(rows)[index]
    ids = [r["row_id"] for r in group]
    R.require_permission(args, [MODEL], ids, rows)                                   # every route solves here
    lock = Path(args.out) / "running" / f"{MODEL}_{index:03d}.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with open(lock, "ab") as held:
        try:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit(f"refused: {MODEL} {index:03d} is running in another process") from None
        _solve_and_record(args, index, case, group, ids, lists)


def _solve_and_record(args, index, case, group, ids, lists):
    events = read_runs(lists)
    mine, path = out_id(args.out), part_path(args.out, index)
    if path.exists():
        return
    before = [e for e in events if e["event"] == "written" and e["model"] == MODEL and set(e["rows"]) & set(ids)]
    if before and not (args.repeat_of in {e["out"] for e in before} and args.reason and args.reason.strip()):
        raise SystemExit(f"refused: {MODEL} {index:03d} was solved before (run "
                         f"{', '.join(sorted({e['out'] for e in before}))}); give --repeat-of <that run> and --reason")
    event = dict(model=MODEL, solver="wall", index=index, rows=ids, out=mine, machine=R.machine(),
                 trial=not args.run_rows,
                 attempt=1 + sum(e["event"] == "start" and e["model"] == MODEL and e["rows"] == ids
                                 and e["out"] == mine for e in events))
    if before:
        event.update(repeat_of=args.repeat_of, reason=args.reason)
    began = R.now()
    R.append_run(lists, dict(event, event="start", time=began))
    try:
        prov = provenance()
        solved = solve_case(case, group, log=lambda line: print(f"  {MODEL} {index:03d} {line}", flush=True))
        R.refuse_faults(solved)
        left = [f"{rid}: {x}" for rid, r in solved.items() for x in unfinished_starts(r)]
        if left:
            raise RuntimeError(f"SPEC section 4 is not finished, no record is written: {'; '.join(left)}")
        record = dict(format=FORMAT, model=MODEL, column=COLUMN, solver="wall", trial=not args.run_rows,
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


def permit_all(args, todo):
    """nothing is launched that would be refused."""
    rows = the_rows(args.run_rows)
    every = cases(rows)
    for index in todo:
        R.require_permission(args, [MODEL], [r["row_id"] for r in every[index][1]], rows)


def common_args(args):
    out = ["--out", str(Path(args.out).resolve()), "--ledger", str(Path(args.ledger).resolve())]
    out += ["--run-rows"] if args.run_rows else []
    return out + (["--repeat-of", args.repeat_of, "--reason", args.reason or ""] if args.repeat_of else [])


def parts(args):
    return list(range(len(cases(the_rows(args.run_rows)))))


def run_shard(args):
    k, n = (int(x) for x in args.shard.split("/"))
    if not 1 <= k <= n <= JOBS:
        raise SystemExit(f"--shard k/n with n <= {JOBS}")
    check_out(args.out)
    ledgers(args)
    todo = parts(args)[k - 1::n]
    permit_all(args, todo)
    failed = 0
    for index in todo:
        if part_path(args.out, index).exists():
            continue
        code = subprocess.run([sys.executable, str(Path(__file__).resolve()), "part", *common_args(args), "--index",
                               str(index)]).returncode
        print(f"{MODEL} {index:03d}: {'written' if code == 0 else f'FAILED ({code})'}", flush=True)
        failed += bool(code)
    return 1 if failed else 0


def start(args):
    check_out(args.out)
    ledgers(args)
    permit_all(args, parts(args))
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    print(f"run {out_id(out)} ({out}){'' if args.run_rows else ', trial: off-row stand-ins'}")
    for k in range(1, args.jobs + 1):
        base = f"rsm-shard{k}of{args.jobs}{'' if args.run_rows else '-trial'}"
        attempt = 1
        while True:                                   # a finished run that left parts unwritten gets a new log
            name = base if attempt == 1 else f"{base}.a{attempt}"
            log = out / f"{name}.log"
            finished = log.exists() and any(x.startswith("DONE exit") for x in log.read_text().splitlines())
            if not (finished and any(not part_path(out, i).exists() for i in parts(args)[k - 1::args.jobs])):
                break
            attempt += 1
        subprocess.run([str(ROOT / "tools" / "run_resumable.sh"), str(out / name), str(log),
                        str(out / "rsm_records" / "*.json"), "--", sys.executable, str(Path(__file__).resolve()),
                        "shard", "--shard", f"{k}/{args.jobs}", *common_args(args)], cwd=ROOT, check=True)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("plan", "start", "shard", "part"))
    ap.add_argument("--out")
    ap.add_argument("--ledger", default=str(ROOT / LEDGER), help="with --run-rows: the append-only list of runs")
    ap.add_argument("--run-rows", action="store_true", help="the rows instead of the off-row stand-ins")
    ap.add_argument("--repeat-of")
    ap.add_argument("--reason")
    ap.add_argument("--jobs", type=int, default=JOBS, choices=range(1, JOBS + 1))
    ap.add_argument("--shard")
    ap.add_argument("--index", type=int)
    args = ap.parse_args(argv)
    if args.command == "plan":
        for run_rows in (False, True):
            print("rows (--run-rows):" if run_rows else "trial (off-row stand-ins):")
            for i, (case, group) in enumerate(cases(the_rows(run_rows))):
                print(f"  {i:03d} {case['flow']}: {' '.join(r['row_id'] for r in group)}")
        return 0
    if not args.out:
        raise SystemExit("give --out")
    if args.command == "start":
        return start(args)
    if args.command == "shard":
        return run_shard(args)
    if args.index is None:
        raise SystemExit("part takes --index")
    run_part(args, args.index)
    return 0


if __name__ == "__main__":
    sys.exit(main())
