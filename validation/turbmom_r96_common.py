"""Shared pieces of the Result 96 scripts (not a validation script itself): candidate K1's constants and the
row helpers. Rule and recipes: reports/turbmom_results/R96.md (implementation note, committed before any solve)."""
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np

C1 = 0.9 * 0.1374                    # K1: C fixed by the unforced temporal plane wake (D17b/D19)
CD1, KAP, SK, CN = 0.8371, 0.401, 1.0, 0.37
LAM_EDGE = 2 ** -0.5                 # lambda where stress and turbulence end together at a free edge
K1 = dict(C=C1, CD=CD1)              # klwidth / cpflow const option
KPLUS = float(np.sqrt(2.0 / (C1 * CD1)))
A_LOG = float(KAP / (C1 * np.sqrt(KPLUS)))
CHANNELS = ("channel180", "channel550", "channel934", "channel2000", "channel4179")
GRIDS = (800, 1600)


def conv(a, b):
    return abs(a / b - 1) < 0.02


class Log:
    def __init__(self, path):
        self.path, self.lines = Path(path).with_suffix(".log"), []

    def __call__(self, s=""):
        self.lines.append(s); print(s, flush=True)

    def save(self):
        self.path.write_text("\n".join(self.lines) + "\n")


def save_json(path, obj):
    Path(path).with_suffix(".json").write_text(json.dumps(obj, indent=1, sort_keys=True) + "\n")


def load_json(name):
    return json.loads((ROOT / "validation" / name).with_suffix(".json").read_text())


def k1_channel_table(n=1600):
    """K1's channel bulk-velocity error % at the five DNS channels (klwidth, friction mode, eps_cap 1): its own E_ch."""
    from turbmom import klwidth as K, data as DT
    prof = DT.by_name(DT.load_all())
    return [(float(prof[c].Re_tau), 100 * (K.solve("channel", prof[c].Re_tau, "tau", n=n, form="d7", nexp=2.0, eps_cap=1.0,
                                                   const=K1)["Ub_plus"] / float(prof[c].bulk()) - 1)) for c in CHANNELS]


_ECH = {}


def E_ch(re_tau, table="own"):
    """table 'own': K1's channel errors (from validation/turbmom_r96_ducts.json, grid 1600, rounded to 0.01 as the
    committed D7 table); table 'D7': R89's committed D7 table (reading B)."""
    if table == "D7":
        import turbmom_r89_common as R89
        return R89.E_ch(re_tau)
    if "own" not in _ECH:
        t = load_json("turbmom_r96_ducts")["E_ch_K1"]
        _ECH["own"] = (np.log([r for r, _ in t]), [round(v, 2) for _, v in t])
    x, y = _ECH["own"]
    return float(np.interp(np.log(re_tau), x, y))
