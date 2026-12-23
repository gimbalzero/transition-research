#!/usr/bin/env python3
"""The answers document of the five scored free-shear rows alone, made by the unchanged adapter.

    python tools/b1d_free_answers.py --records DIR/records -o answers.json        # S-A, k-omega and SST, always together

tools/b1d_adapter.py refuses a model with scored rows that have no record, so that no half-finished run is published. The
wall rows of these three models are published already (run1, run2) under another run.  This script calls the adapter's own
main with the frozen row list cut to the family F7 and changes nothing else: every other check stays, and all five rows
of all three models are still demanded.  Scoring is done afterwards by tools/b1d_publish.py with the full row list.
It prints nothing from a record.
"""
import argparse
import sys
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1d_adapter as A  # noqa: E402

FAMILY, MODELS, SCORED = "F7", ("sa", "kw", "sst"), 5


def free_rows(rows):
    out = {rid: r for rid, r in rows.items() if r["family"] == FAMILY}
    assert sum(r["scored"] for r in out.values()) == SCORED
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--records", required=True)
    ap.add_argument("-o", "--out", required=True)
    args = ap.parse_args(argv)
    cut = free_rows(A.S.load_rows())
    with mock.patch.object(A.S, "load_rows", lambda *a, **k: {rid: dict(r) for rid, r in cut.items()}):
        return A.main(["--records", args.records, "--model", *MODELS, "-o", args.out])


if __name__ == "__main__":
    sys.exit(main())
