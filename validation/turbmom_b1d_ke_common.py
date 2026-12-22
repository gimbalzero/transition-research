"""Shared by the Launder-Sharma checks: paths, the verification cases (none is a row) and the source tag."""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]

CASES = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]
WALL = [n for n in CASES if not n.startswith("rough")]      # rough walls: the model cannot run (baseline_ke.md 6)
FROZEN = json.loads((ROOT / "reports/turbmom_ops/b1d/frozen_inputs.json").read_text())


def not_a_row(case):
    """refuse a case with the inputs of a frozen row (read from frozen_inputs.json, never a target)."""
    same = lambda a, b: all(k in a and a[k] == v for k, v in b.items() if k != "note")
    if any(f["flow"] == case["flow"] and same(case, f["inputs"]) for f in FROZEN["wall"]):
        raise SystemExit(f"refused: {case} is a frozen row")


def tag(*files):
    files = ["src/turbmom/b1d.py", "src/turbmom/b1d_ke.py", *files]
    return " [solver " + "; ".join(f"{f} sha256:{hashlib.sha256((ROOT / f).read_bytes()).hexdigest()[:16]}"
                                   for f in files) + "]"
