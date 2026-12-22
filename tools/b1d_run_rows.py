#!/usr/bin/env python3
"""Solve the B1D rows for the reference models and write the records tools/b1d_adapter.py reads.

    python tools/b1d_run_rows.py plan
    python tools/b1d_run_rows.py start --out DIR --wall-root R1 --free-root R2 --run-rows     # 4 resumable processes
    python tools/b1d_run_rows.py shard --shard 1/4 --out DIR ... --run-rows                  # what `start` launches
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
    solved = rows_map.run_case(case, group, model)
    out = {}
    for row in group:
        out[row["row_id"]] = dict(row_header(rows[row["row_id"]]), solves=solved[row["row_id"]])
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
    """the raw numbers of one start of the free-shear solver, in the scorer's start format.  The solver returns only a
    status and a value, so every solve it makes is recorded here and matched with its own history of changes; if the two
    do not match, the solver has changed and this stops."""

    class Recorder(free.FreeRun):
        def solve(self, layer, U, g, edge, cold=False):
            ok = super().solve(layer, U, g, edge, cold)
            call = dict(n=int(layer.n - 1), tol=self.tol, ok=bool(ok))
            if ok:
                s = float(self.S(layer, U, g))
                _, length, nut = layer.measure(U)
                if math.isfinite(s) and math.isfinite(nut / length):
                    call.update(S=s, ratio=float(nut / length))
            self.calls.append(call)
            return ok

    run = Recorder(flow, model, mult, limit, **kw)
    run.calls = []
    tol = run.tol
    run.run()
    in_run = len(run.calls)
    run.refine()
    return assemble(run.calls, in_run, run.history, getattr(run, "level", None), run.status, run.why, tol)


def assemble(calls, in_run, history, level, status, why, tol):
    """(start record without its number, reason the procedure is unfinished or None)."""
    out = dict(iteration_converged=True, tol=tol, tol_tight=tol / 10, solver_status=status)
    last = calls[-1]
    diverged = not last["ok"] or "S" not in last
    if status == "unconverged" and (diverged or why == "the domain did not settle at level 0"):
        out.update(iteration_converged=False, grid=last["n"], attempts=[why])
        unfinished = None
        if why == "iteration did not converge on a finer grid" and last["n"] < 25600:
            unfinished = (f"the free-shear solver stopped at {last['n']} intervals after a failed iteration; SPEC "
                          "section 4 keeps doubling to 25600")
        return out, unfinished

    def same(stage, expected):
        got = [h for name, h in history if name == stage]
        if len(got) != 1 or not math.isclose(got[0], expected, rel_tol=1e-9, abs_tol=1e-12):
            raise RuntimeError(f"the recorded solves do not match the solver's history at {stage!r}")

    run_calls = calls[:in_run]
    if status == "cannot run":
        ambient, domain = run_calls[-9:], []
    else:
        doubled = sum(1 for name, _ in history if name.startswith("domain "))
        if level is None or doubled < 1:
            raise RuntimeError(f"no ambient level or domain doubling recorded for a run that ended {status!r}: {why}")
        domain = run_calls[-doubled:]
        ambient = run_calls[-doubled - (level + 1):-doubled]
    for j in range(1, len(ambient)):
        same(f"ambient {j}", abs(ambient[j]["S"] - ambient[j - 1]["S"]) / abs(ambient[j]["S"]))
    out["ambient_sequence"] = [c["S"] for c in ambient]
    if status == "cannot run":
        return out, None
    chain = [ambient[-1]] + domain
    for k in range(1, len(chain)):
        same(f"domain x{2 ** k}", abs(chain[k]["S"] / chain[k - 1]["S"] - 1))
    out["domain_sequence"] = [c["S"] for c in chain]
    if why == "S still changes with the domain":
        return out, None

    refine = calls[in_run:]
    grids = [chain[-2]] + [c for c in refine if c["tol"] == tol]
    tight = [c for c in refine if c["tol"] < tol]
    if len(grids) < 2:
        raise RuntimeError(f"no grid doubling recorded: {why}")
    for a, b in zip(grids, grids[1:]):
        same(f"grid n={b['n']}", abs(a["S"] / b["S"] - 1))
    out.update(grids=[grids[-2]["n"], grids[-1]["n"]], values=[grids[-2]["S"], grids[-1]["S"]],
               nut_max=grids[-1]["ratio"])
    if tight:
        out["value_tight"] = tight[-1]["S"]
    elif status != "unconverged":
        raise RuntimeError("no solve at the tighter tolerance recorded")
    return out, None


def free_part(root, model, index, rows):
    free = load(root, "b1d_free")
    rid = [r for r, row in rows.items() if row["family"] == "F7"][index]
    row, flow = rows[rid], rid.split(".")[-1]
    starts, unfinished = [], []
    for k, mult in ((1, 1.0), (2, 10.0)):
        rec, why = free_start(free, flow, model, mult, lambda s: S.step2_limit(row, s))
        starts.append(dict(rec, start=k))
        unfinished += [f"start {k}: {why}"] if why else []
    out = dict(row_header(row), solves={"main": {"starts": starts}})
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
    rows = S.load_rows()
    if args.v1:
        return [(V1, solver, i) for solver, i, _ in v1_parts(rows)]
    return [(m, solver, i) for solver, i, _ in plan(rows, args.wall_root) for m in MODELS]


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
               "--free-root", str(Path(args.free_root).resolve()), "--run-rows"] + (["--v1"] if args.v1 else [])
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
            rec, why = free_start(free, args.case, args.model, mult, lambda s: 1e-3 * abs(s))
            starts.append(dict(rec, start=k))
            unfinished += [why] if why else []
        out = {"S": {"main": {"starts": starts}}}
    write(Path(args.out), out)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("plan", "start", "shard", "part", "verification"))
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
