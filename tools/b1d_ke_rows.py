#!/usr/bin/env python3
"""Solve the B1D wall rows with the further yardstick "ke" (Launder-Sharma; reports/turbmom_ops/b1d/baseline_ke.md).

    python tools/b1d_ke_rows.py plan
    python tools/b1d_ke_rows.py start --out DIR                       # trial: off-row stand-ins
    python tools/b1d_ke_rows.py start --out DIR --run-rows            # the rows: needs permission
    python tools/b1d_ke_rows.py part --index 0 --out DIR [--run-rows]
    python tools/b1d_ke_rows.py left --out DIR [--run-rows]           # parts without a record, and the failures
    ... any of them with --free                                      # the five scored free-shear rows (F7)

Without --run-rows every command runs on stand-in rows of off-row cases.  With it, a frozen row is solved only with the
permission of the launch: the same file, lock and frozen-row recognition as tools/b1d_run_rows.py (imported, not
edited), which must name this checkout, its commit, the model "ke" and the output directory.  Records go to
DIR/ke_records/ with their own run list: nothing here is a record the frozen adapter or publisher reads
(tools/b1d_ke_answers.py reads them).

Not solved: injection/suction (F4, held back: not verified), rough walls (F5: the model has no defined form; the reader
says so).  A wall run that is stopped goes on from its saved solves.  Free shear (--free) is a run of its own, one row a
part, solved by the frozen free-shear solver through the reference runner's free_part (imported, not edited); a part
keeps every finished solve on disk and goes on after the last one (save_free_solves; shown bit-identical off the rows in
validation/turbmom_b1d_ke_free_resume.log).  The two reported free-shear flows are not solved.

Beside every row solved in r (pipe, annulus, rotating pipe, curved channel, supersonic pipe) the value with the tensor
form of E is solved and stored ("e_tensor"): printed, never scored.  Sink rows store the accepted ambient level and, from
six reductions on, the floor test at that level.  Nothing here compares a solution with a centre or a band.
"""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_run_rows as R  # noqa: E402  the lock, the frozen rows, the run list, the saved solves
import b1d_score as S  # noqa: E402
from b1d_adapter import RUN_LIST, AdapterError, ledger_of, missing_labels, out_id, read_runs, scrub, unfinished_starts  # noqa: E402

MODEL = "ke"
COLUMN = "Launder-Sharma k-epsilon"
FORMAT = "b1d-ke-1"
NO_FORM = "no defined form"
LEDGER = "reports/turbmom_ops/b1d/ke_runs.jsonl"                  # append-only; committed with the values
OWN_WALL, OWN_TOOL = "src/turbmom/b1d_ke.py", "tools/b1d_ke_rows.py"
OWN_FREE = "src/turbmom/b1d_ke_free.py"
ALTERED = "validation/turbmom_b1d_ke_free_altered.json"      # constants of the altered model (never with --run-rows)
ALTERED_FLOWS = ("plane_jet", "round_jet", "plane_wake")
R_FLOWS = ("pipe", "annulus", "rotating_pipe", "curved_channel", "compressible_pipe")     # solved in r
# families not solved, and why (printed by the reader).  F4: coordinator, 2026-12-22, until verification is judged
NOT_SOLVED = {"F4": "not run: not verified", "F5": "cannot run", "F7": "not run: not part of this launch"}
# Friction velocity of EACH wall for the start (SPEC section 4 step 4), in the case's units, where the frozen row map
# copies the scored wall's value to the other.  Order: the walls in the solver's order (first at x0).
#  cp_cpqs (Uw = 1; FPG wall at x0): u_tau/Uw and tau_APG/tau_FPG, data/couette_poiseuille_cpqs/README_source.txt
#  cp_flowrate, Corenflos intermediate (Uq = 1; moving wall at x0): u_tau in m/s of corenflos_cases.dat over
#  Uq = Re_q nu / h = 5020 x 1.5e-5 / 0.0297 m/s
UQ = 5020 * 1.5e-5 / 0.0297
WALL_UTAU = {
    ("cp_cpqs", 3000.0, 0.0044): [0.09379, 0.09379 * 1.23e-3**0.5],
    ("cp_cpqs", 6000.0, 0.003824): [0.08762, 0.08762 * 3.37e-3**0.5],
    ("cp_cpqs", 6000.0, 0.003944): [0.08868, 0.08868 * 1.51e-3**0.5],
    ("cp_cpqs", 12000.0, 0.0032894): [0.08161, 0.08161 * 6.49e-3**0.5],
    ("cp_cpqs", 12000.0, 0.0034514): [0.08313, 0.08313 * 1.62e-3**0.5],
    ("cp_flowrate", 5020.0, 5940.0): [0.036 / UQ, 0.141 / UQ],
}
AMBIENT_FLOOR_TEST = 6                                            # reductions from which k outside is below the floor

# off-row stand-ins: (family, flow as in the row files, case_inputs, {quantity group: (quantity, guess for the start)})
TRIAL = (("F1", "channel", {"Re_tau": 700}, {"channel.Ub": ("Ub+", 20.0)}),
         ("F1", "annulus_axial", {"alpha": 0.3, "R_b": 8000},
          {"annulus_axial.Cf_inner": ("Cf", 0.0070), "annulus_axial.Cf_outer": ("Cf", 0.0062)}),
         ("F3", "curved_channel", {"Re_b": 15000, "r_c_over_H": 8.0},
          {"curved_channel.Cf_convex": ("Cf", 0.0055), "curved_channel.Cf_concave": ("Cf", 0.0065)}),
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
    return rows


def the_rows(run_rows):
    if run_rows:
        return S.load_rows()
    rows = trial_rows()
    frozen = [i for i, r in rows.items() if R.is_frozen(i, r)]
    if frozen:
        raise SystemExit(f"refused: trial stand-ins with the inputs of frozen rows: {', '.join(frozen)}")
    return rows


def free_rows(run_rows):
    """the five scored free-shear rows in the order of the row file; without run_rows one stand-in on the off-row
    mixing layer r = 0.3."""
    if run_rows:
        return {rid: r for rid, r in S.load_rows().items() if r["family"] == "F7" and r.get("scored", True)}
    rid = "trial.mixing_r03"
    row = dict(row_id=rid, family="F7", flow="mixing_layer", flow_kind="free", quantity="S",
               quantity_group="free_shear.S", value_unit="fraction of the centre", value_centre=0.07, w=0.05,
               case_inputs=dict(r=0.3), parameters={}, scored=False)
    if R.is_frozen(rid, row):
        raise SystemExit("refused: the trial stand-in has the inputs of a frozen row")
    return {rid: row}


def altered_rows():
    """stand-ins for the jets and the wake, solved ONLY with the altered model: the flows are those of frozen rows, the
    model is not the row's.  The centres are invented (they set the size of the step-2 limit only)."""
    rows = {}
    for flow in ALTERED_FLOWS:
        rid = f"altered.{flow}"
        rows[rid] = dict(row_id=rid, family="F7", flow=flow, flow_kind="free", quantity="S",
                         quantity_group="free_shear.S", value_unit="fraction of the centre", value_centre=0.1, w=0.05,
                         case_inputs={}, parameters={}, scored=False)
    return rows


def is_altered(args):
    on = bool(getattr(args, "altered", False))
    if on and (args.run_rows or not is_free(args)):
        raise SystemExit("refused: --altered goes with --free and never with --run-rows")
    return on


def alter(ke):
    """set the altered constants in the loaded solver; returns them."""
    given = json.loads((ROOT / ALTERED).read_text(encoding="utf-8"))
    new = {k: given[k] for k in ("CMU", "C2")}
    if any(new[k] == given["published"][k] for k in new):
        raise SystemExit("refused: the altered model has a published constant")
    for k, v in new.items():
        setattr(ke, k, v)
    return new


def is_free(args):
    return bool(getattr(args, "free", False))


def wall_key(case):
    second = {"cp_cpqs": ("Re", "P"), "cp_flowrate": ("Re_q", "Re_w")}.get(case["flow"])
    return (case["flow"], *(float(case[k]) for k in second)) if second else None


def cases(rows):
    """[(case with its starting guess, [rows])], grouped as the solver's row map groups them.  One record per row: a
    case holds every row with its inputs, and each gets its own."""
    rows_map = R.load(ROOT, "b1d_rows_map")
    groups = {}
    for row in rows.values():
        if row["family"] not in NOT_SOLVED:
            case = rows_map.case_inputs(row)
            groups.setdefault(json.dumps(case, sort_keys=True), (case, []))[1].append(row)
    out = []
    for case, group in groups.values():
        guess = rows_map.start_guess(case, {rows_map.quantity_key(r): r["value_centre"] for r in group})
        own = WALL_UTAU.get(wall_key(case))
        out.append((dict(case, **(dict(guess, utau=own) if own else guess)), group))
    return out


def parts(args):
    if is_altered(args):
        return list(range(len(altered_rows())))
    if is_free(args):
        return list(range(len(free_rows(args.run_rows))))
    return list(range(len(cases(the_rows(args.run_rows)))))


def rows_of(args):
    if is_altered(args):
        return altered_rows()
    return free_rows(args.run_rows) if is_free(args) else the_rows(args.run_rows)


def part_ids(args, index):
    if is_altered(args):
        return [list(altered_rows())[index]]
    if is_free(args):
        return [list(free_rows(args.run_rows))[index]]
    return [r["row_id"] for r in cases(the_rows(args.run_rows))[index][1]]


def kind_of(args):
    return "free" if is_free(args) else "wall"


def part_path(out, index, kind="wall"):
    return Path(out) / "ke_records" / f"{kind}_{index:03d}.json"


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


def provenance(kind="wall"):
    prov = R.provenance(ROOT, kind)
    own = OWN_FREE if kind == "free" else OWN_WALL
    prov["source_sha256"][own] = R.committed(ROOT, own)
    prov["tool_sha256"][OWN_TOOL] = R.committed(ROOT, OWN_TOOL)
    prov["script"] = OWN_TOOL
    return prov


def tensor_values(b1d, ke, rows_map, case, group):
    """{row_id: {"label", "starts": [value or why not, for each start]}} with the tensor form of E.  Printed, never
    scored."""
    ke.KEProblem.e_form = "tensor"
    try:
        sides = [b1d.records(case, MODEL, mult, rows_map.limits(group)) for mult in (1.0, 10.0)]
    finally:
        ke.KEProblem.e_form = "normal"
    out = {}
    for row in group:
        starts = []
        for side in sides:
            start = side[rows_map.quantity_key(row)]["main"]
            ok = start.get("iteration_converged") and "value_tight" in start
            starts.append(dict(value=start["values"][1]) if ok else
                          dict(failed="; ".join(start.get("attempts", [])) or "no accepted grid pair"))
        out[row["row_id"]] = dict(label="E from all second derivatives (tensor form): never scored", starts=starts)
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
    ke.RESIDUALS.clear()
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
    residual = {}
    for n, value in ke.RESIDUALS:                                   # accepted grids, check solves and finer grids
        if value <= ke.RES_LIMIT:
            residual[str(n)] = max(value, residual.get(str(n), 0.0))
    for rec in out.values():
        rec["scaled_residual"] = dict(limit=ke.RES_LIMIT, largest_accepted_by_grid=residual,
                                      refused=sum(value > ke.RES_LIMIT for _, value in ke.RESIDUALS))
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


def save_free_solves(ke, saved):
    """every finished solve of the free-shear procedure is kept in `saved`; a solve whose whole input is met again is
    taken from there (the fields, the constant, the solver's entry, the residual tests), so a stopped part goes on after
    its last finished solve.  The solver is not edited: its FreeRun.solve is wrapped.  Returns the undo."""
    run_class, plain = ke.KEFreeRun, ke.KEFreeRun.solve
    saved.mkdir(parents=True, exist_ok=True)

    def solve(run, layer, U, g, edge, cold=False):
        # plain floats: a numpy float and the same number read back from disk have different repr
        what = [run.flow, run.model, float(run.mult), run.stage, int(run.base), int(run.checked), int(run.level_now),
                float(run.tol), run.path, bool(cold), int(layer.n), sorted((k, float(v)) for k, v in g.items()),
                float(edge.omega), float(edge.k), float(edge.nt), sorted(U)]
        key = hashlib.sha256(repr(what).encode())
        for array in [layer.x, *(U[v] for v in sorted(U))]:
            key.update(array.tobytes())
        path = saved / f"{key.hexdigest()}.npz"
        if path.exists():
            try:
                with np.load(path) as stored:
                    note = json.loads(str(stored["note"]))
                    fields = {v: stored[f"field_{v}"] for v in U}
            except Exception as e:                       # SPEC section 4: a fault of the machine, never a status
                raise R.MachineFault(f"{path.name} cannot be read: {type(e).__name__}: {e}") from None
            for v in U:
                U[v] = fields[v]
            g.clear()
            g.update(note["g"])
            run.record.append(note["entry"])
            layer.last_check = tuple(note["last_check"])
            ke.RESIDUALS.extend(tuple(x) for x in note["residuals"])
            return note["ok"]
        before = len(ke.RESIDUALS)
        ok = plain(run, layer, U, g, edge, cold)
        note = dict(ok=bool(ok), g={k: float(v) for k, v in g.items()}, entry=run.record[-1],
                    last_check=layer.last_check, residuals=ke.RESIDUALS[before:])
        part = path.with_suffix(".tmp")
        with open(part, "wb") as f:
            np.savez(f, note=json.dumps(note, default=float), **{f"field_{v}": U[v] for v in U})
            f.flush()
            os.fsync(f.fileno())
        os.replace(part, path)
        return ok

    run_class.solve = solve

    def undo():
        run_class.solve = plain
    return undo


def solve_free(rows, index, altered=False, saved=None):
    """one free-shear row: the reference runner's two starts of the frozen procedure, with the model "ke" registered."""
    R.load(ROOT, "b1d_free")
    ke = R.load(ROOT, "b1d_ke_free")
    new = alter(ke) if altered else None
    if not altered and (ke.CMU, ke.C2) != (0.09, 1.92):
        raise SystemExit("refused: the solver's constants are not the published ones")
    if altered and any(not rid.startswith("altered.") for rid in rows):
        raise SystemExit("refused: the altered model solves its stand-ins only")
    ke.RESIDUALS.clear()
    undo = save_free_solves(ke, saved) if saved is not None else lambda: None
    try:
        out = R.free_part(ROOT, MODEL, index, rows)
    finally:
        undo()
    for rid, rec in out.items():
        rec["column"] = COLUMN
        passed = {}
        for n, value, count in ke.RESIDUALS:
            if value <= ke.RES_LIMIT and count == 0:
                passed[str(n)] = max(value, passed.get(str(n), 0.0))
        rec["scaled_residual"] = dict(limit=ke.RES_LIMIT, largest_accepted_by_grid=passed,
                                      refused=sum(value > ke.RES_LIMIT or count > 0 for _, value, count in ke.RESIDUALS),
                                      non_positive_nodes=max((c for _, v, c in ke.RESIDUALS
                                                              if v <= ke.RES_LIMIT and c == 0), default=0),
                                      solves_with_non_positive_nodes=sum(c > 0 for _, _, c in ke.RESIDUALS))
        if new:
            rec["altered_model"] = new
        missing = missing_labels(rows[rid], rec)
        if missing and "unfinished" not in rec:
            raise RuntimeError(f"{rid}: the solver gave no {missing}; no record is written")
    return out


def run_part(args, index):
    check_out(args.out)
    lists = ledgers(args)
    rows = rows_of(args)
    ids = part_ids(args, index)
    if not is_altered(args):                                 # altered: stand-ins only, checked again in solve_free
        R.require_permission(args, [MODEL], ids, rows)                               # every route solves here
    lock = Path(args.out) / "running" / f"{MODEL}_{kind_of(args)}_{index:03d}.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with open(lock, "ab") as held:
        try:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit(f"refused: part {index:03d} is running in another process") from None
        _solve_and_record(args, index, rows, ids, lists)


def _solve_and_record(args, index, rows, ids, lists):
    events = read_runs(lists)
    kind = kind_of(args)
    mine, path = out_id(args.out), part_path(args.out, index, kind)
    if path.exists():
        check_sources(path, kind)
        return
    before = [e for e in events if e["event"] == "written" and set(e["rows"]) & set(ids)]
    if before and not (args.repeat_of in {e["out"] for e in before} and args.reason and args.reason.strip()):
        raise SystemExit(f"refused: part {index:03d} was solved before (run "
                         f"{', '.join(sorted({e['out'] for e in before}))}); give --repeat-of <that run> and --reason")
    event = dict(model=MODEL, solver=kind, index=index, rows=ids, out=mine, machine=R.machine(),
                 trial=not args.run_rows,
                 attempt=1 + sum(e["event"] == "start" and e["rows"] == ids and e["out"] == mine for e in events))
    if before:
        event.update(repeat_of=args.repeat_of, reason=args.reason)
    began = R.now()
    R.append_run(lists, dict(event, event="start", time=began))
    try:
        prov = provenance(kind)
        saved = None
        if kind == "free":
            made = hashlib.sha256(json.dumps([prov["source_sha256"], rows[ids[0]]["flow"], ids, is_altered(args),
                                              (ROOT / ALTERED).read_text() if is_altered(args) else ""],
                                             sort_keys=True).encode()).hexdigest()[:12]
            saved = Path(args.out) / "solves" / f"free_{index:03d}_{made}"
            solved = solve_free(rows, index, altered=is_altered(args), saved=saved)
        else:
            case, group = cases(rows)[index]
            made = hashlib.sha256(json.dumps([prov["source_sha256"], case], sort_keys=True).encode()).hexdigest()[:12]
            saved = Path(args.out) / "solves" / f"wall_{index:03d}_{made}"
            solved = solve_wall(case, group, saved=saved)
        R.refuse_faults(solved)
        left = [f"{rid}: {x}" for rid, r in solved.items() for x in unfinished_starts(r)]
        if left:
            raise RuntimeError(f"SPEC section 4 is not finished, no record is written: {'; '.join(left)}")
        record = dict(format=FORMAT, model=MODEL, column=COLUMN, solver=kind, trial=not args.run_rows,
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


def check_sources(path, kind="wall"):
    """a record is skipped only if it was made by the sources and tool of this checkout."""
    made = json.loads(path.read_text(encoding="utf-8"))["provenance"]
    now = provenance(kind)
    if made["source_sha256"] != now["source_sha256"] or made["tool_sha256"] != now["tool_sha256"]:
        raise SystemExit(f"refused: {path} was made by other sources; use a new --out")


def left(args):
    """the parts with no record, and every failed attempt."""
    check_out(args.out)
    missing = [i for i in parts(args) if not part_path(args.out, i, kind_of(args)).exists()]
    for i in missing:
        print(f"no record: part {i:03d} {' '.join(part_ids(args, i))}")
    for e in read_runs(ledgers(args)):
        if e["event"] == "failed":
            print(f"failed: part {e['index']:03d} attempt {e['attempt']} {'(machine fault) ' if e['fault'] else ''}"
                  f"{e['error']}")
    print(f"{len(missing)} parts without a record")
    return 1 if missing else 0


def permit_all(args, todo):
    """nothing is launched that would be refused."""
    rows = rows_of(args)
    for index in [] if is_altered(args) else todo:
        R.require_permission(args, [MODEL], part_ids(args, index), rows)


def common_args(args):
    out = ["--out", str(Path(args.out).resolve()), "--ledger", str(Path(args.ledger).resolve())]
    out += ["--run-rows"] if args.run_rows else []
    out += ["--free"] if is_free(args) else []
    out += ["--altered"] if is_altered(args) else []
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
    for index in todo:
        if part_path(args.out, index, kind_of(args)).exists():
            check_sources(part_path(args.out, index, kind_of(args)), kind_of(args))
            continue
        cmd = [sys.executable, str(Path(__file__).resolve()), "part", *common_args(args), "--index", str(index)]
        code = subprocess.run(cmd).returncode
        print(f"part {index:03d}: {'written' if code == 0 else f'FAILED ({code})'}", flush=True)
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
        base = f"ke-{'free-' if is_free(args) else ''}shard{k}of{args.jobs}{'' if args.run_rows else '-trial'}"
        attempt = 1
        while True:                                   # a finished run that left parts unwritten gets a new log
            name = base if attempt == 1 else f"{base}.a{attempt}"
            log = out / f"{name}.log"
            finished = log.exists() and any(x.startswith("DONE exit") for x in log.read_text().splitlines())
            if not (finished and any(not part_path(out, p, kind_of(args)).exists() for p in parts(args)[k - 1::args.jobs])):
                break
            attempt += 1
        subprocess.run([str(ROOT / "tools" / "run_resumable.sh"), str(out / name), str(log),
                        str(out / "ke_records" / f"{kind_of(args)}_*.json"), "--", sys.executable, str(Path(__file__).resolve()),
                        "shard", "--shard", f"{k}/{args.jobs}", *common_args(args)], cwd=ROOT, check=True)
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("plan", "start", "shard", "part", "left"))
    ap.add_argument("--out")
    ap.add_argument("--ledger", default=str(ROOT / LEDGER), help="with --run-rows: the append-only list of these runs")
    ap.add_argument("--run-rows", action="store_true", help="the rows instead of the off-row stand-ins")
    ap.add_argument("--free", action="store_true", help="the five scored free-shear rows instead of the wall rows")
    ap.add_argument("--altered", action="store_true", help="with --free: jets and wake with the altered model")
    ap.add_argument("--repeat-of")
    ap.add_argument("--reason")
    ap.add_argument("--jobs", type=int, default=R.MAX_JOBS)
    ap.add_argument("--shard")
    ap.add_argument("--index", type=int)
    args = ap.parse_args(argv)
    if args.command == "plan" and args.free:
        for run_rows in (False, True):
            print("rows (--run-rows):" if run_rows else "trial (off-row stand-in):")
            for i, rid in enumerate(free_rows(run_rows)):
                print(f"  {i:03d} {rid}")
        return 0
    if args.command == "plan":
        for run_rows in (False, True):
            rows = the_rows(run_rows)
            print("rows (--run-rows):" if run_rows else "trial (off-row stand-ins):")
            for i, (case, group) in enumerate(cases(rows)):
                print(f"  {i:03d} {case['flow']}: {' '.join(r['row_id'] for r in group)}")
            for family, why in NOT_SOLVED.items():
                print(f"  {family}: {sum(r['family'] == family for r in rows.values())} rows {why}")
        return 0
    if not args.out:
        raise SystemExit("give --out")
    if args.command == "start":
        return start(args)
    if args.command == "shard":
        return run_shard(args)
    if args.command == "left":
        return left(args)
    if args.index is None:
        raise SystemExit("part takes --index")
    run_part(args, args.index)
    return 0


if __name__ == "__main__":
    sys.exit(main())
