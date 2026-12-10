"""Result 81: the Kays-Moffat lag option (Cp_lag) leaves parallel flows and the ZPG march bit-identical."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma as SG  # noqa: E402

ON = dict(closure="principle", const={"Bp_adv": 20.59, "Cp_lag": 4000.0})


def test_parallel_bit_identical():
    s = np.linspace(0, 1, 301); y = 1 - np.cos(np.pi * s / 2)
    a = SG.parallel(y, 1 - y, 1 / 550.0, "symmetry", None, closure="principle")["U"]
    b = SG.parallel(y, 1 - y, 1 / 550.0, "symmetry", None, **ON)["U"]
    assert np.array_equal(a, b)


def test_zpg_march_bit_identical():
    y = 2000.0 * (np.linspace(0, 1, 201)) ** 2
    u0 = np.tanh(y / 300.0)
    a, _ = SG.march(y, u0, 2.0e4, "wall", 1.0, closure="principle", dx_frac=0.05)
    b, _ = SG.march(y, u0, 2.0e4, "wall", 1.0, **ON, dx_frac=0.05)
    assert [r["tw"] for r in a] == [r["tw"] for r in b]


def test_lag_differs_from_linear_in_adverse_gradient():
    y = 2000.0 * (np.linspace(0, 1, 201)) ** 2
    u0 = np.tanh(y / 300.0)
    ue = lambda x: 1.0 / (1.0 + 2e-6 * x) ** 0.5
    a, _ = SG.march(y, u0, 2.0e4, "wall", ue, closure="principle", const={"Bp_adv": 20.59}, dx_frac=0.05)
    b, _ = SG.march(y, u0, 2.0e4, "wall", ue, **ON, dx_frac=0.05)
    assert a[0]["tw"] == b[0]["tw"] and a[-1]["tw"] != b[-1]["tw"]
