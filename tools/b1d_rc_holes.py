#!/usr/bin/env python3
"""The value-free check for false coarse-grid states over every row of the sealed side-column records
(judge/b1d_rsm_failing_parts.md, question 3, as in tools/b1d_rsm_holes.py of 55bb7aab). It prints yes, no and the
categories, and nothing else from a record: no value, no difference, no status.

    python tools/b1d_rc_holes.py RECORD_DIR SIGNS_FILE

The agreement test and its limit are the frozen scorer's (tools/b1d_score.py: step2_limit, _within). SIGNS_FILE is the
sign replay's output (validation/turbmom_b1d_rc_signs.py), one line per part; all 32 must be in it. The residual
reading of the other check is not run on these records, so its conditions on |R| are not applied here.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1d_score as S  # noqa: E402

STANDS, SPEC, JUDGE = "stands", "SPEC status applies (possibly a coarse-grid state)", "to the judge"
FINE, PARTS = 3200, 32
NONE = "no accepted or check solve: none to check"


def signs(text):
    """{part: (clean for the judge's purpose, words)} from the sign replay's lines."""
    out = {}
    for line in text.splitlines():
        m = re.match(r"((?:sa_rc|sst_vrc)_\d{3}): (.*)$", line.strip())
        if not m:
            continue
        part, rest = m.groups()
        full = re.fullmatch(r"identical (yes|NO)\s+solves looked at (\d+) of (\d+)\s+bad nodes (\d+)", rest)
        if rest == NONE:
            out[part] = (True, "none to check")
        elif full:
            same, got, need, bad = full.groups()
            out[part] = (same == "yes" and got == need and bad == "0", rest)
        else:
            raise SystemExit(f"refused: unread sign line for {part}")
    return out


def accepted(start, row):
    """the start's accepted pair [coarse, fine], or None: two grids within the limit and a tighter-tolerance value."""
    if not ("grids" in start and "value_tight" in start):
        return None
    a, b = start["values"]
    return list(start["grids"]) if S._within(b - a, S.step2_limit(row, b)) else None


def check_row(row, record_row):
    starts = record_row["solves"]["main"]["starts"]
    pairs = [accepted(s, row) for s in starts]
    a = len(pairs) == 2 and all(p is not None for p in pairs)
    if a:
        first, second = (s["values"][1] for s in starts)
        a = S._within(second - first, S.step2_limit(row, first))
    b = all(not f["labels"] for f in record_row.get("finer_grids", {}).get("main", []))
    return dict(a=a, b=b, pair_to_3200=any(p and p[1] >= FINE for p in pairs))


def category(got, clean):
    if not clean:
        return JUDGE
    if not got["a"]:
        return SPEC
    return STANDS if got["b"] else JUDGE


def yn(x):
    return "yes" if x else "no"


def main(directory, signs_file):
    checked = signs(Path(signs_file).read_text(encoding="utf-8"))
    files = sorted(Path(directory).glob("*.json"))
    if len(files) != PARTS or {f.stem for f in files} != set(checked):
        raise SystemExit(f"refused: {len(files)} records and {len(checked)} sign lines; {PARTS} of each are needed")
    rows, totals, judged = S.load_rows(), Counter(), []
    for f in files:
        record = json.loads(f.read_text(encoding="utf-8"))
        for rid, record_row in record["rows"].items():
            got = check_row(rows[rid], record_row)
            cat = category(got, checked[f.stem][0])
            totals[(record["model"], cat)] += 1
            if cat == JUDGE:
                judged.append(f"{f.stem} {rid}")
            print(f"{f.stem} {rid} | a {yn(got['a'])} | b {yn(got['b'])} | pair to 3200 {yn(got['pair_to_3200'])} | {cat}")
    print("counts by column and category:")
    for (model, cat), n in sorted(totals.items()):
        print(f"  {model}: {cat}: {n}")
    print("rows for the judge: " + (str(len(judged)) if judged else "none"))
    for x in judged:
        print("  " + x)
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
