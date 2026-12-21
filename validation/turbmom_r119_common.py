"""Result 119 shared helpers (frozen reservation reports/turbmom_results/R119.md at 8df5bbc; GATE FROZEN WITH LIMITS,
reports/turbmom_ops/judge/R119_gate.md).  The textbook column: c1's call in each R118 script with c1's model spec
replaced by TB.  Helper module: no log of its own."""
import json

from turbmom_r118_common import ROOT, two_level  # noqa: F401  (R118's frozen row rule, imported)

TB = dict(path="sigma", closure="principle", ladder=dict(rule="textbook"))   # validation/turbmom_ladder.py's spec
NAME = "textbook"


def save(stem, rows):
    """JSON companion read by turbmom_r119_summary.py."""
    (ROOT / "validation" / f"{stem}.json").write_text(json.dumps(rows, indent=1, sort_keys=True) + "\n")
