#!/usr/bin/env python3
"""Value-free: what sealed free-shear records of the Launder-Sharma column say about non-positive nodes (SPEC section 12,
2026-12-23).  The run counted, on every full solve a record rests on, the interior nodes where k or eps is not positive.

    python tools/b1d_ke_free_nodes.py RECORD.json ...

Per row: the largest count among accepted solves (0 by the acceptance rule), the number of solves refused for a
non-positive node, and yes/no for "a count is there and both are zero".  Nothing else of a record is printed."""
import json
import sys
from pathlib import Path

KEYS = ("non_positive_nodes", "solves_with_non_positive_nodes")


def look(rec):
    """(accepted, refused) as whole numbers, or None where the record does not hold them."""
    got = [(rec.get("scaled_residual") or {}).get(k) for k in KEYS]
    return tuple(got) if all(type(v) is int and v >= 0 for v in got) else None


def main(argv=None):
    paths = argv if argv is not None else sys.argv[1:]
    bad = 0
    for path in paths:
        for rid, rec in json.loads(Path(path).read_text(encoding="utf-8"))["rows"].items():
            got = look(rec)
            bad += got != (0, 0)
            print(f"{rid} | " + ("no count in the record | none: no" if got is None else
                  f"nodes in accepted solves {got[0]} | solves refused for it {got[1]} | none: "
                  f"{'yes' if got == (0, 0) else 'no'}"))
    print(f"{len(paths)} records; rows without a clean count: {bad}")
    return 1 if bad or not paths else 0


if __name__ == "__main__":
    sys.exit(main())
