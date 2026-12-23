#!/usr/bin/env python3
"""One new free-shear answers document: the published reference columns beside the Launder-Sharma column, scored by the
frozen scorer (SPEC section 8: a flow's rows count once some column of the document that passed checks 1 and 2 has an
agreeing second code on it; reports/turbmom_ops/b1d/launch_ke_free.md).

    python tools/b1d_ke_join.py --reference REF.json [REF2.json ...] --ke KE.json --answers OUT.json --page OUT.md \
        --comparison SEALED/compare.json --records RUN/ke_records --ledger RUN/ke_runs.jsonl
    ... --no-comparison          # instead of the last three: says so on the page

With --comparison (the verdicts of tools/b1d_ke_second_compare.py) each of its five record hashes must be that of the
record file and of the run list, and the column's answers must hold those records' numbers.

The inputs are read, never edited.  Every reference answer stands in the new document byte for byte as in its own file.
Jets and wake of the added column stay "single-code" unless --comparison says they agree.  The scorer's tables are its own; beside every place that carries
its F7 calibration heading a line says that the added column's calibration is unknown.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_ke_answers as A  # noqa: E402
import b1d_ke_rows as T  # noqa: E402
import b1d_score as S  # noqa: E402

CALIBRATION = f"Added beside the F7 heading: for the column {T.COLUMN} the calibration of F7 is unknown."
LABELS = ("Calibration: the five free-shear rows are calibration flows for k-omega 2006 and (unverified) for S-A; not "
          f"known for SST; unknown for {T.COLUMN}. Not blind.")
FRONT = (
    "# B1D free shear: the reference columns and " + T.COLUMN,
    "",
    "- A new document made from published answers; none of them is edited or solved again.",
    f"- {CALIBRATION} Any of these rows may be a calibration flow of the 1974 model.",
    "- Not blind and not a prediction: reports/turbmom_ops/b1d/baseline_ke.md section 8 states the expected outcome "
    "for jets and wake.",
    "- A pass means inside the scatter of measured spreading rates, not accuracy.",
)
R0, R06 = "free_shear.S.mixing_r0", "free_shear.S.mixing_r06"
NAMES = {"free_shear.S.plane_jet": "plane jet", "free_shear.S.round_jet": "round jet",
         "free_shear.S.plane_wake": "plane wake", R06: "mixing layer r = 0.6"}


def fixed_text():
    """SPEC section 13's free-shear text, as it stands in this checkout."""
    spec = (ROOT / "reports/turbmom_ops/b1d/SPEC.md").read_text(encoding="utf-8")
    section = spec[spec.index("## 13. Limits of the freeze"):]
    start = section.index("- **Free shear.**")
    return section[start:section.index("\n- ", start + 5)].rstrip()


def why_not(v):
    """a row whose comparison did not agree, in words: a failed check is not a disagreement."""
    if v["why"] == "more than 0.1 %":
        return "the two codes differ by more than 0.1 %"
    return (f"the check failed ({v['why']}); this is a failure of the check, not of the model or of the first code")


def comparison_text(verdicts):
    """(lines for the head of the page, {row id: line to stand beside it}) that follow the verdicts."""
    if verdicts is None:
        line = ("No comparison of the second code on the rows is applied to this page. Jets and wake are single-code: "
                "they count here because another column of this document has an agreeing second code on the flow "
                "(SPEC section 8).")
        return [line], {}
    head, beside_row = [], {}
    agreed = [rid for rid in NAMES if verdicts[rid]["compared"] is True and verdicts[rid]["agrees"] is True]
    failed = [rid for rid in NAMES if verdicts[rid]["compared"] is True and verdicts[rid]["agrees"] is not True]
    if agreed:
        names = [NAMES[rid] for rid in agreed]
        listed = ", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else names[0]
        largest = max(abs(verdicts[rid]["difference"]) for rid in agreed)
        head.append(f"{listed[0].upper()}{listed[1:]}: a second code, with a different discretisation and written from "
                    "the same model page, gives the same spreading rate within 0.1 % on the row itself (largest "
                    f"difference {largest:.1e}). This checks the numerical solution, not the model or its page.")
    for rid in failed:
        flow = "both mixing rows are" if rid == R06 else "the row is"
        head.append(f"{NAMES[rid].capitalize()}: {why_not(verdicts[rid])}. As fixed before the comparison, {flow} not run: not "
                    "verified, with no family score.")
        for other in ([R0, R06] if rid == R06 else [rid]):
            beside_row[other] = f"{other}: not run: not verified ({why_not(verdicts[rid])})."
    for rid in NAMES:
        if verdicts[rid]["compared"] is not True:
            rest = ("it keeps its status" if rid == R06 else "it keeps its status and stays single-code")
            head.append(f"{NAMES[rid].capitalize()}: not compared, the column's row has no accepted value; {rest}.")
    if R06 not in failed:
        alone = verdicts[R06]["compared"] is not True
        line = ("r = 0 was not compared: the second code does not settle there"
                + ("; with no accepted value at r = 0.6 it rests on r = 0.3 alone" if alone else "") + ".")
        head.append(line)
        beside_row[R0] = f"{R0}: {line}"
    head.append("The comparison was made on the rows themselves, sealed: SPEC section 8 speaks of parameters that are "
                "not rows, and for the jets and the wake no such parameters exist with the published model.")
    return head, beside_row


def sealed_records(verdicts, records, ledger, answers):
    """the five hashes of the comparison are those of the record files and of the run list, and the column's answers
    hold those records' numbers."""
    sealed = {}
    for line in Path(ledger).read_text(encoding="utf-8").splitlines():
        e = json.loads(line)
        if e["event"] == "written" and len(e["rows"]) == 1:
            sealed[e["rows"][0]] = e["record_sha256"]
    files = {}
    for path in sorted(Path(records).glob("free_*.json")):
        data = path.read_bytes()
        for rid, row in json.loads(data)["rows"].items():
            files[rid] = (hashlib.sha256(data).hexdigest(), row)
    mine = {a["row_id"]: a for a in answers}
    for rid, v in verdicts.items():
        if rid not in files or rid not in sealed or rid not in mine:
            raise A.Refused(f"{rid}: no record, run-list line or answer to hold the comparison against")
        digest, row = files[rid]
        if not v["record_sha256"] == digest == sealed[rid]:
            raise A.Refused(f"{rid}: the comparison, the record file and the run list do not name one record")
        bare = lambda starts: [{k: x for k, x in s.items() if k not in ("status", "solver_status")} for s in starts]
        if bare(mine[rid]["solves"]["main"]["starts"]) != bare(row["solves"]["main"]["starts"]):
            raise A.Refused(f"{rid}: the answers do not hold this record's numbers")


def block(answer):
    """an answer as it stands in a document written with indent=1."""
    return textwrap.indent(json.dumps(answer, indent=1, allow_nan=False), "  ")


def read(path):
    text = Path(path).read_text(encoding="utf-8")
    return json.loads(text), text, hashlib.sha256(text.encode("utf-8")).hexdigest()


def with_comparison(answers, verdicts, rows):
    """the added column's answers after the comparison of the second code on each row (launch_ke_free.md), and a line
    per flow that changes.  A flow agrees when none of its compared rows disagrees: its answers then carry the largest
    difference and are not single-code.  A flow with a disagreement is not run: its compared answers are left out."""
    if set(verdicts) != set(T.free_rows(True)):
        raise A.Refused("the comparison does not hold a verdict for each of the five rows")
    flows = {}
    for rid, v in verdicts.items():
        if v["flow"] != rows[rid]["flow"]:
            raise A.Refused(f"comparison, {rid}: another flow")
        d = v["difference"]
        good = v["compared"] is True and v["agrees"] is True and isinstance(d, float) and abs(d) <= 1e-3
        if v["compared"] is True:
            flows.setdefault(v["flow"], {})[rid] = abs(d) if good else None
    out, said = [], []
    for a in answers:
        flow = rows[a["row_id"]]["flow"]
        found = flows.get(flow)
        if found and None in found.values():
            if verdicts.get(a["row_id"], {}).get("follows_flow") is True:
                said.append(f"{a['row_id']}: answer left out (not run: not verified on the {flow}).")
                continue
        elif found:
            a = dict(a, single_code=False,
                     second_code=dict(max_rel_difference=max([*found.values(),
                                                              *a.get("second_code", {}).values()])))
        out.append(a)
    return out, said


def join(references, ke, comparison=None, records=None, ledger=None):
    """(the new document, {file: sha256}); refused unless every reference answer is carried byte for byte."""
    rows = S.load_rows()
    doc = dict(format=S.FORMAT, columns={}, answers=[])
    inputs = {}
    for path in [*references, ke]:
        part, text, digest = read(path)
        inputs[Path(path).name] = digest
        if part.get("format") != S.FORMAT:
            raise A.Refused(f"{path}: not an answers document of this format")
        both = set(part["columns"]) & set(doc["columns"])
        if both:
            raise A.Refused(f"{path}: column {', '.join(sorted(both))} is there twice")
        if (T.COLUMN in part["columns"]) != (path == ke) or (path == ke and set(part["columns"]) != {T.COLUMN}):
            raise A.Refused(f"{path}: the {T.COLUMN} column comes from --ke and from nowhere else")
        for a in part["answers"]:
            if rows.get(a["row_id"], {}).get("family") != "F7":
                raise A.Refused(f"{path}: {a['row_id']} is not a free-shear row")
            if block(a) not in text:
                raise A.Refused(f"{path}: {a['row_id']} is not written as this tool writes it, so it cannot be carried "
                                "byte for byte")
        doc["columns"].update(part["columns"])
        doc["answers"] += part["answers"]
        if part.get("invented"):
            doc["invented"] = True
    said, verdicts = [], None
    if comparison is not None:
        found, _, digest = read(comparison)
        inputs[Path(comparison).name] = digest
        if found.get("trial") is not False:
            raise A.Refused(f"{comparison}: not the comparison of the rows")
        verdicts = found["rows"]
        mine = [a for a in doc["answers"] if a["column"] == T.COLUMN]
        if records is None or ledger is None:
            raise A.Refused("a comparison is applied only with --records and --ledger")
        if set(verdicts) != set(T.free_rows(True)):
            raise A.Refused("the comparison does not hold a verdict for each of the five rows")
        sealed_records(verdicts, records, ledger, mine)
        mine, said = with_comparison(mine, verdicts, rows)
        doc["answers"] = [a for a in doc["answers"] if a["column"] != T.COLUMN] + mine
    try:
        S.evaluate(json.loads(json.dumps(doc)), rows)
    except S.Refused as e:
        raise A.Refused(f"the scorer refuses the joined document: {e}") from None
    return doc, inputs, said, verdicts


def beside(tables, notes=None):
    """the scorer's text with, after every table or note that carries the F7 heading, the calibration line, and after
    every table that holds a row named in `notes`, that row's line."""
    marks = {S.F7_LABEL: CALIBRATION, **{f"| {rid} ": line for rid, line in (notes or {}).items()}}
    out, owed = [], []
    for line in tables.split("\n"):
        if owed and not line.startswith("|"):
            out += [""] + [f"*{x}*" for x in owed] + [""]
            owed = []
        out.append(line)
        for mark, text in marks.items():
            if mark in line:
                if line.startswith("|"):
                    owed += [] if text in owed else [text]
                else:
                    out.append(f"*{text}*")
    return "\n".join(out + ([""] + [f"*{x}*" for x in owed] if owed else []))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--reference", nargs="+", required=True)
    ap.add_argument("--ke", required=True)
    ap.add_argument("--answers", required=True)
    ap.add_argument("--page", required=True)
    ap.add_argument("--comparison")
    ap.add_argument("--no-comparison", action="store_true")
    ap.add_argument("--records")
    ap.add_argument("--ledger")
    args = ap.parse_args(argv)
    out = Path(args.answers)
    if out.resolve() in {Path(p).resolve() for p in [*args.reference, args.ke]} or out.exists():
        raise SystemExit("refused: --answers must be a new file")
    if (args.comparison is None) != args.no_comparison:
        raise SystemExit("refused: give --comparison (with --records and --ledger) or --no-comparison")
    try:
        doc, inputs, said, verdicts = join(args.reference, args.ke, args.comparison, args.records, args.ledger)
        text = json.dumps(doc, indent=1, allow_nan=False) + "\n"
        out.write_text(text, encoding="utf-8")
        tables = A.tables(out)
    except A.Refused as e:
        raise SystemExit(f"refused: {e}") from None
    lines, notes = comparison_text(verdicts)
    head = list(FRONT) + [f"- {x}" for x in [*lines, *said]]
    if args.comparison:
        head.append(f"- compare.json sha256 {inputs[Path(args.comparison).name]}")
    head += [""] + [f"- input {name}: sha256 {digest}" for name, digest in inputs.items()]
    head += ["", "## Fixed text (SPEC section 13) and calibration labels", "", fixed_text(), f"- {LABELS}", ""]
    Path(args.page).write_text("\n".join(head) + "\n" + beside(tables, notes) + "\n", encoding="utf-8")
    print(f"{len(doc['answers'])} answers, {len(doc['columns'])} columns")
    return 0


if __name__ == "__main__":
    sys.exit(main())
