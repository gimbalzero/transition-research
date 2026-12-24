#!/usr/bin/env python3
"""Turn the records of tools/b1d_rsm_rows.py into the scorer's answers (b1d-answers-1, reports/turbmom_ops/b1d/scoring.md).

    python tools/b1d_rsm_answers.py DIR --answers A.json --notes N.md            # the rows
    python tools/b1d_rsm_answers.py DIR --answers A.json --notes N.md --trial    # the off-row stand-ins
    python tools/b1d_rsm_answers.py DIR --blind B.json                           # the held rows, for the judge
    python tools/b1d_rsm_answers.py DIR --answers A.json --notes N.md --rulings R.json

Nothing is read into an answer until every row of the column is there, and every part was made by the same sources and
tools. The status words are the frozen scorer's own (tools/b1d_score.py, imported): each word is offered to it and the
one it accepts is kept, and the whole document must pass its evaluate() or nothing is written. The notes hold what the
answers format has no field for. Only counts are printed.

A held row (correction above 1e-5, SPEC section 4) is left out and named in the notes until it is ruled. --blind writes
what the judge gets: the record's hash, the correction and the shift, with no value, centre, band or error. --rulings
takes {"rulings": [{"row_id", "record_sha256", "ruling": "accept" or "unconverged", "report"}]}: as in the adapter, a
ruling is about one record (the hash must match), "accept" is allowed only if the recorded shift is below a tenth of the
step-2 limit and must then be given, and "unconverged" turns both starts into unconverged ones.

Every row whose shear ratio is below 1 also gets its distance from laminar friction in the notes (the laminar solution on
its own accepted grid, from the same model files, whose hashes must be the record's).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rsm_rows as T  # noqa: E402
import b1d_score as S  # noqa: E402

LAMINAR_LOG = "validation/turbmom_b1d_ssglrr_laminar.log"
LAMINAR_OTHER = "validation/turbmom_b1d_ssglrr_laminar_other.log"
OTHER_FLOWS = ("annulus_axial", "open_channel", "couette_poiseuille", "injection_suction")
SIX_FLOWS = ("channel", "pipe", "couette", "rotating_channel", "rotating_pipe", "curved_channel")
MMS_LOG = "validation/turbmom_b1d_ssglrr_mms.log"
TWO_CODE_LOGS = ("validation/turbmom_b1d_ssglrr_compare.log", "validation/turbmom_b1d_ssglrr_extremes.log",
                 "validation/turbmom_b1d_ssglrr_rotation.log", "validation/turbmom_b1d_ssglrr_more_compare.log")
HELD = 1e-5
SHIFT_ACCEPTED = 0.1                               # SPEC section 4: a tenth of the step-2 limit (as in the adapter)
MODEL_FILES = ("src/turbmom/b1d_ssglrr.py", "src/turbmom/b1d_ssglrr_rows.py")
NOT_TRANSPORT = "a pass on this row is not a prediction of turbulent transport"
# the strongest rotation with a committed two-code comparison (the rotation log); rows above it say so
COVERED = {"rotating_channel": ("Ro", 2.0), "rotating_pipe": ("N", 1.4)}
BELOW = "turbulent, shear stress below viscous"


class Refused(Exception):
    pass


def two_code():
    """{flow: largest relative difference in the committed comparison logs}: this column's own second code."""
    out, flows = {}, SIX_FLOWS + OTHER_FLOWS
    for log in TWO_CODE_LOGS:
        current = None
        for line in (ROOT / log).read_text(encoding="utf-8").splitlines():
            word = line.split()[0] if line.split() else ""
            if word in flows:
                current = word
            found = re.search(r"difference (\d\.\d+e[-+]\d+)", line)
            if found and current and not line.startswith(("largest", "extremes", "all three")):
                out[current] = max(out.get(current, 0.0), float(found.group(1)))
    return {flow: d for flow, d in out.items() if flow in T.flows()}


def section8():
    found = re.search(r"passed (\d+) of (\d+)", (ROOT / MMS_LOG).read_text(encoding="utf-8"))
    mms = bool(found) and found.group(1) == found.group(2)
    out = {}
    for flow in T.flows():
        log = LAMINAR_OTHER if flow in OTHER_FLOWS else LAMINAR_LOG
        laminar = "failed: 0" in (ROOT / log).read_text(encoding="utf-8")
        out[flow] = dict(laminar=dict(result="pass" if laminar else "fail", log=log),
                         manufactured=dict(result="pass" if mms else "fail", log=MMS_LOG))
    return out


def the_rows(trial):
    rows = T.the_rows(not trial)
    if trial:                                       # what the scorer wants of a row and a stand-in does not carry
        rows = {i: dict(r, cal={}) for i, r in rows.items()}
    return rows


def read(directory, rows, trial):
    """{row_id: (row record, provenance, sha256 of the record file)}; refuses a missing row, a mixed set of sources, or a record of the other kind."""
    got, stamps = {}, set()
    for path in sorted((Path(directory) / "rsm_records").glob("*.json")):
        rec = json.loads(path.read_text(encoding="utf-8"))
        if rec["format"] != T.FORMAT or rec["model"] != T.MODEL or rec["trial"] != trial:
            raise Refused(f"{path.name}: not a {'trial' if trial else 'row'} record of this column")
        prov = rec["provenance"]
        stamps.add(json.dumps([prov["source_sha256"], prov["tool_sha256"]], sort_keys=True))
        for rid, row in rec["rows"].items():
            if rid in got or rid not in rows:
                raise Refused(f"{path.name}: row {rid} is {'there twice' if rid in got else 'not a row of this set'}")
            got[rid] = (row, prov, hashlib.sha256(path.read_bytes()).hexdigest())
    missing = [r for r in rows if r not in got]
    if missing:
        raise Refused(f"{len(missing)} rows have no record yet; nothing is read until every part is in")
    if len(stamps) != 1:
        raise Refused("the parts were not made by identical sources and tools")
    return got


def word(function, choices, where):
    """the one status the scorer accepts."""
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


def answer(rid, row, record, prov, diff):
    starts = []
    for s in record["solves"]["main"]["starts"]:
        def state(c, s=s):
            S.start_state(dict(s, status=c), row, None, rid)
        starts.append(dict(s, status=word(state, S.STATES, f"{rid} start {s['start']}")))
    out = dict(row_id=rid, column=T.COLUMN, inputs=S.inputs_of(row), single_code=diff is None,
               provenance=dict(commit=prov["commit"], script=prov["script"]), solves=dict(main=dict(starts=starts)))
    if diff is not None:
        out["second_code"] = dict(max_rel_difference=diff)

    def state(c):
        got = S.row_state(dict(out, status=c), row, None, rid)[0]
        if got != c:
            raise S.Refused(f"the numbers give {got}")

    out["status"] = word(state, S.ROW_STATES, rid)
    return out


def held(record):
    values = [v for v in record["newton_correction"].values()]
    return any(v == "inf" or v > HELD for v in values)


def ruled(record, digest, ruling, rid):
    """the record as the judge's ruling leaves it."""
    if ruling["record_sha256"] != digest:
        raise Refused(f"ruling on {rid}: it is about another record")
    shift = record["newton_shift"]["main"]
    accept = shift != "inf" and shift < SHIFT_ACCEPTED
    if ruling["ruling"] not in ("accept", "unconverged") or (ruling["ruling"] == "accept") != accept:
        raise Refused(f"ruling on {rid}: {ruling['ruling']!r}, but the recorded shift is {shift} of the step-2 limit "
                      f"(accept below {SHIFT_ACCEPTED})")
    if accept:
        return record
    record = json.loads(json.dumps(record))
    starts = record["solves"]["main"]["starts"]
    for i, t in enumerate(starts):
        grid = (t.get("grids") or [t.get("grid") or S.N_MAX])[-1]
        starts[i] = dict(start=t["start"], iteration_converged=False, grid=grid,
                         attempts=[f"held solve ruled unconverged ({ruling['report']})"])
    return record


def from_laminar(row, record, case, prov, trial):
    """the row's quantity over its laminar value, minus 1, for each start that has a value."""
    if not trial and any(prov["source_sha256"][f] != hashlib.sha256((ROOT / f).read_bytes()).hexdigest()
                         for f in MODEL_FILES):
        raise Refused("the model files here are not those that made the records; use a checkout of that commit")
    mine, rows_map = T.R.load(ROOT, "b1d_ssglrr_rows"), T.R.load(ROOT, "b1d_rows_map")
    key, out = rows_map.quantity_key(row), []
    for start in record["solves"]["main"]["starts"]:
        if "grids" in start:
            lam = mine.laminar_values(case["flow"], mine.build(case), start["grids"][1])[key]
            out.append(f"start {start['start']}: {start['values'][1] / lam - 1:+.4g} on {start['grids'][1]} intervals")
    return out


def notes(rid, row, record, status, diff, case, prov, trial):
    out = []
    low = [x for x in record["shear_ratio"] if x is not None and x < 1]
    if low:
        out.append(f"shear stress below viscous on a start (ratio {min(low):.3g}): {NOT_TRANSPORT}")
        out += [f"from laminar friction, {x}" for x in from_laminar(row, record, case, prov, trial)]
    shear = record["shear_ratio"][0]
    if status == "turbulent" and shear is not None and shear < 1:
        out.append(f"{BELOW} (largest |shear stress|/(nu |strain|) {shear:.3g})")
    elif shear is not None:
        out.append(f"largest |shear stress|/(nu |strain|) {shear:.3g}")
    if row["flow"] in COVERED:
        key, most = COVERED[row["flow"]]
        if row["case_inputs"][key] > most:
            out.append("no two-code comparison at this rotation")
    if diff is None:
        out.append("single-code")
    if "gap_mean" in record:
        out.append(f"plain gap mean, printed beside and never scored: {record['gap_mean']:.6g}")
    if "gap_mean_failed" in record:
        out.append(f"plain gap mean not obtained: {record['gap_mean_failed']}")
    for f in record.get("finer_grids", {}).get("main", []):
        values = ", ".join(f"{n}: {'failed' if v is None else format(v, '.6g')}" for n, v in zip(f["grids"], f["values"]))
        out.append(f"finer grids, start {f['start']}: {values}" + (f"; LABEL {'; '.join(f['labels'])}"
                                                                if f["labels"] else ""))
    for f in record["failed_solves"]:
        out.append("failed solve: start {start}, {grid} intervals ({stage}): largest k {k_max}, k/(omega nu) "
                   "{ratio_k_omega}, shear ratio {ratio_shear}, from laminar {from_laminar}, last residual "
                   "{last_residual}".format(**f))
    return out


def blind(directory, trial):
    """what the judge gets of the held rows: no value, centre, band or error."""
    rows = the_rows(trial)
    return dict(held=[dict(row_id=rid, record_sha256=digest, correction=record["newton_correction"]["main"],
                           shift_in_step2_limits=record["newton_shift"]["main"])
                      for rid, (record, _, digest) in read(directory, rows, trial).items() if held(record)])


def build(directory, trial, rulings=None):
    rows = the_rows(trial)
    cases = {r["row_id"]: case for case, group in T.cases(rows) for r in group}
    rulings = {r["row_id"]: r for r in (rulings or {}).get("rulings", [])}
    records = read(directory, rows, trial)
    unknown = [r for r in rulings if r not in records or not held(records[r][0])]
    if unknown:
        raise Refused(f"rulings on rows that are not held: {', '.join(unknown)}")
    diffs = two_code()
    answers, lines = [], ["# Notes beside the SSG/LRR-omega answers", "",
                          "The rough-wall rows are \"cannot run\": the published model has no roughness condition. They "
                          "are not solved and are not in these answers.", ""]
    for rid, row in rows.items():
        record, prov, digest = records[rid]
        said = []
        if held(record):
            if rid not in rulings:
                lines += [f"## {rid}", f"- HELD (SPEC section 4): correction {record['newton_correction']}; no answer; "
                          f"record sha256 {digest}", ""]
                continue
            record = ruled(record, digest, rulings[rid], rid)
            said = [f"held, ruled {rulings[rid]['ruling']} ({rulings[rid]['report']})"]
        a = answer(rid, row, record, prov, diffs.get(row["flow"]))
        answers.append(a)
        said += notes(rid, row, record, a["status"], diffs.get(row["flow"]), cases[rid], prov, trial)
        if said:
            lines += [f"## {rid}"] + [f"- {x}" for x in said] + [""]
    doc = dict(format=S.FORMAT, columns={T.COLUMN: dict(cal_key=None, reference=None, section8=section8())},
               answers=answers)
    try:
        S.evaluate(json.loads(json.dumps(doc)), rows)
    except S.Refused as e:
        raise Refused(f"the scorer refuses the answers: {e}") from None
    return doc, "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("directory")
    ap.add_argument("--answers")
    ap.add_argument("--notes")
    ap.add_argument("--blind")
    ap.add_argument("--rulings")
    ap.add_argument("--trial", action="store_true")
    args = ap.parse_args(argv)
    try:
        if args.blind:
            found = blind(args.directory, args.trial)
            Path(args.blind).write_text(json.dumps(found, indent=1) + "\n", encoding="utf-8")
            print(f"{len(found['held'])} held rows written")
            return 0
        if not (args.answers and args.notes):
            raise SystemExit("give --answers and --notes, or --blind")
        rulings = json.loads(Path(args.rulings).read_text(encoding="utf-8")) if args.rulings else None
        doc, text = build(args.directory, args.trial, rulings)
    except Refused as e:
        raise SystemExit(f"refused: {e}") from None
    Path(args.answers).write_text(json.dumps(doc, indent=1, allow_nan=False) + "\n", encoding="utf-8")
    Path(args.notes).write_text(text, encoding="utf-8")
    print(f"{len(doc['answers'])} answers written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
