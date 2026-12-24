#!/usr/bin/env python3
"""The value-free held check of the sealed side-column records (judge/b1d_rc_open_gate.md, "what is missing", A).

    python tools/b1d_rc_held.py RECORD_DIR

Per record row: the record's sha256, held yes or no (SPEC section 4 step 3: a Newton correction above 1e-5), if held
whether newton_shift is below 0.1 (in step-2 limits), and for sst_vrc_010 which of the judge's three cases applies.
Nothing else from a record is printed: no value, no correction, no status.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from b1d_adapter import HELD_ABOVE, SHIFT_ACCEPTED  # noqa: E402

FINER_FAILED, FINER_MOVED = "finer grid failed", "finer grid moved more than the limit"
CASE_PART = "sst_vrc_010"
HELD_CASE, FAILED_ONLY, NOT_CONFIRMED = ("held", "only finer grid failed, and a finer grid solved within the limit",
                                         "moved, or no finer grid solved")


def held(record_row):
    """(held, shift below 0.1 or None where not held)."""
    high = [n for n, v in record_row.get("newton_correction", {}).items()
            if v is not None and (v == "inf" or v > HELD_ABOVE)]
    if not high:
        return False, None
    shift = record_row.get("newton_shift", {})
    return True, all(shift.get(n) not in (None, "inf") and shift[n] < SHIFT_ACCEPTED for n in high)


def grid_case(record_row):
    """of the two cases that do not depend on the hold: what the finer grids of a labelled row show."""
    starts = record_row["solves"]["main"]["starts"]
    finer = record_row.get("finer_grids", {}).get("main", [])
    labels = {x for f in finer for x in f["labels"]}
    solved = any(v is not None and n > starts[f["start"] - 1]["grids"][1]
                 for f in finer if "grids" in starts[f["start"] - 1]
                 for n, v in zip(f["grids"], f["values"]))
    return FAILED_ONLY if labels == {FINER_FAILED} and solved else NOT_CONFIRMED


def finer_case(record_row):
    """the judge's three cases for a row whose finer grids carry a label."""
    return HELD_CASE if held(record_row)[0] else grid_case(record_row)


def yn(x):
    return "yes" if x else "no"


def main(directory):
    count = n = 0
    for path in sorted(Path(directory).glob("*.json")):
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        for rid, record_row in json.loads(data)["rows"].items():
            is_held, small = held(record_row)
            n, count = n + 1, count + is_held
            line = f"{path.stem} {rid} | record {digest} | held {yn(is_held)}"
            if is_held:
                line += f" | shift below 0.1 {yn(small)}"
            if path.stem == CASE_PART:
                line += f" | case: {finer_case(record_row)}"
            print(line)
    print(f"record rows {n}; held {count}")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
