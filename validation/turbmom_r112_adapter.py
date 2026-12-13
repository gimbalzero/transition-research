"""Result 112, check of the committed-value adapter (R112.md, judge GATE condition 5), before any solver run.

The adapter in turbmom_r112_common reads Result 52's committed values from validation/turbmom_scorecard_unified.json
(layout {column: {"values": {row key: value}}}, no "models" key) and its committed cell texts from the per-row table of
validation/turbmom_scorecard_unified.log; `row_marks_unified` applies tools/progress.py's row_marks definition to that
per-row table.  This script checks that:
  1. the adapter returns exactly the 68 in-scope committed cells (69 in-scope rows minus the marched wake, which has
     no solver on path r52, '–');
  2. each committed value agrees with the number printed in its committed cell (to the printed precision), so values
     and cells are matched to the same rows;
  3. the per-row marks give tools/progress.py's committed counts for the Result 52 rule (grouped table read by
     progress.score), family by family.
No solver is run.

    python validation/turbmom_r112_adapter.py   -> .log
"""
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_common as C  # noqa: E402

sys.path.insert(0, str(C.ROOT / "tools"))
import progress as PG  # noqa: E402

SC = C.SC
L = []
P = lambda s="": (print(s), L.append(s))
NUM = re.compile(r"[-+]?\d+\.\d+")


def main():
    fails = []
    P("Result 112: committed-value adapter check (R112.md condition 5), no solver run")
    P(f"committed values: validation/{C.UNIFIED_JSON} [column]['values']; cells: validation/{C.COL_LOG['Result 52']}.log"
      " per-row table")
    P("")
    vals = C.committed()["Result 52"]
    cells = C.committed_cells()["Result 52"]
    nos = [k for k in C.ROWKEYS if k not in vals]
    P(f"1. in-scope rows {len(C.ROWKEYS)}; committed values returned {len(vals)}; rows with no committed value: "
      + (", ".join(f"{k} [{cells.get(k, '?')}]" for k in nos) or "none"))
    if len(vals) != 68:
        fails.append(f"adapter returns {len(vals)} cells, not 68")
    for k in nos:
        if cells.get(k, "–") != "–":
            fails.append(f"{k}: no committed value but committed cell {cells.get(k)!r}")
    P("")
    P("2. committed value (repr) against the committed cell (printed precision)")
    nok = 0
    for k in C.ROWKEYS:
        if k not in vals:
            continue
        v, t = vals[k], cells.get(k)
        m = NUM.search(t or "")
        ok = False
        if m and math.isfinite(v):
            s = m.group()
            dec = len(s.split(".")[1])
            shown = float(s)
            x = v                                                   # error rows are % in the JSON as in the cell
            ok = abs(round(x, dec) - shown) <= 0.5 * 10 ** -dec + 1e-12
        nok += ok
        if not ok:
            fails.append(f"{k}: value {v!r} vs cell {t!r}")
        P(f"   {k:22s} {v!r:>24s}   {t:14s} {'ok' if ok else 'MISMATCH'}")
    P(f"   {nok}/{len(vals)} agree")
    P("")
    spec = json.loads(PG.SPEC.read_text())
    fams = spec["families"]
    marks = C.row_marks_unified(fams)
    got = {f["key"]: sum(1 for (fk, _, _), ok in marks.items() if fk == f["key"] and ok) for f in fams}
    rows = {f["key"]: sum(1 for (fk, _, _) in marks if fk == f["key"]) for f in fams}
    rule = next(r for r in spec["rules"] if r["column"] == "Result 52" and "fallback_for" not in r)
    tot, fam = PG.score(rule, fams)
    pg = {f["key"]: p for f, p, _ in fam}
    P("3. per-row marks (row_marks definition on the per-row table) against tools/progress.py's committed Result 52 counts")
    for f in fams:
        n = sum(f["rows"].values())
        P(f"   {f['key']:5s} rows in table {rows[f['key']]:>2d}/{n:<2d}  passes {got[f['key']]:>2d}  progress.py {pg[f['key']]:>2d}"
          + ("" if got[f["key"]] == pg[f["key"]] else "  MISMATCH"))
        if got[f["key"]] != pg[f["key"]]:
            fails.append(f"family {f['key']}: row marks {got[f['key']]} vs progress.py {pg[f['key']]}")
        if rows[f["key"]] not in (0, n):
            fails.append(f"family {f['key']}: {rows[f['key']]} rows in the table, benchmark has {n}")
    P(f"   progress.py total {round(100 * tot, 1):.1f}%")
    P("")
    P("VERDICT: " + ("adapter PASS (68 committed cells; values match cells; marks match progress.py)" if not fails
                     else "adapter FAIL: " + "; ".join(fails)))
    (C.V / "turbmom_r112_adapter.log").write_text("\n".join(L) + "\n")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
