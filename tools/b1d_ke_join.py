#!/usr/bin/env python3
"""One new free-shear answers document: the published reference columns beside the Launder-Sharma column, scored by the
frozen scorer (SPEC section 8: a flow's rows count once some column of the document that passed checks 1 and 2 has an
agreeing second code on it; reports/turbmom_ops/b1d/launch_ke_free.md).

    python tools/b1d_ke_join.py --reference REF.json [REF2.json ...] --ke KE.json --answers OUT.json --page OUT.md
    ... --comparison SEALED/compare.json          # the verdicts of tools/b1d_ke_second_compare.py

The inputs are read, never edited.  Every reference answer stands in the new document byte for byte as in its own file.
Jets and wake of the added column stay "single-code".  The scorer's tables are its own; beside every place that carries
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
FRONT = (
    "# B1D free shear: the reference columns and " + T.COLUMN,
    "",
    "- A new document made from published answers; none of them is edited or solved again.",
    f"- {CALIBRATION} Any of these rows may be a calibration flow of the 1974 model.",
    f"- {T.COLUMN}: jets and wake are single-code; they count here because another column of this document has an "
    "agreeing second code on the flow (SPEC section 8).",
    "- Not blind and not a prediction: reports/turbmom_ops/b1d/baseline_ke.md section 8 states the expected outcome "
    "for jets and wake.",
    "- A pass means inside the scatter of measured spreading rates, not accuracy.",
)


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
                said.append(f"{a['row_id']}: not run: not verified (the second code does not agree on the {flow}); no "
                            "family score")
                continue
        elif found:
            a = dict(a, single_code=False,
                     second_code=dict(max_rel_difference=max([*found.values(),
                                                              *a.get("second_code", {}).values()])))
        out.append(a)
    return out, said


def join(references, ke, comparison=None):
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
    said = []
    if comparison is not None:
        found, _, digest = read(comparison)
        inputs[Path(comparison).name] = digest
        if found.get("trial") is not False:
            raise A.Refused(f"{comparison}: not the comparison of the rows")
        mine = [a for a in doc["answers"] if a["column"] == T.COLUMN]
        mine, said = with_comparison(mine, found["rows"], rows)
        doc["answers"] = [a for a in doc["answers"] if a["column"] != T.COLUMN] + mine
    try:
        S.evaluate(json.loads(json.dumps(doc)), rows)
    except S.Refused as e:
        raise A.Refused(f"the scorer refuses the joined document: {e}") from None
    return doc, inputs, said


def beside(tables):
    """the scorer's text with the calibration line after every table or note that carries its F7 heading."""
    out, owed = [], False
    for line in tables.split("\n"):
        if owed and not line.startswith("|"):
            out += ["", f"*{CALIBRATION}*", ""]
            owed = False
        out.append(line)
        if S.F7_LABEL in line:
            if line.startswith("|"):
                owed = True
            else:
                out.append(f"*{CALIBRATION}*")
    return "\n".join(out + (["", f"*{CALIBRATION}*"] if owed else []))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--reference", nargs="+", required=True)
    ap.add_argument("--ke", required=True)
    ap.add_argument("--answers", required=True)
    ap.add_argument("--page", required=True)
    ap.add_argument("--comparison")
    args = ap.parse_args(argv)
    out = Path(args.answers)
    if out.resolve() in {Path(p).resolve() for p in [*args.reference, args.ke]} or out.exists():
        raise SystemExit("refused: --answers must be a new file")
    try:
        doc, inputs, said = join(args.reference, args.ke, args.comparison)
        text = json.dumps(doc, indent=1, allow_nan=False) + "\n"
        out.write_text(text, encoding="utf-8")
        tables = A.tables(out)
    except A.Refused as e:
        raise SystemExit(f"refused: {e}") from None
    head = list(FRONT) + [f"- {x}" for x in said] + [""] + [f"- input {name}: sha256 {digest}" for name, digest in inputs.items()] + [""]
    Path(args.page).write_text("\n".join(head) + "\n" + beside(tables) + "\n", encoding="utf-8")
    print(f"{len(doc['answers'])} answers, {len(doc['columns'])} columns")
    return 0


if __name__ == "__main__":
    sys.exit(main())
