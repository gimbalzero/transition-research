#!/usr/bin/env python3
"""Solve the B1D rows for the reference models and write the records tools/b1d_adapter.py reads.

    python tools/b1d_run_rows.py plan
    python tools/b1d_run_rows.py start --model sa kw --out DIR --wall-root R1 --free-root R2 --run-rows   # 4 processes
    python tools/b1d_run_rows.py shard --shard 1/4 --out DIR ... --run-rows                  # what `start` launches
    python tools/b1d_run_rows.py start ... --machine 2/3                                     # one of three machines
    python tools/b1d_run_rows.py start ... --wall-only                                       # without free shear
    python tools/b1d_run_rows.py merge --out ALL DIR1 DIR2 DIR3                              # records and run lists
    python tools/b1d_run_rows.py plan --v1;  start --v1 --out DIR --run-rows                 # version 1 of our rule

`--run-rows` is required by every command that solves rows, and a frozen row is solved only with the permission of
the launch (require_permission).  One part is one case (or one free-shear row) with one
model, both starts; its record is written whole or not at all, and a part with a record is not solved again, so a
resumed run ends with the same files.  Nothing here compares a solution with a centre or a band: a row's centre and
band enter only the starting friction velocity and the step-2 limit, as SPEC section 4 names.  By default S-A,
k-omega 2006 and SST only.  `--v1` runs version 1 of our rule instead (turbmom.b1d_v1 of this checkout): rough walls
are recorded as "cannot run"; injection/suction is held back and never solved.  Not before SPEC section 9 allows it.
"""
from __future__ import annotations

import argparse
import datetime
import fcntl
import hashlib
import json
import math
import os
import pickle
import platform
import re
import shutil
import socket
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_score as S  # noqa: E402
from b1d_adapter import (ELSEWHERE, RECORD_FORMAT, RUN_LIST, global_lock, out_id, scrub, SOURCES, TOOLS, V1, V1_SOURCES, AdapterError, ledger_of,  # noqa: E402
                         missing_labels, read_runs, running_models, unfinished_starts)

MODELS = ("sa", "kw", "sst")
MAX_JOBS = 4
FINE_N, FINER_FAILED, FINER_MOVED = 3200, "finer grid failed", "finer grid moved more than the limit"   # SPEC 4
ROTATING = ("rotating_channel", "rotating_pipe")


def load(root, module):
    """a solver module of the checkout `root`.  One checkout per process."""
    src = str(Path(root) / "src")
    if src not in sys.path:
        sys.path.insert(0, src)
    mod = __import__(f"turbmom.{module}", fromlist=[module])
    if not Path(mod.__file__).resolve().is_relative_to(Path(src).resolve()):
        raise RuntimeError(f"turbmom.{module} comes from {mod.__file__}, not from {root}")
    return mod


class MachineFault(BaseException):
    """disk, memory or an unreadable saved file (SPEC section 4: never a status of the model).  A BaseException, so
    that the solver's `except Exception` lets it through: the part ends with an error, writes no record and is "not
    run" until it is done again."""


FAULT_TEXT = re.compile(r"\b(?:MemoryError|OSError|IOError|FileNotFoundError|PermissionError|BlockingIOError|EOFError|"
                        r"TimeoutError|ConnectionError|BrokenPipeError|UnpicklingError|PicklingError)\b|"
                        r"No space left|Cannot allocate|[Nn]ot enough memory|[Ii]nput/output error")


def refuse_faults(obj, where="record"):
    """a fault that a solver's catch-all turned into a failed solve is visible in the reason it recorded."""
    if isinstance(obj, str) and FAULT_TEXT.search(obj):
        raise MachineFault(f"{where}: the solver recorded a machine fault as a result: {obj}")
    for k, v in obj.items() if isinstance(obj, dict) else enumerate(obj) if isinstance(obj, list) else ():
        refuse_faults(v, f"{where}.{k}")


def committed(root, rel):
    """sha256 of a source file, which must be the file of the checkout's HEAD commit."""
    data = (Path(root) / rel).read_bytes()
    head = subprocess.run(["git", "show", f"HEAD:{rel}"], cwd=root, capture_output=True)
    if head.returncode or head.stdout != data:
        raise RuntimeError(f"{Path(root) / rel} differs from the checkout's HEAD commit; commit it before solving")
    return hashlib.sha256(data).hexdigest()


def provenance(root, solver):
    hashes = {f: committed(root, f) for f in (V1_SOURCES if solver == V1 else SOURCES[solver])}
    tools = {f: committed(ROOT, f) for f in TOOLS}
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True,
                            check=True).stdout.strip()
    return dict(commit=commit, script="tools/b1d_run_rows.py", source_sha256=hashes, tool_sha256=tools)


# ----------------------------------------------------------------------------------------------- frozen rows: permission

FROZEN = ROOT / "reports" / "turbmom_ops" / "b1d" / "frozen_inputs.json"
PERMISSION = "~/.b1d_scored_run.json"        # on the machine, outside every checkout; B1D_SCORED_RUN names another
ALIASES = {"Re_D": "Re_b"}                   # one quantity under two names (pipe)


def is_frozen(rid, row):
    """is what would be solved for this row what a frozen row has?  By content: the inputs the solver reads, whatever
    file or row name they come from."""
    frozen = json.loads(FROZEN.read_text(encoding="utf-8"))
    if row["family"] == "F7":
        return rid.split(".")[-1] in frozen["free"]
    named = lambda d: {ALIASES.get(k, k): v for k, v in d.items() if k != "note"}
    if str(row.get("quantity_group", "")).endswith("dU_trans"):
        given = named(row.get("parameters") or {})
    else:
        given = named(row.get("case_inputs") or {})
    return any(f["flow"] == row["flow"] and all(k in given and given[k] == v for k, v in named(f["inputs"]).items())
               for f in frozen["wall"])


def require_permission(args, models, ids, rows):
    """refuse to solve a frozen row unless the permission of the launch is on this machine and names this checkout,
    its commit, the models and the output directory.  It is not a file of the repository, so no clone carries it, and
    it names one checkout, so it does not work in another."""
    if not any(is_frozen(rid, rows[rid]) for rid in ids):
        return
    refuse = lambda why: SystemExit(f"refused: frozen rows are not solved without the permission of the launch ({why})")
    path = Path(os.environ.get("B1D_SCORED_RUN") or PERMISSION).expanduser().resolve()
    if path.is_relative_to(ROOT.resolve()):
        raise refuse("it must lie outside the repository")
    try:
        given = json.loads(path.read_text(encoding="utf-8"))
        repo, commit = Path(given["repo"]).resolve(), given["commit"]
        allowed, outs = set(given["models"]), given["out"]
        outs = {Path(x).resolve() for x in ([outs] if isinstance(outs, str) else outs)}
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise refuse(f"{path.name}: {type(e).__name__}") from None
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if repo != ROOT.resolve():
        raise refuse("it names another checkout")
    if not head or commit != head:
        raise refuse("it names another commit")
    if not set(models) <= allowed:
        raise refuse("it does not name these models")
    if Path(args.out).resolve() not in outs:
        raise refuse("it does not name this output directory")


# ---------------------------------------------------------------------------------------------------------------- runs list

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def machine():
    """processor and a short hash of the host's name (the name itself stays out of a public repository)."""
    cpu = platform.processor() or platform.machine()
    try:
        cpu = next(x.split(":", 1)[1].strip() for x in Path("/proc/cpuinfo").read_text().splitlines()
                   if x.startswith("model name"))
    except (OSError, StopIteration):
        pass
    return f"{cpu}; host {hashlib.sha256(socket.gethostname().encode()).hexdigest()[:8]}"


def append_run(paths, event):
    """one line, appended and never rewritten."""
    line = (json.dumps(event, sort_keys=True) + "\n").encode()
    for path in paths:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
        try:
            os.write(fd, line)
        finally:
            os.close(fd)


def row_header(row):
    return dict(inputs=S.inputs_of(row), w=row["w"], value_centre=row["value_centre"])


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, indent=1, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


# ----------------------------------------------------------------------------------------------------------------- plan

def plan(rows, wall_root=None):
    """[(solver, index, row ids)].  Wall cases as the solver's row map groups them (needs `wall_root` for the grouping);
    free shear one row a part, reported rows included (SPEC section 10 asks for their values)."""
    parts = []
    if wall_root is not None:
        rows_map = load(wall_root, "b1d_rows_map")
        cases = [c for path in S.ROW_FILES for c in rows_map.cases(path)]
        parts += [("wall", i, [r["row_id"] for r in group]) for i, (_, group) in enumerate(cases)]
    parts += [("free", i, [rid]) for i, rid in enumerate(r for r, row in rows.items() if row["family"] == "F7")]
    return parts


def part_path(out, model, solver, index):
    return Path(out) / "records" / f"{model}_{solver}_{index:03d}.json"


# ------------------------------------------------------------------------------------------------------- saved solves

def save_solves(b1d, directory):
    """keep every solve of the wall solver on disk as it finishes, so that a part cut off by a restart repeats none of
    them.  A solve is found again by all it is given: the set-up, model, grid, start, tolerance and the fields of the
    solution it continues from.  The solver is not changed; its `solve` is wrapped in this process.  Every fault of
    disk or memory, in the solve or in the saving, leaves as MachineFault."""
    real = b1d.solve
    directory = Path(directory)

    def solve(su, model, n, mult=1.0, tol=1e-8, guess=None):
        try:
            key = hashlib.sha256(repr((su, model, n, mult, tol, guess is None)).encode())
            if guess is not None:
                for name, a in [("x", guess.prob.x), *sorted(guess.F.items())]:
                    key.update(name.encode() + a.tobytes())
                key.update(repr(sorted(guess.g.items())).encode())
            path = directory / f"{key.hexdigest()}.pkl"
            found = path.exists()
            if found:                                                # our own file: its hash, then the pickle
                digest, data = path.read_bytes().split(b"\n", 1)
                if hashlib.sha256(data).hexdigest().encode() != digest:
                    path.unlink()
                    raise MachineFault(f"saved solve {path.name} was damaged; removed, run the part again")
                kind, value = pickle.loads(data)
        except Exception as exc:                                     # noqa: BLE001  nothing here is the model's
            exc = f"{type(exc).__name__}: {exc}"
            raise MachineFault(f"saved solve unreadable: {exc}") from None
        if not found:
            try:
                kind, value = "solution", real(su, model, n, mult, tol, guess)
            except (MemoryError, OSError) as exc:
                raise MachineFault(f"{type(exc).__name__} in the solve on {n} intervals: {exc}") from None
            except Exception as exc:                                 # noqa: BLE001  the solver turns it into a status
                if FAULT_TEXT.search(str(exc)):
                    raise MachineFault(f"{type(exc).__name__} in the solve on {n} intervals: {exc}") from None
                kind, value = "raised", exc
            try:
                directory.mkdir(parents=True, exist_ok=True)
                data = pickle.dumps((kind, value))
                tmp = path.with_suffix(".tmp")
                tmp.write_bytes(hashlib.sha256(data).hexdigest().encode() + b"\n" + data)
                os.replace(tmp, path)
            except Exception as exc:                                 # noqa: BLE001
                raise MachineFault(f"the solve on {n} intervals could not be saved: {type(exc).__name__}: {exc}") \
                    from None
        if kind == "raised":
            raise value
        return value

    b1d.solve = solve


def capture_finer(b1d, store):
    """keep what each start's `records` gives of the finer grids: the row map drops all of them when one start cannot
    run."""
    real = b1d.records

    def records(case, model, mult, limits, *args, **kw):
        out = real(case, model, mult, limits, *args, **kw)
        if kw.get("finer") is not None:
            store[mult] = kw["finer"]
        return out

    b1d.records = records


# ------------------------------------------------------------------------------------------------------------ wall part

def wall_part(root, model, index, rows, saved=None):
    b1d, rows_map = load(root, "b1d"), load(root, "b1d_rows_map")
    if saved is not None and hasattr(b1d, "solve"):
        save_solves(b1d, saved)
    captured = {}
    if hasattr(b1d, "records"):
        capture_finer(b1d, captured)
    case, group = [c for path in S.ROW_FILES for c in rows_map.cases(path)][index]
    beside = {}
    solved = rows_map.run_case(case, group, model, beside=beside)
    out = {}
    for row in group:
        rid = row["row_id"]
        out[rid] = dict(row_header(rows[rid]), solves=solved[rid])
        note = beside.get(rid, {})
        out[rid].update({k: note[k] for k in ("finer_grids", "gap_mean", "newton_correction",
                                              "newton_shift", "failed_checks") if k in note})
        if "finer_grids" not in out[rid] and captured:
            q = rows_map.quantity_key(row)
            found = [captured[m][q] for m in sorted(captured) if q in captured[m]]
            if found:
                out[rid]["finer_grids"] = {s: [f[s] for f in found] for s in found[0]}
        for key in ("newton_correction", "newton_shift"):           # the solver gives a non-finite one as inf
            if isinstance(out[rid].get(key), dict):
                out[rid][key] = {n: float(v) if v is not None and math.isfinite(v) else None if v is None else "inf"
                                 for n, v in out[rid][key].items()}
        if row["flow"] == "curved_channel" and "gap_mean" not in note:       # the solver drops it silently
            out[rid]["gap_mean_failed"] = "the solver gave no value (no accepted grid, or that solve did not converge)"
        missing = missing_labels(row, out[rid])
        if missing:                                                          # SPEC section 4: never silently
            raise RuntimeError(f"{rid}: the wall solver gave no {missing}; no record is written")
    if group[0]["flow"] in ROTATING:                       # SPEC section 4: the inertial-frame result, not scored
        lim = rows_map.limits(group)
        side = b1d.records(case, model, 1.0, lim, inertial=True)
        for row in group:
            start = side[rows_map.quantity_key(row)]["main"]
            if start.get("iteration_converged") and "value_tight" in start:
                out[row["row_id"]]["side"] = dict(inertial_frame=start["values"][1])
            else:
                out[row["row_id"]]["inertial_failed"] = "; ".join(start.get("attempts", [])) or \
                    "no accepted grid pair"
    return out


# ------------------------------------------------------------------------------------------------------------ free part

def free_start(free, flow, model, mult, limit, **kw):
    """one start of the free-shear solver, from its own raw record (FreeRun.raw): (start record in the scorer's format,
    its finer-grid entry or None, reason the procedure is unfinished or None, its largest residuals or None)."""
    run = free.FreeRun(flow, model, mult, limit, **kw)
    tol = run.tol
    run.run()
    run.refine()
    raw = run.raw()
    converged = [e for e in raw["solves"] if e["status"] == "converged"]
    for e in converged:
        if not all(isinstance(e.get(k), float) and math.isfinite(e[k])
                   for k in ("residual", "scaled_residual", "newton_step", "tol")):
            raise RuntimeError(f"the free-shear solver gave no residual for a converged {e.get('stage')!r} solve; a "
                               "record without it is refused")
        if not (e["scaled_residual"] < e["tol"] and e["newton_step"] < 100 * e["tol"]):   # the solver's own criterion
            raise RuntimeError(f"a free-shear {e.get('stage')!r} solve is called converged and does not meet the "
                               "solver's residual criterion")
    nut = None
    if getattr(run, "layer", None) is not None:          # the accepted grid; elsewhere the value decides nothing
        _, length, biggest = run.layer.measure(run.U)
        nut = float(biggest / length)
    rec, unfinished = start_of(raw, tol, nut)
    finer = raw["finer_grids"]
    if (raw["status"] in ("turbulent", "laminar") or "value_tight" in rec) and not finer:
        raise RuntimeError("the free-shear solver gave no finer grids for an accepted pair (SPEC section 4)")
    if finer:
        finer = {k: finer[k] for k in ("grids", "values", "labels", "failures") if k in finer}
    worst = {k: max(e[k] for e in converged) for k in ("residual", "scaled_residual")} if converged else None
    failed = failed_checks(raw["solves"])                            # SPEC: check solves
    if failed:
        worst = dict(worst or {}, failed_checks=failed)
    return rec, finer, unfinished, worst


def failed_checks(solves):
    """every grid a check rejected, from FreeRun.raw()["solves"]: a failed solve other than those of the grid
    sequence, and a level 0 whose domain did not settle (every solve converged there, the next grid starts over).  A
    doubled domain is named by the grid it checks: after one was kept, the solver records the later ones at the grid it
    started from, and domain xF checks F/2 times that."""
    out = []
    for i, e in enumerate(solves):
        stage = e["stage"]
        if e["status"] != "converged":
            if stage in ("grid", "finer grid"):
                continue
            domain = re.fullmatch(r"domain x(\d+)", stage)
            grid = e["grid"] * int(domain.group(1)) // 2 if domain else e["grid"]
            out.append(f"{stage} on {grid} intervals failed to iterate")
        elif stage == "level 0":
            after = solves[i + 1] if i + 1 < len(solves) else None
            if after is None or (after["stage"] == "level 0" and after["grid"] != e["grid"]):
                out.append(f"the domain did not settle at level 0 on {e['grid']} intervals")
    return out


def _good(e):
    return e["status"] == "converged" and e["value"] is not None and math.isfinite(e["value"])


def start_of(raw, tol, nut):
    """(start record without its number, unfinished reason or None) from FreeRun.raw()."""
    status, why, solves = raw["status"], raw["why"], raw["solves"]
    out = dict(iteration_converged=True, tol=tol, tol_tight=tol / 10, solver_status=status)
    # the finer grids only print (SPEC section 4) and follow even a failed step 3; after a failed check solve the
    # solver repeats the procedure from level 0, so only the last pass's grid solves may form a pair here
    last = next(e for e in reversed(solves) if e["stage"] != "finer grid")
    starts = [i for i, e in enumerate(solves) if e["stage"] == "level 0"
              and (i == 0 or solves[i - 1]["stage"] != "level 0")]
    this_pass = solves[starts[-1] if starts else 0:]

    def stopped(intervals, attempts):
        for k in ("ambient_sequence", "domain_sequence", "grids", "values", "value_tight", "nut_max"):
            out.pop(k, None)
        out.update(iteration_converged=False, grid=intervals, attempts=attempts)

    before_grid = last["stage"] not in ("grid", "tolerance / 10")
    if status == "unconverged" and before_grid and (not _good(last) or why.endswith("the domain did not settle at level 0")):
        stopped(last["grid"], [why])
        return out, None
    out["ambient_sequence"] = [s for _, s in raw["ambient_sequence"]]
    if status == "cannot run":
        return out, None
    out["domain_sequence"] = [s for _, s in raw["domain_sequence"]]
    if why == "S still changes with the domain":
        return out, None
    pair = raw["pair"]
    if pair:
        if nut is None:
            raise RuntimeError("no layer to take the laminar measure from")
        out.update(grids=list(pair["grids"]), values=list(pair["values"]), nut_max=nut)
        if raw["value_tight"] is not None:
            out["value_tight"] = raw["value_tight"]
        else:                                                        # the tighter solve did not converge
            stopped(last["grid"], [why])
        return out, None
    if why != "grid doubling to 25600 not met":
        raise RuntimeError(f"a free-shear run ended {status!r} without an accepted pair: {why}")
    grid = [e for e in this_pass if e["stage"] == "grid"]
    if not grid:                                  # only the finest grid passed its checks: it has no coarser partner
        stopped(max(e["grid"] for e in this_pass), [why])
        short = out["grid"] < 25600
        return out, (f"the grids stop at {out['grid']} intervals" if short else None)
    if len(grid) > 1 and _good(grid[-2]) and _good(grid[-1]):        # both solved, more than the limit apart
        if nut is None:
            raise RuntimeError("no layer to take the laminar measure from")
        out.update(grids=[grid[-2]["grid"], grid[-1]["grid"]], values=[grid[-2]["value"], grid[-1]["value"]],
                   nut_max=nut)
    else:
        stopped(grid[-1]["grid"],
                [f"the iteration did not converge on {e['grid']} intervals" for e in grid if not _good(e)] or [why])
    short = grid[-1]["grid"] < 25600
    return out, (f"the grids stop at {grid[-1]['grid']} intervals" if short else None)


def free_part(root, model, index, rows):
    free = load(root, "b1d_free")
    rid = [r for r, row in rows.items() if row["family"] == "F7"][index]
    row, flow = rows[rid], rid.split(".")[-1]
    starts, finer, unfinished, residuals, failed = [], [], [], [], []
    for k, mult in ((1, 1.0), (2, 10.0)):
        rec, fine, why, worst = free_start(free, flow, model, mult, lambda s: S.step2_limit(row, s))
        failed += [f"start {k}: {x}" for x in (worst or {}).pop("failed_checks", [])]
        residuals += [dict(worst, start=k)] if worst else []
        starts.append(dict(rec, start=k))
        finer += [dict(fine, start=k)] if fine else []
        unfinished += [f"start {k}: {why}"] if why else []
    out = dict(row_header(row), solves={"main": {"starts": starts}})
    if finer:
        out["finer_grids"] = {"main": finer}
    if residuals:
        out["residuals"] = {"main": residuals}
    if failed:
        out["failed_checks"] = failed
    if unfinished:
        out["unfinished"] = "; ".join(unfinished)
    return {rid: out}


# ------------------------------------------------------------------------------------------------------- version 1 part

def v1_parts(rows):
    """[(solver, index, row ids)] of version 1; the held-back flow has no part."""
    import b1d_v1_rows  # noqa: PLC0415  imports turbmom from this checkout: not at top, the reference parts differ
    return [("free" if rows[ids[0]]["family"] == "F7" else "wall", i, ids)
            for i, (_, ids) in enumerate(b1d_v1_rows.plan(rows))]


def v1_part(index, rows):
    import b1d_v1_rows  # noqa: PLC0415
    case, ids = b1d_v1_rows.plan(rows)[index]
    return b1d_v1_rows.solve_part(case, ids, rows)


# ---------------------------------------------------------------------------------------------------------------- runs

def part_rows(args, solver, model, index, rows):
    if model == V1:
        return next(ids for s, i, ids in v1_parts(rows) if (s, i) == (solver, index))
    if solver == "free":
        return [[r for r, row in rows.items() if row["family"] == "F7"][index]]
    return next(ids for s, i, ids in plan(rows, args.wall_root) if (s, i) == (solver, index))


def run_part(args, solver, model, index):
    """one part: refused if its rows were solved before under another --out (unless that run is named and the reason
    given), listed in the run list when it starts and when it ends, and written only if nothing went wrong."""
    lists = [Path(args.out) / "runs.jsonl", ledger_of(getattr(args, "ledger", None))]
    rows = S.load_rows()
    require_permission(args, [model], part_rows(args, solver, model, index, rows), rows)     # every route solves here
    lock = Path(args.out) / "running" / f"{model}_{solver}_{index:03d}.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with open(lock, "ab") as held:                             # released by the system when the process ends
        try:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit(f"refused: {model} {solver} {index:03d} is running in another process") from None
        with open(global_lock(out_id(args.out), model), "ab") as everywhere:    # seen if the directory is moved
            fcntl.flock(everywhere, fcntl.LOCK_SH)
            solve_and_record(args, solver, model, index, lists)


def solve_and_record(args, solver, model, index, lists):
    rows = S.load_rows()
    ids = part_rows(args, solver, model, index, rows)
    events = read_runs(lists)
    mine = out_id(args.out)
    before = [e for e in events if e["event"] == "written" and e["model"] == model and set(e["rows"]) & set(ids)]
    repeat_of, reason = getattr(args, "repeat_of", None), getattr(args, "reason", None)
    if before and not part_path(args.out, model, solver, index).exists():
        if not (repeat_of in {e["out"] for e in before} and reason and reason.strip()):
            raise SystemExit(f"refused: {model} {solver} {index:03d} was solved before (run "
                             f"{', '.join(sorted({e['out'] for e in before}))}); to solve it again give --repeat-of "
                             "<that run> and --reason")
    attempt = 1 + sum(e["event"] == "start" and e["model"] == model and e["rows"] == ids and e["out"] == mine
                      for e in events)
    event = dict(model=model, solver=solver, index=index, rows=ids, out=mine, machine=machine(), attempt=attempt)
    last = [e for e in events if e["model"] == model and e["rows"] == ids]
    if last and (last[-1].get("fault") or last[-1]["event"] == "start"):       # SPEC: fault and repeat are logged
        event["repeat_after_fault"] = True
    if before:
        event.update(repeat_of=repeat_of, reason=reason)
    began = now()
    append_run(lists, dict(event, event="start", time=began))
    try:
        saved = None
        if model == V1:
            prov, solved = provenance(ROOT, V1), v1_part(index, rows)
        else:
            root = args.wall_root if solver == "wall" else args.free_root
            prov = provenance(root, solver)
            if solver == "wall":
                made = hashlib.sha256(json.dumps(prov["source_sha256"], sort_keys=True).encode()).hexdigest()[:12]
                saved = Path(args.out) / "solves" / f"{model}_{index:03d}_{made}"   # other sources: other directory
                solved = wall_part(root, model, index, rows, saved=saved)
            else:
                solved = free_part(root, model, index, rows)
            refuse_faults(solved)
            left = [f"{rid}: {x}" for rid, r in solved.items() for x in unfinished_starts(r)]
            if left:
                raise RuntimeError(f"SPEC section 4 is not finished, no record is written: {'; '.join(left)}")
        record = dict(format=RECORD_FORMAT, model=model, solver=solver, provenance=prov, rows=solved,
                      run=dict(start=began, end=now(), machine=event["machine"], attempt=attempt, out=mine))
        path = part_path(args.out, model, solver, index)
        write(path, record)
    except BaseException as exc:
        fault = isinstance(exc, (MachineFault, MemoryError, OSError, KeyboardInterrupt))
        append_run(lists, dict(event, event="failed", fault=fault, time=now(),
                               error=scrub(f"{type(exc).__name__}: {exc}")[:500]))
        raise
    append_run(lists, dict(event, event="written", time=now(),
                           record_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    if saved is not None:                                      # the record holds all of it now
        shutil.rmtree(saved, ignore_errors=True)


def all_parts(args):
    """this machine's parts: every M-th of the full list for --machine m/M, so the machines' records never overlap.
    The slow parts (SST on the curved channel, adapter.md) stand first, so that they spread over machines and
    shards."""
    rows = S.load_rows()
    if args.v1:
        parts = [(V1, solver, i) for solver, i, _ in v1_parts(rows)]
    else:
        cases = [c for c in plan(rows, args.wall_root) if not (args.wall_only and c[0] == "free")]
        slow = {(solver, i) for solver, i, ids in cases if rows[ids[0]]["flow"] == "curved_channel"}
        parts = [(m, solver, i) for solver, i, _ in cases for m in MODELS if m in args.model]
        parts.sort(key=lambda p: not (p[0] == "sst" and p[1:] in slow))          # stable: the rest keep their order
    m, of = machine_of(args.machine)
    return parts[m - 1::of]


def slow_set(args):
    """SST on the curved channel: no bound on their run time, so they have a shard of their own."""
    if args.v1:
        return set()
    if "sst" not in args.model:
        return set()
    rows = S.load_rows()
    return {("sst", solver, i) for solver, i, ids in plan(rows, args.wall_root) if rows[ids[0]]["flow"] == "curved_channel"}


def shard_parts(args, k, n):
    """the parts of shard k of n on this machine.  With slow parts and n > 1 the last shard takes them and no others;
    with one process they come last."""
    parts, slow = all_parts(args), slow_set(args)
    mine = [p for p in parts if p in slow]
    rest = [p for p in parts if p not in slow]
    if not mine:
        return rest[k - 1::n]
    if n == 1:
        return rest + mine
    return mine if k == n else rest[k - 1::n - 1]


def machine_of(text):
    try:
        m, of = (int(x) for x in text.split("/"))
    except ValueError:
        raise SystemExit("--machine m/M") from None
    if not 1 <= m <= of:
        raise SystemExit("--machine m/M with 1 <= m <= M")
    return m, of


def merge(args):
    """copy the records of several output directories into one.  Refused: two different files of one name, and records
    of one solver made with different solver sources.  Nothing is copied then."""
    ledger = ledger_of(args.ledger)
    busy = sorted({m for d in args.sources for m in running_models(d)})   # these go in whole later, or not at all
    files, hashes = {}, {}
    for directory in [*args.sources, args.out]:
        for path in sorted((Path(directory) / "records").glob("*.json")):
            data = path.read_bytes()
            if files.setdefault(path.name, data) != data:
                raise SystemExit(f"refused: {path.name} differs between the directories")
            rec = json.loads(data)
            made = (V1 if rec["model"] == V1 else rec["solver"], rec["provenance"]["source_sha256"])
            if hashes.setdefault(made[0], made[1]) != made[1]:
                raise SystemExit(f"refused: {path} was solved with other {made[0]} sources than the rest")
    if not files:
        raise SystemExit("refused: no records found")
    target = Path(args.out) / "records"
    target.mkdir(parents=True, exist_ok=True)
    for listed in [Path(args.out) / "runs.jsonl", ledger]:
        have = {json.dumps(e, sort_keys=True) for e in read_runs([listed])}
        for event in read_runs([Path(d) / "runs.jsonl" for d in args.sources]):
            if json.dumps(event, sort_keys=True) not in have:
                append_run([listed], event)
    (Path(args.out) / ELSEWHERE).write_text(json.dumps(busy) + "\n", encoding="utf-8")
    if busy:
        print(f"still running, left out by the adapter until merged again: {', '.join(busy)}")
    for name, data in files.items():
        tmp = (target / name).with_suffix(".tmp")
        tmp.write_bytes(data)
        os.replace(tmp, target / name)
    print(f"{len(files)} records in {target}")
    return 0


def run_shard(args):
    """the parts of one shard, one after the other, each in its own process (the two solvers come from different
    checkouts).  A part that fails is reported and the others go on; the exit status is then 1."""
    k, n = (int(x) for x in args.shard.split("/"))
    if not 1 <= k <= n <= MAX_JOBS:
        raise SystemExit(f"--shard k/n with n <= {MAX_JOBS}")
    failed, rows = [], S.load_rows()
    for model, solver, index in shard_parts(args, k, n):          # nothing is launched that would be refused
        require_permission(args, [model], part_rows(args, solver, model, index, rows), rows)
    for model, solver, index in shard_parts(args, k, n):
        if part_path(args.out, model, solver, index).exists():
            continue
        cmd = [sys.executable, str(Path(__file__).resolve()), "part", "--model", model, "--solver", solver,
               "--index", str(index), "--out", args.out, "--wall-root", args.wall_root, "--free-root",
               args.free_root, "--run-rows", "--ledger", args.ledger] + repeat_args(args)
        code = subprocess.run(cmd).returncode
        print(f"{model} {solver} {index:03d}: {'written' if code == 0 else f'FAILED ({code})'}", flush=True)
        if code:
            failed.append((model, solver, index))
    if failed:
        print(f"{len(failed)} parts failed")
    return 1 if failed else 0


def repeat_args(args):
    return (["--repeat-of", args.repeat_of, "--reason", args.reason or ""]
            if getattr(args, "repeat_of", None) else [])


def shard_log(args, out, k):
    """the log of shard k: its own name for every way of sharing out, and a new one after a finished run that left
    parts unwritten.  No log is ever deleted or overwritten."""
    base = f"shard{k}of{args.jobs}" + ("-wall" if args.wall_only else "") + ("-v1" if args.v1 else
                                                                            "-" + "-".join(sorted(args.model)))
    left = [p for p in shard_parts(args, k, args.jobs) if not part_path(out, *p).exists()]
    attempt = 1
    while True:
        name = base if attempt == 1 else f"{base}.a{attempt}"
        log = out / f"{name}.log"
        finished = log.exists() and any(x.startswith("DONE exit") for x in log.read_text().splitlines())
        if not (finished and left):
            return out / name, log
        attempt += 1


def start(args):
    """launch or re-launch the shards through tools/run_resumable.sh."""
    if not 1 <= args.jobs <= MAX_JOBS:
        raise SystemExit(f"--jobs 1 to {MAX_JOBS}")
    out = Path(args.out).resolve()
    ledger = ledger_of(args.ledger).resolve()
    rows = S.load_rows()
    for model, solver, index in all_parts(args):                  # nothing is launched that would be refused
        require_permission(args, [model], part_rows(args, solver, model, index, rows), rows)
    print(f"run {out_id(out)} ({out})")
    for k in range(1, args.jobs + 1):
        name, log = shard_log(args, out, k)
        cmd = [str(ROOT / "tools" / "run_resumable.sh"), str(name), str(log),
               str(out / "records" / "*.json"), "--", sys.executable, str(Path(__file__).resolve()), "shard",
               "--shard", f"{k}/{args.jobs}", "--out", str(out), "--wall-root", str(Path(args.wall_root).resolve()),
               "--free-root", str(Path(args.free_root).resolve()), "--machine", args.machine, "--ledger", str(ledger),
               "--run-rows"] + (["--v1"] if args.v1 else ["--model", *args.model]) + (["--wall-only"] if args.wall_only else []) \
            + repeat_args(args)
        subprocess.run(cmd, cwd=ROOT, check=True)
    return 0


def verification(args):
    """the same record path on a committed verification case of a solver (never a row); used by the tests."""
    if args.solver == "wall":
        b1d = load(args.wall_root, "b1d")
        if args.saved:
            save_solves(b1d, args.saved)
        cases = json.loads((Path(args.wall_root) / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]
        lim = {q: (lambda v: 1e-3 * abs(v)) for q in args.quantity}
        runs = [b1d.records(cases[args.case], args.model, mult, lim) for mult in (1.0, 10.0)]
        out = {q: {s: {"starts": [runs[0][q][s], runs[1][q][s]]} for s in runs[0][q]} for q in lim}
    else:
        free = load(args.free_root, "b1d_free")
        if args.case != "mixing_r03":
            raise SystemExit("mixing_r03 is the only free-shear flow that is not a row")
        starts, unfinished = [], []
        for k, mult in ((1, 1.0), (2, 10.0)):
            rec, _, why, _ = free_start(free, args.case, args.model, mult, lambda s: 1e-3 * abs(s))
            starts.append(dict(rec, start=k))
            unfinished += [why] if why else []
        out = {"S": {"main": {"starts": starts}}}
    write(Path(args.out), out)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("plan", "start", "shard", "part", "verification", "merge"))
    ap.add_argument("sources", nargs="*", help="merge: the output directories to copy from")
    ap.add_argument("--machine", default="1/1", help="m/M: this machine's share of the parts")
    ap.add_argument("--wall-only", action="store_true", help="no free-shear rows: they stay \"not run\"")
    ap.add_argument("--out")
    ap.add_argument("--ledger", default=str(ROOT / RUN_LIST), help="the append-only list of runs, committed with results")
    ap.add_argument("--repeat-of", help="the run (its id) that solved these rows before")
    ap.add_argument("--reason", help="why they are solved again")
    ap.add_argument("--wall-root", default=str(ROOT))
    ap.add_argument("--free-root", default=str(ROOT))
    ap.add_argument("--run-rows", action="store_true", help="required to solve benchmark rows")
    ap.add_argument("--jobs", type=int, default=MAX_JOBS)
    ap.add_argument("--shard")
    ap.add_argument("--model", nargs="+", choices=(*MODELS, V1),
                    help="start, shard: the reference models to solve, named (no default); part: one model")
    ap.add_argument("--v1", action="store_true", help="version 1 of our rule, not the reference models")
    ap.add_argument("--solver", choices=("wall", "free"))
    ap.add_argument("--index", type=int)
    ap.add_argument("--case")
    ap.add_argument("--saved", help="verification: keep and reuse the wall solver's solves here")
    ap.add_argument("--quantity", nargs="+")
    args = ap.parse_args(argv)
    if args.command == "plan" and args.v1:
        parts = v1_parts(S.load_rows())
        for solver, i, ids in parts:
            print(f"{solver} {i:03d}: {' '.join(ids)}")
        print(f"{len(parts)} parts, {sum(len(p[2]) for p in parts)} rows")
        return 0
    if args.command == "plan":
        parts = [p for p in plan(S.load_rows(), args.wall_root) if not (args.wall_only and p[0] == "free")]
        for solver, i, ids in parts:
            print(f"{solver} {i:03d}: {' '.join(ids)}")
        print(f"{len(parts)} cases x {len(MODELS)} models = {len(parts) * len(MODELS)} parts")
        return 0
    if args.command in ("merge", "start", "shard", "part"):
        try:
            ledger_of(args.ledger)
        except AdapterError as e:
            raise SystemExit(f"refused: {e}") from None
    if args.command == "merge":
        return merge(args)
    if args.sources:
        raise SystemExit("only merge takes directories")
    if args.command in ("part", "verification"):
        if not args.model or len(args.model) != 1:
            raise SystemExit(f"{args.command} takes one --model")
        args.model = args.model[0]
    if args.command == "verification":
        return verification(args)
    if not args.run_rows:
        raise SystemExit("this command solves benchmark rows: give --run-rows")
    if args.command in ("start", "shard") and not args.v1 and (not args.model or V1 in args.model):
        raise SystemExit("give --model with the reference models to solve, for example --model sa kw (no default)")
    if args.command == "start":
        return start(args)
    if args.command == "shard":
        return run_shard(args)
    run_part(args, args.solver, args.model, args.index)
    return 0


if __name__ == "__main__":
    sys.exit(main())
