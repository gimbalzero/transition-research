#!/usr/bin/env python3
"""Read the records of tools/b1d_ke_rows.py into the scorer's answers (b1d-answers-1) and write the column's quoted page.

    python tools/b1d_ke_answers.py DIR --answers A.json --page P.md              # the rows
    python tools/b1d_ke_answers.py DIR --answers A.json --page P.md --trial      # the off-row stand-ins
    python tools/b1d_ke_answers.py DIR --answers A.json --page P.md --invented   # made-up records, marked as such
    python tools/b1d_ke_answers.py DIR --blind B.json                            # the held rows, for the judge
    ... --rulings R.json                                                          # the judge's rulings on held rows

Nothing is read until every part of the runner has its record, all made by the same sources and tools.  The status words
are the frozen scorer's own (tools/b1d_score.py, imported): each word is offered to it and the one it accepts is kept,
and the whole document must pass its evaluate() or nothing is written.  Rough-wall rows are answered "cannot run";
injection/suction and free shear are not answered (they read "not run").  The second code of each flow is this column's
own (validation/turbmom_b1d_ke_compare.log).  The adapter, the publisher and the scorer are not changed; the publisher
cannot take these records, so the page written here is the column's quoted page: front matter, one block of notes per
row, then the scorer's own tables.  Only counts are printed.

A held row (correction above 1e-5, SPEC section 4) is left out until ruled.  --rulings takes
{"rulings": [{"row_id", "record_sha256", "ruling": "accept" or "unconverged", "report"}]}: a ruling is about one record
(the hash must match) and "accept" only if the recorded shift is below a tenth of the step-2 limit.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_ke_rows as T  # noqa: E402
import b1d_score as S  # noqa: E402

COMPARE_LOG = "validation/turbmom_b1d_ke_compare.log"
MMS_LOG = "validation/turbmom_b1d_ke_mms.log"
LAMINAR_LOG = "validation/turbmom_b1d_solver_laminar.log"      # inherited: baseline_ke.md section 11
AGREE = 0.1e-2
HELD = 1e-5
SHIFT_ACCEPTED = 0.1
ROUGH = ("rough_wall", "rough_wall_transitional")
# verification case (its name in the comparison log) -> flow of the row files
CASE_FLOW = (("open_channel", "open_channel"), ("compressible_channel", "compressible_channel"),
             ("compressible_pipe", "compressible_pipe"), ("rotating_channel", "rotating_channel"),
             ("rotating_pipe", "rotating_pipe"), ("curved_channel", "curved_channel"), ("channel", "channel"),
             ("pipe", "pipe"), ("annulus", "annulus_axial"), ("couette", "couette"), ("cp_", "couette_poiseuille"),
             ("sink", "sink_flow"))
FRONT = (
    "Column: {column}, a further yardstick. It is not one of SPEC section 7's reference models. Page: "
    "reports/turbmom_ops/b1d/baseline_ke.md. Published constants, no correction, nothing tuned.",
    "Rows and limits are those of the second edition of SPEC (section 12): the Corenflos Couette-type case is set "
    "aside (reported, not scored).",
    "Rough-wall rows read \"cannot run\", a fail: the model as published has no roughness condition.",
    "Injection/suction reads \"not run\": not verified, held back from this run (baseline_ke.md section 12).",
    "Free shear reads \"not run\": not part of this run. Without it the table is wall-bounded 1-D.",
    "The second code is this column's own, written from the model page by another session: {log}.",
    "The E term of rows solved in r is read with the normal derivative (scored). The value with the tensor form of E is "
    "printed beside such rows and never scored; it lowers an annulus's inner C_f by up to 5.5 % (off-row).",
    "Strain alone enters this model, so the rotating flows do not depend on the frame: no inertial-frame value differs.",
    "No rotation term: the model's equations hold none, so a rotating channel's two walls come out equal.",
    "Calibration: unverified on every row. What the model's authors fitted it on was not read, and the 1974 paper "
    "itself was not obtained; F8 and the low-Reynolds-number rows of F1 may not be unseen tests of this column.",
    "Why F4 is held: the first code once called a state converged that was not a solution (baseline_ke.md section 13).",
    "The second code's free mixing layer uses floors on k and eps that the model page does not state (235 quadrature "
    "points); free shear is not part of this run.",
)


FREE_MMS_LOG = "validation/turbmom_b1d_ke_free_mms.log"
FREE_LAMINAR_LOG = "validation/turbmom_b1d_solver_free_exact.log"   # inherited: momentum and continuity are frozen
FREE_STATUS_LOG = "validation/turbmom_b1d_ke_free_status.log"
FREE_SECOND_LOG = "validation/turbmom_b1d_ke_second_free.log"
FREE_FRONT = (
    "Column: {column}, a further yardstick, free shear (F7) only. Page: reports/turbmom_ops/b1d/baseline_ke.md and "
    "launch_ke_free.md. Published constants, no correction, nothing tuned.",
    "Free shear. A pass means inside the scatter of measured spreading rates, not accuracy and not prediction. "
    "Calibration of the 1974 model: unknown; any of these rows may be a calibration flow of it.",
    "Jets and wake are single-code: the column's second code covers the mixing layer only.",
    "The second code's mixing layer uses floors on k and eps that the model page does not state (launch_ke_free.md).",
)


class Refused(Exception):
    pass


def two_code():
    """{flow: largest relative difference of the two codes over the cases of that flow}; a flow with a case that did not
    pass is left out.  Injection is not listed: it is not scored."""
    worst, bad = {}, set()
    for line in (ROOT / COMPARE_LOG).read_text(encoding="utf-8").splitlines():
        name = line.split()[0] if line.split() else ""
        flow = next((f for prefix, f in CASE_FLOW if name.startswith(prefix)), None)
        if flow is None:
            continue
        found = re.search(r"difference ([-+]\d+\.\d+) %\s+(PASS|FAIL|second not settled)", line)
        if not found or found.group(2) != "PASS":
            bad.add(flow)
            continue
        worst[flow] = max(worst.get(flow, 0.0), abs(float(found.group(1))) / 100)
    return {f: d for f, d in worst.items() if f not in bad and d <= AGREE}


def section8(flows):
    mms = "failed: 0" in (ROOT / MMS_LOG).read_text(encoding="utf-8")
    laminar = "failed: 0" in (ROOT / LAMINAR_LOG).read_text(encoding="utf-8")
    return {f: dict(laminar=dict(result="pass" if laminar else "fail", log=LAMINAR_LOG),
                    manufactured=dict(result="pass" if mms else "fail", log=MMS_LOG))
            for f in flows if f not in ROUGH}


def the_rows(trial):
    rows = T.the_rows(not trial)
    return {i: dict(r, cal={}) for i, r in rows.items()} if trial else rows   # a stand-in carries no calibration label


def read(directory, rows, trial):
    """{row_id: (row record, provenance, sha256 of the record file)}."""
    got, stamps = {}, set()
    for path in sorted((Path(directory) / "ke_records").glob("*.json")):
        rec = json.loads(path.read_text(encoding="utf-8"))
        if rec["format"] != T.FORMAT or rec["model"] != T.MODEL or rec["trial"] != trial:
            raise Refused(f"{path.name}: not a {'trial' if trial else 'row'} record of this column")
        prov = rec["provenance"]
        stamps.add(json.dumps([prov["source_sha256"], prov["tool_sha256"]], sort_keys=True))
        for rid, row in rec["rows"].items():
            if rid in got or rid not in rows:
                raise Refused(f"{path.name}: row {rid} is {'there twice' if rid in got else 'not a row of this set'}")
            got[rid] = (row, prov, hashlib.sha256(path.read_bytes()).hexdigest())
    missing = [i for i, r in rows.items() if r["family"] not in T.NOT_SOLVED and i not in got]
    if missing:
        raise Refused(f"{len(missing)} rows have no record yet; nothing is read until every part is in")
    if len(stamps) > 1:
        raise Refused("the parts were not made by identical sources and tools")
    return got


def word(function, choices, where):
    good, why = [], None
    for c in choices:
        try:
            function(c)
            good.append(c)
        except S.Refused as e:
            why = e
    if len(good) != 1:
        raise Refused(f"{where}: the scorer accepts {len(good)} status words ({why})")
    return good[0]


def answer(rid, row, record, prov, diff, siblings=None):
    solves = {}
    for name, solve in record["solves"].items():
        starts = []
        for s in solve["starts"]:
            def state(c, s=s):
                S.start_state(dict(s, status=c), row, siblings, rid)
            starts.append(dict(s, status=word(state, S.STATES, f"{rid} {name} start {s['start']}")))
        solves[name] = dict(starts=starts)
    out = dict(row_id=rid, column=T.COLUMN, inputs=S.inputs_of(row), single_code=False,
               provenance=dict(commit=prov["commit"], script=prov["script"]), solves=solves)
    if diff is not None:
        out["second_code"] = dict(max_rel_difference=diff)

    def state(c):
        got = S.row_state(dict(out, status=c), row, siblings, rid)[0]
        if got != c:
            raise S.Refused(f"the numbers give {got}")

    out["status"] = word(state, S.ROW_STATES, rid)
    return out


def cannot_run(rid, row):
    starts = [dict(start=k, iteration_converged=False, cannot_run=T.NO_FORM) for k in (1, 2)]
    record = dict(solves={name: dict(starts=starts) for name in S.solve_names(row)})
    return answer(rid, row, record, dict(commit="none", script="tools/b1d_ke_answers.py"), None)


def held(record):
    return any(v == "inf" or v > HELD for v in record.get("newton_correction", {}).values())


def ruled(record, digest, ruling, rid):
    if ruling["record_sha256"] != digest:
        raise Refused(f"ruling on {rid}: it is about another record")
    shifts = list(record["newton_shift"].values())
    accept = all(v != "inf" and v < SHIFT_ACCEPTED for v in shifts)
    if ruling["ruling"] not in ("accept", "unconverged") or (ruling["ruling"] == "accept") != accept:
        raise Refused(f"ruling on {rid}: {ruling['ruling']!r}, but the recorded shifts are {shifts} of the step-2 limit")
    if accept:
        return record
    record = json.loads(json.dumps(record))
    for solve in record["solves"].values():
        for i, t in enumerate(solve["starts"]):
            grid = (t.get("grids") or [t.get("grid") or S.N_MAX])[-1]
            solve["starts"][i] = dict(start=t["start"], iteration_converged=False, grid=grid,
                                      attempts=[f"held solve ruled unconverged ({ruling['report']})"])
    return record


def notes(record, diff):
    out = []
    for name, solve in record["solves"].items():
        for t in solve["starts"]:
            values = ", ".join(format(v, ".7g") for v in t["values"]) if "values" in t else \
                "; ".join(t.get("attempts", [])) or "no value"
            out.append(f"start {t['start']} ({name}), grids {t.get('grids', t.get('grid'))}: {values}")
    for name, both in record.get("finer_grids", {}).items():
        for f in both:
            values = ", ".join(f"{n}: {'failed' if v is None else format(v, '.7g')}"
                               for n, v in zip(f["grids"], f["values"]))
            out.append(f"finer grids ({name}), start {f['start']}: {values}"
                       + (f"; LABEL {'; '.join(f['labels'])}" if f["labels"] else ""))
    out += [f"failed solve: {x}" for x in record.get("failed_checks", [])]
    if "e_tensor" in record:
        e = record["e_tensor"]
        values = ", ".join(format(t["value"], ".7g") if "value" in t else f"no value ({t['failed']})"
                           for t in e["starts"])
        out.append(f"{e['label']}; starts 1 and 2: {values}")
    if "scaled_residual" in record:
        r = record["scaled_residual"]
        grids = ", ".join(f"{n}: {v:.1e}" for n, v in sorted(r["largest_accepted_by_grid"].items(), key=lambda x: int(x[0])))
        out.append(f"largest scaled residual by grid (limit {r['limit']:g}; {r['refused']} solves refused): {grids}")
    if "gap_mean" in record:
        out.append(f"plain gap mean, printed beside and never scored: {record['gap_mean']:.7g}")
    if "gap_mean_failed" in record:
        out.append(f"plain gap mean not obtained: {record['gap_mean_failed']}")
    if "ambient_level" in record:
        out.append(f"accepted ambient level (start 1, start 2): {record['ambient_level']}")
    if "floor_test" in record:
        out.append(f"floor test at that level: {record['floor_test']}")
    if record.get("newton_correction"):
        out.append(f"held-row correction: {record['newton_correction']}")
    if diff is not None:
        out.append(f"second code, largest difference on this flow: {diff:.1e}")
    return out


def run_list(directory, trial):
    """faults, failures and repeats, from the run lists."""
    paths = [Path(directory) / "ke_runs.jsonl"] + ([] if trial else [ROOT / T.LEDGER])
    seen, out = set(), []
    for path in paths:
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            e = json.loads(line)
            if line in seen:
                continue
            seen.add(line)
            if e["event"] == "failed":
                out.append(f"failed{' (machine fault)' if e.get('fault') else ''}: part {e['index']}, attempt "
                           f"{e['attempt']}: {e['error']}")
            elif e["event"] == "start" and (e.get("repeat_after_fault") or e.get("repeat_of")):
                out.append(f"repeat: part {e['index']}, attempt {e['attempt']} "
                           f"({e.get('reason') or 'after a fault'})")
    return out


def blind(directory, trial):
    rows = the_rows(trial)
    return dict(held=[dict(row_id=rid, record_sha256=digest, correction=record["newton_correction"],
                           shift_in_step2_limits=record["newton_shift"])
                      for rid, (record, _, digest) in read(directory, rows, trial).items() if held(record)])


def build(directory, trial, invented=False, rulings=None):
    """(answers document, the page's front matter and notes)."""
    rows = the_rows(trial)
    records = read(directory, rows, trial)
    rulings = {r["row_id"]: r for r in (rulings or {}).get("rulings", [])}
    unknown = [r for r in rulings if r not in records or not held(records[r][0])]
    if unknown:
        raise Refused(f"rulings on rows that are not held: {', '.join(unknown)}")
    diffs = two_code()
    lacking = sorted({r["flow"] for r in rows.values() if r["family"] not in T.NOT_SOLVED and r["flow"] not in diffs})
    if lacking:
        raise Refused(f"no passing comparison of the two codes for: {', '.join(lacking)}")
    lines = [f"# B1D: {T.COLUMN}" + (" (INVENTED records: no result)" if invented else
                                      " (trial: off-row stand-ins)" if trial else ""), ""]
    lines += [f"- {x.format(column=T.COLUMN, log=COMPARE_LOG)}" for x in FRONT] + [""]
    answers, blocks = [], []
    for rid, row in rows.items():
        if row["family"] == "F5":
            answers.append(cannot_run(rid, row))
            continue
        if rid not in records:
            continue
        record, prov, digest = records[rid]
        said = []
        if held(record):
            if rid not in rulings:
                blocks += [f"## {rid}", f"- HELD (SPEC section 4): correction {record['newton_correction']}; no answer; "
                           f"record sha256 {digest}", ""]
                continue
            record = ruled(record, digest, rulings[rid], rid)
            said = [f"held, ruled {rulings[rid]['ruling']} ({rulings[rid]['report']})"]
        # a sink row is judged with its sibling (Re_theta and H of the same K), as the scorer does
        siblings = {r["quantity"]: r for r in rows.values() if r["flow_kind"] == "sink"
                    and r["case_inputs"]["K"] == row["case_inputs"]["K"]} if row["flow_kind"] == "sink" else None
        a = answer(rid, row, record, prov, diffs[row["flow"]], siblings)
        answers.append(a)
        said += notes(record, diffs[row["flow"]])
        blocks += [f"## {rid}: {a['status']}"] + [f"- {x}" for x in said] + [""]
    doc = dict(format=S.FORMAT, columns={T.COLUMN: dict(cal_key=None, reference=None,
                                                        section8=section8({r["flow"] for r in rows.values()}))},
               answers=answers)
    if invented:
        doc["invented"] = True
    try:
        S.evaluate(json.loads(json.dumps(doc)), rows)
    except S.Refused as e:
        raise Refused(f"the scorer refuses the answers: {e}") from None
    events = run_list(directory, trial)
    lines += ["## Faults, failures and repeats"] + ([f"- {x}" for x in events] or ["- none listed"]) + [""]
    return doc, "\n".join(lines + blocks) + "\n"


def free_two_code():
    """{"mixing_layer": relative difference of the two codes on the off-row layer r = 0.3} from the committed logs."""
    first = re.search(r"^status turbulent  S ([0-9.]+)", (ROOT / FREE_STATUS_LOG).read_text(encoding="utf-8"), re.M)
    second = re.search(r"^mixing_r03: S=([0-9.]+) settled=True", (ROOT / FREE_SECOND_LOG).read_text(encoding="utf-8"),
                       re.M)
    if not first or not second:
        raise Refused("no comparison of the two codes on the mixing layer")
    diff = abs(float(second.group(1)) / float(first.group(1)) - 1)
    return {"mixing_layer": diff} if diff <= AGREE else {}


def free_answer(rid, row, record, prov, diff):
    """one free-shear record of the reference runner's free_part as the scorer's answer.  The solver states a status
    per start; it must be the scorer's reading of the numbers."""
    starts = []
    for given in record["solves"]["main"]["starts"]:
        s = dict(given)
        said = s.pop("solver_status", None)

        def state(c, s=s):
            S.start_state(dict(s, status=c), row, None, rid)
        got = word(state, S.STATES, f"{rid} start {s['start']}")
        if said is not None and said != got:
            raise Refused(f"{rid} start {s['start']}: the solver says {said!r}, the scorer reads {got!r}")
        starts.append(dict(s, status=got))
    out = dict(row_id=rid, column=T.COLUMN, inputs=S.inputs_of(row), single_code=diff is None,
               provenance=dict(commit=prov["commit"], script=prov["script"]), solves={"main": dict(starts=starts)})
    if diff is not None:
        out["second_code"] = dict(max_rel_difference=diff)

    def state(c):
        got = S.row_state(dict(out, status=c), row, None, rid)[0]
        if got != c:
            raise S.Refused(f"the numbers give {got}")

    out["status"] = word(state, S.ROW_STATES, rid)
    return out


def build_free(directory, trial=False, altered=False):
    """(answers document, page) of the free-shear records: the five rows, or (trial) the off-row stand-in, or
    (altered) the altered model's jets and wake, which is no result of this column."""
    rows = T.altered_rows() if altered else T.free_rows(not trial)
    rows = {i: dict(r, cal={}) for i, r in rows.items()} if (trial or altered) else rows
    got, stamps = {}, set()
    for path in sorted((Path(directory) / "ke_records").glob("free_*.json")):
        rec = json.loads(path.read_text(encoding="utf-8"))
        if rec["format"] != T.FORMAT or rec["model"] != T.MODEL or rec["trial"] != (trial or altered):
            raise Refused(f"{path.name}: not a {'trial' if trial or altered else 'row'} record of this column")
        stamps.add(json.dumps([rec["provenance"]["source_sha256"], rec["provenance"]["tool_sha256"]], sort_keys=True))
        for rid, row in rec["rows"].items():
            if rid in got or rid not in rows or altered != ("altered_model" in row):
                raise Refused(f"{path.name}: row {rid} does not belong to this set")
            got[rid] = (row, rec["provenance"], hashlib.sha256(path.read_bytes()).hexdigest())
    if set(rows) - set(got):
        raise Refused(f"{len(set(rows) - set(got))} rows have no record yet; nothing is read until every part is in")
    if len(stamps) > 1:
        raise Refused("the parts were not made by identical sources and tools")
    diffs = free_two_code()
    title = " (ALTERED model, not Launder-Sharma: no result)" if altered else " (trial: off-row stand-ins)" if trial \
        else ""
    lines = [f"# B1D free shear: {T.COLUMN}{title}", ""] + [f"- {x.format(column=T.COLUMN)}" for x in FREE_FRONT] + [""]
    answers, blocks = [], []
    for rid, row in rows.items():
        record, prov, digest = got[rid]
        flow = "mixing_layer" if row["flow"] in ("mixing_layer",) else row["flow"]
        a = free_answer(rid, row, record, prov, diffs.get(flow))
        answers.append(a)
        said = notes(record, diffs.get(flow))
        if "scaled_residual" in record:
            said.append(f"interior nodes with k or eps not positive, accepted solves: "
                        f"{record['scaled_residual']['non_positive_nodes']}; solves refused for it: "
                        f"{record['scaled_residual']['solves_with_non_positive_nodes']}")
        said.append(f"record sha256 {digest}")
        blocks += [f"## {rid}: {a['status']}"] + [f"- {x}" for x in said] + [""]
    mms = "failed: 0" in (ROOT / FREE_MMS_LOG).read_text(encoding="utf-8")
    laminar = "failed: 0" in (ROOT / FREE_LAMINAR_LOG).read_text(encoding="utf-8")
    checks = {r["flow"]: dict(laminar=dict(result="pass" if laminar else "fail", log=FREE_LAMINAR_LOG),
                              manufactured=dict(result="pass" if mms else "fail", log=FREE_MMS_LOG))
              for r in rows.values()}
    doc = dict(format=S.FORMAT, columns={T.COLUMN: dict(cal_key=None, reference=None, section8=checks)},
               answers=answers)
    try:
        S.evaluate(json.loads(json.dumps(doc)), rows)
    except S.Refused as e:
        raise Refused(f"the scorer refuses the answers: {e}") from None
    events = run_list(directory, trial or altered)
    lines += ["## Faults, failures and repeats"] + ([f"- {x}" for x in events] or ["- none listed"]) + [""]
    return doc, "\n".join(lines + blocks) + "\n"


def tables(answers_path):
    """the frozen scorer's own tables for the answers file."""
    with tempfile.TemporaryDirectory() as tmp:
        md, js = Path(tmp) / "t.md", Path(tmp) / "t.json"
        got = subprocess.run([sys.executable, str(ROOT / "tools" / "b1d_score.py"), str(answers_path), "--md", str(md),
                              "--json", str(js)], capture_output=True, text=True)
        if got.returncode:
            raise Refused(f"the scorer refuses the answers file: {got.stderr.strip()[-300:]}")
        return md.read_text(encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("directory")
    ap.add_argument("--answers")
    ap.add_argument("--page")
    ap.add_argument("--blind")
    ap.add_argument("--rulings")
    ap.add_argument("--trial", action="store_true")
    ap.add_argument("--free", action="store_true", help="the free-shear records (never with the wall ones)")
    ap.add_argument("--altered", action="store_true", help="with --free: the altered model's stand-ins")
    ap.add_argument("--invented", action="store_true")
    args = ap.parse_args(argv)
    try:
        if args.free:
            if not (args.answers and args.page) or args.blind:
                raise SystemExit("free shear takes --answers and --page")
            doc, text = build_free(args.directory, args.trial, args.altered)
            Path(args.answers).write_text(json.dumps(doc, indent=1, allow_nan=False) + "\n", encoding="utf-8")
            if not (args.trial or args.altered):
                text += "\n" + tables(args.answers)
            Path(args.page).write_text(text, encoding="utf-8")
            print(f"{len(doc['answers'])} answers written")
            return 0
        if args.blind:
            found = blind(args.directory, args.trial)
            Path(args.blind).write_text(json.dumps(found, indent=1) + "\n", encoding="utf-8")
            print(f"{len(found['held'])} held rows written")
            return 0
        if not (args.answers and args.page):
            raise SystemExit("give --answers and --page, or --blind")
        rulings = json.loads(Path(args.rulings).read_text(encoding="utf-8")) if args.rulings else None
        doc, text = build(args.directory, args.trial, args.invented, rulings)
        Path(args.answers).write_text(json.dumps(doc, indent=1, allow_nan=False) + "\n", encoding="utf-8")
        if not args.trial:                       # the scorer's tables know the row files only, not the stand-ins
            text += "\n" + tables(args.answers)
    except Refused as e:
        raise SystemExit(f"refused: {e}") from None
    Path(args.page).write_text(text, encoding="utf-8")
    print(f"{len(doc['answers'])} answers written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
