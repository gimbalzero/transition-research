#!/usr/bin/env python3
"""Value-free look at sealed free-shear records for false coarse-grid states, before they are opened.

    python tools/b1d_free_holes.py RECORD.json ...

Prints yes or no per row and nothing else of a record: no value, no difference, no status.  Rule (the one the judge gave for
another column, judge/b1d_rsm_failing_parts.md, question 3): (a) both starts have an accepted pair and agree within the
step-2 limit; (b) no finer grid carries a label.  (a) and (b): stands.  Not (a): SPEC's own status applies.  (a) and
not (b): published with its label and named to the judge in the audit.  Limits are the frozen scorer's."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1d_score as S  # noqa: E402


def has_pair(start, row):
    if not ("grids" in start and "value_tight" in start and len(start.get("values", [])) == 2):
        return False
    a, b = start["values"]
    return bool(S._within(b - a, S.step2_limit(row, b)))


def look(row, rec):
    starts = rec["solves"]["main"]["starts"]
    a = len(starts) == 2 and all(has_pair(s, row) for s in starts)
    if a:
        u, v = (s["values"][1] for s in starts)
        a = bool(S._within(v - u, S.step2_limit(row, u)))
    finer = rec.get("finer_grids", {}).get("main", [])
    b = bool(finer) and all(not f["labels"] for f in finer)
    short = any(max(f["grids"], default=0) < 3200 for f in finer) or not finer
    return a, b, short


def category(a, b):
    return "stands" if a and b else "named to the judge" if a else "SPEC status applies"


def main(argv=None):
    rows, yn = S.load_rows(), lambda x: "yes" if x else "no"
    for path in argv if argv is not None else sys.argv[1:]:
        rec = json.loads(Path(path).read_text(encoding="utf-8"))
        for rid, r in rec["rows"].items():
            a, b, short = look(rows[rid], r)
            print(f"{rec['model']} {rid} | a {yn(a)} | b {yn(b)} | finest below 3200 {yn(short)} | {category(a, b)}")


if __name__ == "__main__":
    main()
