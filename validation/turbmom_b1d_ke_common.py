"""Shared by the Launder-Sharma checks: paths, the verification cases (none is a row) and the source tag."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
import b1d_score as score  # noqa: E402
from turbmom import b1d_rows_map  # noqa: E402

CASES = {}
for name in ("solver_cases.json", "solver_cases_ke.json"):
    CASES.update(json.loads((ROOT / "reports/turbmom_ops/b1d" / name).read_text())["cases"])
WALL = [n for n in CASES if not n.startswith("rough")]      # rough walls: the model cannot run (baseline_ke.md 6)


def not_a_row(case):
    """refuse a case whose inputs are all within 2 % of those of one frozen row.  The rows are turned into solver inputs by the frozen row
    map, so names match; only inputs are compared, never a target."""
    rows_map = b1d_rows_map
    given = {k: v for k, v in case.items() if k not in ("utau", "delta")}
    for path in score.ROW_FILES:
        for row_case, _ in rows_map.cases(path):
            if all(k in row_case and (row_case[k] == v or (k != "flow" and abs(row_case[k] - v) <= 0.02 * abs(row_case[k])))
                   for k, v in given.items()):
                raise SystemExit(f"refused: {case} is a frozen row")


def tag(*files):
    files = ["src/turbmom/b1d.py", "src/turbmom/b1d_ke.py", *files]
    return " [solver " + "; ".join(f"{f} sha256:{hashlib.sha256((ROOT / f).read_bytes()).hexdigest()[:16]}"
                                   for f in files) + "]"
