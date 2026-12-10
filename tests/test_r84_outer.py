"""Result 84: the edge-fall-off outer option (outer84) is off by default and leaves parallel flows bit-identical."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import sigma as SG  # noqa: E402

NW = {"Bp_adv": 20.59, "Cp_lag": 4000.0}


def test_parallel_bit_identical():
    s = np.linspace(0, 1, 301); y = 1 - np.cos(np.pi * s / 2)
    a = SG.parallel(y, 1 - y, 1 / 550.0, "symmetry", None, closure="principle")["U"]
    for mode in ("a", "b", "c", "esc", "cs"):
        b = SG.parallel(y, 1 - y, 1 / 550.0, "symmetry", None, closure="principle",
                        const=dict(NW, outer84=mode, lam84=0.07))["U"]
        assert np.array_equal(a, b)


def test_default_unchanged_and_option_acts_in_bl():
    y = 2000.0 * (np.linspace(0, 1, 201)) ** 2
    u0 = np.tanh(y / 300.0)
    a, _ = SG.march(y, u0, 2.0e4, "wall", 1.0, closure="principle", const=dict(NW), dx_frac=0.05)
    c, _ = SG.march(y, u0, 2.0e4, "wall", 1.0, closure="principle", const=dict(NW, outer84="a", lam84=0.03),
                    dx_frac=0.05)
    # "b" with a huge plateau never limits: identical to the principle (the cap is H(y, Y - y) = y (1 - y/Y))
    b, _ = SG.march(y, u0, 2.0e4, "wall", 1.0, closure="principle", const=dict(NW, outer84="b", lam84=1e6),
                    dx_frac=0.05)
    assert np.allclose([r["tw"] for r in a], [r["tw"] for r in b], rtol=1e-10, atol=0)
    assert a[-1]["tw"] != c[-1]["tw"]
