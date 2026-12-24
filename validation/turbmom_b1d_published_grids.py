"""Do the published wall columns rest on coarse-grid states that finer grids leave?

Why: the judge found, off the rows, converged but false coarse-grid states of SSG/LRR-omega that a small residual and
the pair test can miss (reports/turbmom_ops/judge/b1d_rsm_failing_parts.md, question 3).  This reads the records of the
published runs only and applies the same two questions: do both starts agree, and does the accepted value stay on every
finer grid the record holds (to 3200 intervals or more).  The final-check family (F4) is left out.  It cannot see a
false state that both starts share on every grid."""
import json
from collections import Counter, defaultdict
from pathlib import Path

B1D = Path(__file__).resolve().parents[1] / "reports/turbmom_ops/b1d"
RUNS = ("run1", "run2", "run3", "ke_run1")
LIMIT = 1e-3                                                      # the largest pair limit SPEC section 4 allows


def families():
    rows = json.loads((B1D / "rows.json").read_text())
    rows = rows.get("rows", rows)
    items = rows.items() if isinstance(rows, dict) else ((r.get("row_id", r.get("id")), r) for r in rows)
    return {k: r.get("family") for k, r in items if isinstance(r, dict)}


def rel(a, b):
    return abs(a - b) / max(abs(a), 1e-300)


def number(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool)


def main():
    family = families()
    print("published wall columns, final-check family left out; largest changes in percent")
    print(f"{'run':8s} {'model':5s} {'rows':>5s} {'starts':>7s} {'no pair':>8s} {'no finer':>9s} {'finest < 3200':>14s} "
          f"{'labels':>7s} {'starts differ':>14s} {'finer moves':>12s}   > 0.1 %")
    for run in RUNS:
        count, move, apart, over = defaultdict(Counter), defaultdict(float), defaultdict(float), Counter()
        for path in sorted((B1D / run / "records").glob("*.json")):
            rec = json.loads(path.read_text())
            m = rec["model"]
            for rid, row in rec["rows"].items():
                if family.get(rid) == "F4":                       # transitional rows are in another list
                    continue
                count[m]["rows"] += 1
                for name, solve in (row.get("solves") or {}).items():
                    accepted = []
                    for s in solve.get("starts", []):
                        count[m]["starts"] += 1
                        values, grids = s.get("values") or [], s.get("grids") or []
                        if len(values) < 2 or not number(values[-1]):
                            count[m]["no pair"] += 1
                            continue
                        accepted.append(values[-1])
                        finer = [x for x in (row.get("finer_grids") or {}).get(name, []) if x["start"] == s["start"]]
                        if not finer or not finer[0].get("values"):
                            count[m]["no finer"] += 1
                            continue
                        count[m]["short"] += finer[0]["grids"][-1] < 3200
                        count[m]["labels"] += len(finer[0].get("labels", []))
                        for n, v in zip(finer[0]["grids"], finer[0]["values"]):
                            if number(v) and n >= grids[-1]:
                                move[m] = max(move[m], rel(values[-1], v))
                                over[m] += rel(values[-1], v) > LIMIT
                    if len(accepted) == 2:
                        apart[m] = max(apart[m], rel(*accepted))
                        over[m] += rel(*accepted) > LIMIT
        for m in sorted(count):
            c = count[m]
            print(f"{run:8s} {m:5s} {c['rows']:5d} {c['starts']:7d} {c['no pair']:8d} {c['no finer']:9d} {c['short']:14d} "
                  f"{c['labels']:7d} {100 * apart[m]:14.1e} {100 * move[m]:12.3f}   {over[m]}")


if __name__ == "__main__":
    main()
