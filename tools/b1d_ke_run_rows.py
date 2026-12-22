#!/usr/bin/env python3
"""tools/b1d_run_rows.py for the further yardstick "ke" (Launder-Sharma; reports/turbmom_ops/b1d/baseline_ke.md).

    python tools/b1d_ke_run_rows.py plan --wall-root .
    python tools/b1d_ke_run_rows.py start --model ke --out DIR --free-root R2 --run-rows

The frozen runner is reused unchanged: same parts, permission of the launch, run list, records and resume.  This adds the
model name "ke", loads its solver beside the frozen ones, hashes the added files into every record, and records the rough
wall rows (F5) as "cannot run" without solving.  R2 is a checkout that holds src/turbmom/b1d_free.py.
The frozen adapter and publisher know the three reference models only: these records are read by the scorer's own format
but are not yet published by any script.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_run_rows as R  # noqa: E402

MODEL = "ke"
NO_FORM = "no defined form"
_load, _wall_part = R.load, R.wall_part


def load(root, module):
    mod = _load(root, module)
    if module == "b1d":
        _load(root, "b1d_ke")
    elif module == "b1d_free" and "turbmom.b1d_ke_free" not in sys.modules:
        spec = importlib.util.spec_from_file_location("turbmom.b1d_ke_free", ROOT / "src/turbmom/b1d_ke_free.py")
        ke = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = ke
        spec.loader.exec_module(ke)
    return mod


def rough_record(rows, group):
    """the records of rows the model has no defined form for (baseline_ke.md section 6)."""
    cannot = lambda: {"starts": [dict(start=k, iteration_converged=False, cannot_run=NO_FORM) for k in (1, 2)]}
    return {rid: dict(R.row_header(rows[rid]), solves={name: cannot() for name in R.S.solve_names(rows[rid])},
                      failed_checks=[]) for rid in group}


def wall_part(root, model, index, rows, saved=None):
    rows_map = load(root, "b1d_rows_map")
    _, group = [c for path in R.S.ROW_FILES for c in rows_map.cases(path)][index]
    ids = [r["row_id"] for r in group]
    if model == MODEL and rows[ids[0]]["family"] == "F5":
        return rough_record(rows, ids)
    return _wall_part(root, model, index, rows, saved=saved)


R.load, R.wall_part = load, wall_part
R.MODELS = (*R.MODELS, MODEL)
R.SOURCES = dict(R.SOURCES, wall=(*R.SOURCES["wall"], "src/turbmom/b1d_ke.py"))
R.TOOLS = (*R.TOOLS, "tools/b1d_ke_run_rows.py", "src/turbmom/b1d_ke_free.py")
R.__file__ = str(Path(__file__).resolve())                    # the processes it launches run this file

if __name__ == "__main__":
    sys.exit(R.main())
