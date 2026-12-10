"""Shared helpers for the Result 93 scripts (not a validation script itself). Rule: reports/turbmom_results/R93.md.
Variants: D7 (L_eps = 2 L, Result 87/89 code path) and D23 (eps_cap = 1: 1/L_eps^2 = 1/(2.86 y)^2 + 1/W^2)."""
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
import turbmom_r89_common as R89  # noqa: E402
from turbmom import klwidth as K, data as DT  # noqa: E402

GRIDS = (800, 1600)
VARIANTS = (("D7", None), ("D23", 1.0))
conv, Log, fcap, solved = R89.conv, R89.Log, R89.fcap, R89.solved
CHANNELS = ("channel180", "channel550", "channel934", "channel2000", "channel4179")
_TAB = {}


def channel_errors(eps_cap, n):
    """the rule's channel bulk-velocity error %, klwidth to-wall y*, friction mode (as the committed D7 table)."""
    prof = DT.by_name(DT.load_all())
    return [(prof[c].Re_tau, 100 * (K.solve("channel", prof[c].Re_tau, "tau", n=n, form="d7", nexp=2.0, eps_cap=eps_cap)["Ub_plus"]
                                    / float(prof[c].bulk()) - 1)) for c in CHANNELS]


def E_ch(re_tau, var, table="own"):
    """var 'D7': R89's committed table. var 'D23': table 'own' -> D23's own channel errors (grid 1600, computed as the D7
    table was); table 'D7' -> reading B, D7's committed table."""
    if var == "D7" or table == "D7":
        return R89.E_ch(re_tau)
    if "D23" not in _TAB:
        e = channel_errors(1.0, 1600)
        _TAB["D23"] = (np.log([r for r, _ in e]), [round(v, 2) for _, v in e])
    x, y = _TAB["D23"]
    return float(np.interp(np.log(re_tau), x, y))


class Rows:
    """per-row record for the verdict: name, variant, pass (primary E_ch), pass (reading B), deviations from the gate
    centre (primary), raw errors; quantities gated in % only."""
    def __init__(self, path):
        self.path, self.rows = Path(path).with_suffix(".json"), []

    def add(self, family, name, var, ok, okB, dev, devB, raw):
        self.rows.append(dict(family=family, name=name, var=var, ok=bool(ok), okB=bool(okB),
                              dev=[round(float(x), 4) for x in dev], devB=[round(float(x), 4) for x in devB],
                              raw=[round(float(x), 4) for x in raw]))

    def save(self):
        self.path.write_text(json.dumps(self.rows, indent=0) + "\n")
