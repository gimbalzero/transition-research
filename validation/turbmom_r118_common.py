"""Result 118 shared helpers (frozen reservation reports/turbmom_results/R118.md, Amendment 1; GATE FROZEN WITH LIMITS,
reports/turbmom_ops/judge/R118_gate_rev1.md).  Helper module: no log of its own."""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard as SC  # noqa: E402

MP = SC.MODELS["principle"]
COLS = ("c1", "kw", "sa")
NAME = {"c1": "principle-c1", "kw": "k-w 2006", "sa": "S-A"}


def two_level(qb, qf, conv_b, conv_f, lo, hi):
    """Frozen row rule (R118 §4): converged at both levels, |qf/qb - 1| <= 2%, qf in [lo, hi]."""
    if qb is None or qf is None or not np.isfinite(qb) or not np.isfinite(qf):
        return dict(status="FAIL(solver)", ok=False, agree=None)
    agree = abs(qf / qb - 1.0)
    if not (conv_b and conv_f):
        st = "FAIL(not converged)"
    elif agree > 0.02:
        st = "FAIL(levels differ)"
    elif lo <= qf <= hi:
        st = "PASS"
    else:
        st = "FAIL(band)"
    return dict(status=st, ok=st == "PASS", agree=float(agree))


def save(stem, rows):
    """JSON companion read by turbmom_r118_summary.py."""
    (ROOT / "validation" / f"{stem}.json").write_text(json.dumps(rows, indent=1, sort_keys=True) + "\n")
