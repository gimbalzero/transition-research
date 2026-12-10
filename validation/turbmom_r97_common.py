"""Shared pieces of the Result 97 scripts (not a validation script itself): candidate K2's constants and helpers.
Rule and recipes: reports/turbmom_results/R97.md (frozen rule; Part A / Part B recipes committed before any solve)."""
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np

C0 = 0.1374                          # the unchanged wall/D7 constant
PHI_INF, XI_H = 0.5, 0.175           # K2's wall-normal share Phi = Phi_inf / (1 + xi_h Lambda / y)
C1 = 1.5 * PHI_INF * C0              # K2 without a wall: nu_t = 0.75 C sqrt(k) Lambda -> 0.10305
CD1, KAP, SK, CN = 0.8371, 0.401, 1.0, 0.37
LAM_EDGE = 2 ** -0.5                 # lambda where stress and turbulence end together at a free edge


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
