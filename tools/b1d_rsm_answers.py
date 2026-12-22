#!/usr/bin/env python3
"""Turn the records of tools/b1d_rsm_rows.py into the scorer's answers (b1d-answers-1, reports/turbmom_ops/b1d/scoring.md).

    python tools/b1d_rsm_answers.py DIR --answers A.json --notes N.md            # the rows
    python tools/b1d_rsm_answers.py DIR --answers A.json --notes N.md --trial    # the off-row stand-ins

Nothing is read into an answer until every row of the column is there, and every part was made by the same sources and
tools. The status words are the frozen scorer's own (tools/b1d_score.py, imported): each word is offered to it and the
one it accepts is kept, and the whole document must pass its evaluate() or nothing is written. A held row (correction
above 1e-5) is left out and named in the notes. The notes hold what the answers format has no field for. Only counts are
printed.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rsm_rows as T  # noqa: E402
import b1d_score as S  # noqa: E402

LAMINAR_LOG = "validation/turbmom_b1d_ssglrr_laminar.log"
MMS_LOG = "validation/turbmom_b1d_ssglrr_mms.log"
TWO_CODE_LOGS = ("validation/turbmom_b1d_ssglrr_compare.log", "validation/turbmom_b1d_ssglrr_extremes.log",
                 "validation/turbmom_b1d_ssglrr_rotation.log")
HELD = 1e-5
# the strongest rotation with a committed two-code comparison (the rotation log); rows above it say so
COVERED = {"rotating_channel": ("Ro", 2.0), "rotating_pipe": ("N", 1.4)}
BELOW = "turbulent, shear stress below viscous"


class Refused(Exception):
    pass


def two_code():
    """{flow: largest relative difference in the committed comparison logs}."""
    out, flows = {}, T.flows()
    for log in TWO_CODE_LOGS:
        current = None
        for line in (ROOT / log).read_text(encoding="utf-8").splitlines():
            word = line.split()[0] if line.split() else ""
            if word in flows:
                current = word
            found = re.search(r"difference (\d\.\d+e[-+]\d+)", line)
            if found and current and not line.startswith(("largest", "extremes", "all three")):
                out[current] = max(out.get(current, 0.0), float(found.group(1)))
    return out


def section8():
    laminar = "failed: 0" in (ROOT / LAMINAR_LOG).read_text(encoding="utf-8")
    found = re.search(r"passed (\d+) of (\d+)", (ROOT / MMS_LOG).read_text(encoding="utf-8"))
    mms = bool(found) and found.group(1) == found.group(2)
    one = dict(laminar=dict(result="pass" if laminar else "fail", log=LAMINAR_LOG),
               manufactured=dict(result="pass" if mms else "fail", log=MMS_LOG))
    return {flow: one for flow in T.flows()}


def the_rows(trial):
    rows = T.the_rows(not trial)
    if trial:                                       # what the scorer wants of a row and a stand-in does not carry
        rows = {i: dict(r, cal={}) for i, r in rows.items()}
    return rows


def read(directory, rows, trial):
    """{row_id: (row record, provenance)}; refuses a missing row, a mixed set of sources, or a record of the other kind."""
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
            got[rid] = (row, prov)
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


def notes(rid, row, record, status, diff):
    out = []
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
    for f in record["failed_solves"]:
        out.append("failed solve: start {start}, {grid} intervals ({stage}): largest k {k_max}, k/(omega nu) "
                   "{ratio_k_omega}, shear ratio {ratio_shear}, from laminar {from_laminar}, last residual "
                   "{last_residual}".format(**f))
    return out


def build(directory, trial):
    rows = the_rows(trial)
    records = read(directory, rows, trial)
    diffs = two_code()
    answers, lines = [], ["# Notes beside the SSG/LRR-omega answers", "",
                          "The rough-wall rows are \"cannot run\": the published model has no roughness condition. They "
                          "are not solved and are not in these answers.", ""]
    for rid, row in rows.items():
        record, prov = records[rid]
        if held(record):
            lines += [f"## {rid}", f"- HELD (SPEC section 4): correction {record['newton_correction']}; no answer", ""]
            continue
        a = answer(rid, row, record, prov, diffs.get(row["flow"]))
        answers.append(a)
        said = notes(rid, row, record, a["status"], diffs.get(row["flow"]))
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
    ap.add_argument("--answers", required=True)
    ap.add_argument("--notes", required=True)
    ap.add_argument("--trial", action="store_true")
    args = ap.parse_args(argv)
    try:
        doc, text = build(args.directory, args.trial)
    except Refused as e:
        raise SystemExit(f"refused: {e}") from None
    Path(args.answers).write_text(json.dumps(doc, indent=1, allow_nan=False) + "\n", encoding="utf-8")
    Path(args.notes).write_text(text, encoding="utf-8")
    print(f"{len(doc['answers'])} answers written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
