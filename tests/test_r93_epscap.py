"""Result 93 (D23): dissipation length 1/L_eps^2 = 1/(2.86 y)^2 + 1/W^2 as an option (eps_cap = 1).
Defaults must stay D7 bit-identical; with eps_cap the core dissipation length is W (half of D7's 2W)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import klwidth as K, cpflow as CP  # noqa: E402


def test_klwidth_default_bit_identical():
    a = K.solve("annulus", 2500.0, "bulk", n=300, ri=0.2, form="d7", nexp=2.0)
    b = K.solve("annulus", 2500.0, "bulk", n=300, ri=0.2, form="d7", nexp=2.0, eps_cap=None)
    assert np.array_equal(a["U"], b["U"]) and np.array_equal(a["k"], b["k"])


def test_cpflow_default_bit_identical():
    a = CP.solve(550.0, mode="G", U0=0, U2=1.0, G=0.3, cap="W", n=300, ret=550.0)
    b = CP.solve(550.0, mode="G", U0=0, U2=1.0, G=0.3, cap="W", n=300, ret=550.0, eps_cap=None)
    assert np.array_equal(a["U"], b["U"]) and np.array_equal(a["k"], b["k"])


def test_cpflow_equals_klwidth_channel_with_eps_cap():
    a = K.solve("channel", 2000.0, "tau", n=400, form="d7", nexp=2.0, eps_cap=1.0)
    b = CP.solve(2000.0, mode="G", U0=0, U2=0, G=1.0, cap="W", n=400, ret=2000.0, eps_cap=1.0)
    assert abs(b["Ub"][0] / a["Ub_plus"] - 1) < 1e-6


def test_eps_cap_raises_channel_bulk_velocity():
    # shorter core dissipation length -> less k -> less mixing -> higher bulk velocity at fixed wall stress (D23 anchor)
    a = K.solve("channel", 2000.0, "tau", n=400, form="d7", nexp=2.0)
    b = K.solve("channel", 2000.0, "tau", n=400, form="d7", nexp=2.0, eps_cap=1.0)
    assert 0.005 < b["Ub_plus"] / a["Ub_plus"] - 1 < 0.03


def test_eps_cap_d5_rejected():
    try:
        K.solve("channel", 550.0, "tau", n=200, form="d5", eps_cap=1.0)
    except ValueError:
        return
    raise AssertionError("eps_cap must be rejected for form d5")


def test_r94_wfac_default_bit_identical_and_scales_cap():
    a = K.solve("channel", 2000.0, "tau", n=400, form="d7", nexp=2.0, eps_cap=1.0)
    b = K.solve("channel", 2000.0, "tau", n=400, form="d7", nexp=2.0, eps_cap=1.0, wfac=1.0)
    assert np.array_equal(a["U"], b["U"]) and np.array_equal(a["k"], b["k"])
    c = K.solve("channel", 2000.0, "tau", n=400, form="d7", nexp=2.0, eps_cap=1.0, wfac=0.85)
    assert abs(c["W"][0] - 0.85 * a["W"][0]) < 1e-3 and c["Ub_plus"] > a["Ub_plus"]   # shorter cap -> faster
