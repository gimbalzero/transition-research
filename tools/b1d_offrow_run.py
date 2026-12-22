#!/usr/bin/env python3
"""Try the runner's real commands off the rows: in a temporary copy of the checkout whose row files are replaced by
reports/turbmom_ops/b1d/offrow_rows.json.  It stops at the first error, and before any solve command it checks that no
row of the copy has the inputs of a frozen row.

    python tools/b1d_offrow_run.py DIR          # a new directory: DIR/checkout (the copy) and DIR/run (the run)
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
B1D = Path("reports") / "turbmom_ops" / "b1d"


def copy_of(root, where):
    """a clone of `root` with the off-row rows in place of the frozen ones."""
    subprocess.run(["git", "clone", "-q", str(root), str(where)], check=True)
    rows = json.loads((where / B1D / "offrow_rows.json").read_text(encoding="utf-8"))
    (where / B1D / "rows.json").write_text(json.dumps(rows), encoding="utf-8")
    other = json.loads((where / B1D / "rows_f7_f5t.json").read_text(encoding="utf-8"))
    (where / B1D / "rows_f7_f5t.json").write_text(json.dumps(dict(other, rows=[])), encoding="utf-8")
    return where


def check_off_row(where):
    """raise unless every row of the copy is off the rows; returns their ids."""
    code = ("import sys; sys.path.insert(0, 'tools'); import b1d_run_rows as R, b1d_score as S\n"
            "rows = S.load_rows(); bad = [i for i, r in rows.items() if R.is_frozen(i, r)]\n"
            "sys.exit('frozen rows in the copy: ' + ', '.join(bad)) if bad or not rows else print(' '.join(rows))")
    return subprocess.run([sys.executable, "-c", code], cwd=where, check=True, capture_output=True,
                          text=True).stdout.split()


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        raise SystemExit(__doc__)
    base = Path(args[0]).resolve()
    base.mkdir(parents=True)                                   # refused if it exists
    where = copy_of(ROOT, base / "checkout")
    print("off-row rows:", ", ".join(check_off_row(where)), flush=True)
    (base / "runs.jsonl").touch()
    subprocess.run([sys.executable, "tools/b1d_run_rows.py", "start", "--model", "sa", "kw", "--wall-only", "--out",
                    str(base / "run"), "--wall-root", ".", "--ledger", str(base / "runs.jsonl"), "--run-rows"],
                   cwd=where, check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
