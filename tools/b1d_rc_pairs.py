#!/usr/bin/env python3
"""The value-free list asked for after the table script refused: per record row the number of starts with an accepted
pair, held or not, the finer-grid case, and whether a label of the judge fits (whether tools/b1d_rc_table.judged prints
the row). For a row that does not fit, why each start has no pair: the acceptance test that failed, and the grids.
No value, error, status word or correction is printed. It goes through every row.

    python tools/b1d_rc_pairs.py RUN_DIR
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1d_rc_held as HELD  # noqa: E402
import b1d_rc_holes as H  # noqa: E402
import b1d_rc_table as T  # noqa: E402
import b1d_score as S  # noqa: E402


def why(start, row):
    """the acceptance test of SPEC section 4 that the start did not pass, in words, with its grids."""
    if H.accepted(start, row):
        return "accepted pair on " + "/".join(map(str, start["grids"]))
    if "grids" not in start:
        return (f"no pair: the iteration did not finish (last grid {start.get('grid')}); attempts: "
                + " | ".join(start.get("attempts", [])))
    pair = "/".join(map(str, start["grids"]))
    if "value_tight" not in start:
        return f"no pair: step 2 (two grids within the limit) not met on the finest grids {pair}"
    return f"no pair: the two values of {pair} differ by more than the step-2 limit"


def check(rid, row, model, rec, digest):
    """(starts with a pair, held, finer-grid case, a label fits)."""
    pairs = sum(H.accepted(s, row) is not None for s in rec["solves"]["main"]["starts"])
    labelled = any(f["labels"] for f in rec.get("finer_grids", {}).get("main", []))
    try:
        T.judged(rid, row, model, rec, digest)
        fits = True
    except SystemExit:
        fits = False
    return pairs, HELD.held(rec)[0], HELD.finer_case(rec) if labelled else "no label", fits


def main(run):
    rows, got = S.load_rows(), T.records(run)
    misfits = []
    for (rid, model), (rec, _, digest) in sorted(got.items(), key=lambda x: (x[0][1], x[0][0])):
        pairs, held, case, fits = check(rid, rows[rid], model, rec, digest)
        print(f"{model} {rid} | starts with a pair {pairs} | held {HELD.yn(held)} | finer grids: {case} | "
              f"a label fits {HELD.yn(fits)}")
        if not fits:
            misfits.append((rid, model, rec))
    print(f"record rows {len(got)}; misfits {len(misfits)}")
    for rid, model, rec in misfits:
        for s in rec["solves"]["main"]["starts"]:
            print(f"  {model} {rid} start {s['start']}: {why(s, rows[rid])}")
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
