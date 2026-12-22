#!/usr/bin/env python3
"""Solve the B1D rows for the reference models and write the records tools/b1d_adapter.py reads.

    python tools/b1d_run_rows.py plan
    python tools/b1d_run_rows.py start --out DIR --wall-root R1 --free-root R2 --run-rows     # 4 resumable processes
    python tools/b1d_run_rows.py shard --shard 1/4 --out DIR ... --run-rows                  # what `start` launches
    python tools/b1d_run_rows.py start ... --machine 2/3                                     # one of three machines
    python tools/b1d_run_rows.py merge --out ALL DIR1 DIR2 DIR3                              # their records together
    python tools/b1d_run_rows.py plan --v1;  start --v1 --out DIR --run-rows                 # version 1 of our rule

`--run-rows` is required by every command that solves rows.  One part is one case (or one free-shear row) with one
model, both starts; its record is written whole or not at all, and a part with a record is not solved again, so a
resumed run ends with the same files.  Nothing here compares a solution with a centre or a band: a row's centre and
band enter only the starting friction velocity and the step-2 limit, as SPEC section 4 names.  By default S-A,
k-omega 2006 and SST only.  `--v1` runs version 1 of our rule instead (turbmom.b1d_v1 of this checkout): rough walls
are recorded as "cannot run"; injection/suction is held back and never solved.  Not before SPEC section 9 allows it.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_score as S  # noqa: E402
from b1d_adapter import RECORD_FORMAT, SOURCES, V1, V1_SOURCES  # noqa: E402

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


def provenance(root, solver):
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True,
                            check=True).stdout.strip()
    return dict(commit=commit, script="tools/b1d_run_rows.py",
                source_sha256={f: hashlib.sha256((Path(root) / f).read_bytes()).hexdigest()
                               for f in (V1_SOURCES if solver == V1 else SOURCES[solver])})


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


# ------------------------------------------------------------------------------------------------------------ wall part

def wall_part(root, model, index, rows):
    b1d, rows_map = load(root, "b1d"), load(root, "b1d_rows_map")
    case, group = [c for path in S.ROW_FILES for c in rows_map.cases(path)][index]
    beside = {}
    solved = rows_map.run_case(case, group, model, beside=beside)
    out = {}
    for row in group:
        rid = row["row_id"]
        out[rid] = dict(row_header(rows[rid]), solves=solved[rid])
        note = beside.get(rid, {})
        out[rid].update({k: note[k] for k in ("finer_grids", "gap_mean") if k in note})
        if row["flow"] == "curved_channel" and "gap_mean" not in note:       # the solver drops it silently
            out[rid]["gap_mean_failed"] = "the solver gave no value (no accepted grid, or that solve did not converge)"
    if group[0]["flow"] in ROTATING:                       # SPEC section 4: the inertial-frame result, not scored
        lim = rows_map.limits(group)
        side = b1d.records(case, model, 1.0, lim, inertial=True)
        for row in group:
            start = side[rows_map.quantity_key(row)]["main"]
            if start.get("iteration_converged") and "value_tight" in start:
                out[row["row_id"]]["side"] = dict(inertial_frame=start["values"][1])
    return out


# ------------------------------------------------------------------------------------------------------------ free part

def free_start(free, flow, model, mult, limit, **kw):
    """one start of the free-shear solver: (start record in the scorer's format, its finer-grid entry or None, reason
    the procedure is unfinished or None).  The numbers are the solver's own record of each solve; the subclass only adds
    to each entry the laminar measure and the fields, which the finer grids start from."""

    class Recorder(free.FreeRun):
        def solve(self, layer, U, g, edge, cold=False):
            ok = super().solve(layer, U, g, edge, cold)
            if ok:
                _, length, nut = layer.measure(U)
                self.record[-1].update(ratio=float(nut / length),
                                       state=(layer, {k: v.copy() for k, v in U.items()}, dict(g), edge))
            return ok

    run = Recorder(flow, model, mult, limit, **kw)
    tol = run.tol
    run.run()
    run.refine()
    rec, chain, unfinished = assemble(run.record, run.status, run.why, tol)
    finer = finer_grids(free, run, flow, model, chain, limit) if chain else None
    return rec, finer, unfinished


def _good(e):
    return e["status"] == "converged" and e["value"] is not None and math.isfinite(e["value"])


def assemble(record, status, why, tol):
    """(start record without its number, the grid chain up to an accepted pair or None, unfinished reason or None).
    `record`: the free-shear solver's list of solves, each with stage, grid (intervals), status and value."""
    out = dict(iteration_converged=True, tol=tol, tol_tight=tol / 10, solver_status=status)
    stages = {"level 0": [], "ambient": [], "domain": [], "grid": [], "tolerance": []}
    for e in record:
        key = "level 0" if e["stage"] == "level 0" else "grid" if e["stage"] == "grid" else e["stage"].split()[0]
        if key not in stages:
            raise RuntimeError(f"the free-shear solver records a stage this runner does not know: {e['stage']!r}")
        stages[key].append(e)
    ambient, domain, grid, tight = (stages[k] for k in ("ambient", "domain", "grid", "tolerance"))
    last = record[-1]

    def stopped(intervals, attempts):
        for k in ("ambient_sequence", "domain_sequence", "grids", "values", "value_tight", "nut_max"):
            out.pop(k, None)
        out.update(iteration_converged=False, grid=intervals, attempts=attempts)

    before_grid = last["stage"] not in ("grid", "tolerance / 10")
    if status == "unconverged" and before_grid and (not _good(last) or why == "the domain did not settle at level 0"):
        stopped(last["grid"], [why])
        return out, None, None
    if status == "cannot run":
        out["ambient_sequence"] = [e["value"] for e in ambient]
        return out, None, None
    if not ambient:
        raise RuntimeError(f"no ambient solve recorded for a run that ended {status!r}: {why}")
    out["ambient_sequence"] = [e["value"] for e in ambient]
    if not domain:
        raise RuntimeError(f"no domain doubling recorded for a run that ended {status!r}: {why}")
    chain = [ambient[-1]] + domain
    out["domain_sequence"] = [e["value"] for e in chain]
    if why == "S still changes with the domain":
        return out, None, None
    chain = [chain[-2]] + grid                             # the domain of the last doubling that changed nothing
    accepted = len(chain) > 1 and _good(chain[-2]) and _good(chain[-1])
    if why == "grid doubling to 25600 not met":
        failed = [f"the iteration did not converge on {e['grid']} intervals" for e in chain if not _good(e)]
        if accepted:                                       # both solved, and they differ by more than the limit
            out.update(grids=[chain[-2]["grid"], chain[-1]["grid"]], values=[chain[-2]["value"], chain[-1]["value"]],
                       nut_max=chain[-1]["ratio"])
        else:
            stopped(chain[-1]["grid"], failed or [why])
        short = chain[-1]["grid"] < 25600
        return out, None, (f"the grids stop at {chain[-1]['grid']} intervals" if short else None)
    if not accepted:
        raise RuntimeError(f"no accepted grid pair recorded for a run that ended {status!r}: {why}")
    out.update(grids=[chain[-2]["grid"], chain[-1]["grid"]], values=[chain[-2]["value"], chain[-1]["value"]],
               nut_max=chain[-1]["ratio"])
    if not tight:
        raise RuntimeError("no solve at the tighter tolerance recorded")
    if _good(tight[-1]):
        out["value_tight"] = tight[-1]["value"]
    else:
        stopped(tight[-1]["grid"], [why])
    return out, chain, None


def finer_grids(free, run, flow, model, chain, limit):
    """SPEC section 4: after an accepted pair the solve goes on to at least 3200 intervals.  The free-shear solver
    stops at the pair, so it is done here with its own layer, interpolation and solve; the entry and labels are those of
    the wall solver.  Status numbers are all in hand before this and are not touched."""
    accepted = chain[-1]
    base = accepted["value"]
    grids, values = [e["grid"] for e in chain], [e["value"] if _good(e) else None for e in chain]
    layer, U, g, edge = accepted["state"]
    later = []
    run.stage = "finer"
    while layer.n - 1 < FINE_N:
        new = free.Layer(flow, model, float(layer.x[-1]), 2 * (layer.n - 1))
        V, h = free.interpolate(layer, U, g, new, edge)
        W, q = {k: v.copy() for k, v in V.items()}, dict(h)
        ok = run.solve(new, V, h, edge) and _good(run.record[-1])
        value = run.record[-1]["value"] if ok else None
        layer, U, g = new, (V if ok else W), (h if ok else q)   # after a failure: the last solution, interpolated
        later.append(value)
        grids.append(new.n - 1)
        values.append(value)
    labels = []
    if any(v is None for v in later):
        labels.append(FINER_FAILED)
    if any(v is not None and abs(v - base) > limit(v) for v in later):
        labels.append(FINER_MOVED)
    return dict(grids=grids, values=values, labels=labels)


def free_part(root, model, index, rows):
    free = load(root, "b1d_free")
    rid = [r for r, row in rows.items() if row["family"] == "F7"][index]
    row, flow = rows[rid], rid.split(".")[-1]
    starts, finer, unfinished = [], [], []
    for k, mult in ((1, 1.0), (2, 10.0)):
        rec, fine, why = free_start(free, flow, model, mult, lambda s: S.step2_limit(row, s))
        starts.append(dict(rec, start=k))
        finer += [dict(fine, start=k)] if fine else []
        unfinished += [f"start {k}: {why}"] if why else []
    out = dict(row_header(row), solves={"main": {"starts": starts}})
    if finer:
        out["finer_grids"] = {"main": finer}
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

def run_part(args, solver, model, index):
    rows = S.load_rows()
    if model == V1:
        prov, solved = provenance(ROOT, V1), v1_part(index, rows)
    else:
        root = args.wall_root if solver == "wall" else args.free_root
        solve = wall_part if solver == "wall" else free_part
        prov, solved = provenance(root, solver), solve(root, model, index, rows)
    record = dict(format=RECORD_FORMAT, model=model, solver=solver, provenance=prov, rows=solved)
    write(part_path(args.out, model, solver, index), record)


def all_parts(args):
    """this machine's parts: every M-th of the full list for --machine m/M, so the machines' records never overlap.
    The slow parts (SST on the curved channel, adapter.md) stand first, so that they spread over machines and
    shards."""
    rows = S.load_rows()
    if args.v1:
        parts = [(V1, solver, i) for solver, i, _ in v1_parts(rows)]
    else:
        cases = plan(rows, args.wall_root)
        slow = {(solver, i) for solver, i, ids in cases if rows[ids[0]]["flow"] == "curved_channel"}
        parts = [(m, solver, i) for solver, i, _ in cases for m in MODELS]
        parts.sort(key=lambda p: not (p[0] == "sst" and p[1:] in slow))          # stable: the rest keep their order
    m, of = machine_of(args.machine)
    return parts[m - 1::of]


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
    failed = []
    for model, solver, index in all_parts(args)[k - 1::n]:
        if part_path(args.out, model, solver, index).exists():
            continue
        cmd = [sys.executable, str(Path(__file__).resolve()), "part", "--model", model, "--solver", solver,
               "--index", str(index), "--out", args.out, "--wall-root", args.wall_root, "--free-root",
               args.free_root, "--run-rows"]
        code = subprocess.run(cmd).returncode
        print(f"{model} {solver} {index:03d}: {'written' if code == 0 else f'FAILED ({code})'}", flush=True)
        if code:
            failed.append((model, solver, index))
    if failed:
        print(f"{len(failed)} parts failed")
    return 1 if failed else 0


def start(args):
    """launch or re-launch the shards through tools/run_resumable.sh."""
    if not 1 <= args.jobs <= MAX_JOBS:
        raise SystemExit(f"--jobs 1 to {MAX_JOBS}")
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    for k in range(1, args.jobs + 1):
        cmd = [str(ROOT / "tools" / "run_resumable.sh"), str(out / f"shard{k}"), str(out / f"shard{k}.log"),
               str(out / "records" / "*.json"), "--", sys.executable, str(Path(__file__).resolve()), "shard",
               "--shard", f"{k}/{args.jobs}", "--out", str(out), "--wall-root", str(Path(args.wall_root).resolve()),
               "--free-root", str(Path(args.free_root).resolve()), "--machine", args.machine,
               "--run-rows"] + (["--v1"] if args.v1 else [])
        subprocess.run(cmd, cwd=ROOT, check=True)
    return 0


def verification(args):
    """the same record path on a committed verification case of a solver (never a row); used by the tests."""
    if args.solver == "wall":
        b1d = load(args.wall_root, "b1d")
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
            rec, _, why = free_start(free, args.case, args.model, mult, lambda s: 1e-3 * abs(s))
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
    ap.add_argument("--out")
    ap.add_argument("--wall-root", default=str(ROOT))
    ap.add_argument("--free-root", default=str(ROOT))
    ap.add_argument("--run-rows", action="store_true", help="required to solve benchmark rows")
    ap.add_argument("--jobs", type=int, default=MAX_JOBS)
    ap.add_argument("--shard")
    ap.add_argument("--model", choices=(*MODELS, V1))
    ap.add_argument("--v1", action="store_true", help="version 1 of our rule, not the reference models")
    ap.add_argument("--solver", choices=("wall", "free"))
    ap.add_argument("--index", type=int)
    ap.add_argument("--case")
    ap.add_argument("--quantity", nargs="+")
    args = ap.parse_args(argv)
    if args.command == "plan" and args.v1:
        parts = v1_parts(S.load_rows())
        for solver, i, ids in parts:
            print(f"{solver} {i:03d}: {' '.join(ids)}")
        print(f"{len(parts)} parts, {sum(len(p[2]) for p in parts)} rows")
        return 0
    if args.command == "plan":
        parts = plan(S.load_rows(), args.wall_root)
        for solver, i, ids in parts:
            print(f"{solver} {i:03d}: {' '.join(ids)}")
        print(f"{len(parts)} cases x {len(MODELS)} models = {len(parts) * len(MODELS)} parts")
        return 0
    if args.command == "merge":
        return merge(args)
    if args.sources:
        raise SystemExit("only merge takes directories")
    if args.command == "verification":
        return verification(args)
    if not args.run_rows:
        raise SystemExit("this command solves benchmark rows: give --run-rows")
    if args.command == "start":
        return start(args)
    if args.command == "shard":
        return run_shard(args)
    run_part(args, args.solver, args.model, args.index)
    return 0


if __name__ == "__main__":
    sys.exit(main())
