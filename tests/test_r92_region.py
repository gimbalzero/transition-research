"""Result 92: the region length L_o^2 = 1/2 sum T_i^2 (D20) as an option. Two equal layers (channel, pipe) must give
Result 87's D7-form numbers to 0.01 point; defaults unchanged; one-layer flows give T/sqrt(2)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import klwidth as K, cpflow as CP  # noqa: E402


def test_channel_pipe_region_equals_r87_d7():
    for geom, Re in (("channel", 180.0), ("channel", 2000.0), ("pipe", 496.0), ("pipe", 6008.0)):
        a = K.solve(geom, Re, "tau", n=400, form="d7", nexp=2.0)
        b = K.solve(geom, Re, "tau", n=400, form="d7", nexp=2.0, wmode="region")
        assert abs(b["Ub_plus"] / a["Ub_plus"] - 1) < 1e-4, (geom, Re)
        T = b["T"]
        assert abs(T[0] / T[1] - 1) < 1e-6


def test_annulus_region_one_length():
    o = K.solve("annulus", 2500.0, "bulk", n=400, ri=0.05, form="d7", nexp=2.0, wmode="region")
    T1, T2 = o["T"]
    assert T1 < T2
    assert abs(o["W"][0] - o["W"][1]) == 0.0
    assert abs(o["W"][0] - np.sqrt(0.5 * (T1**2 + T2**2))) < 1e-12


def test_klwidth_default_unchanged():
    a = K.solve("annulus", 2500.0, "bulk", n=300, ri=0.2, form="d7", nexp=2.0)
    b = K.solve("annulus", 2500.0, "bulk", n=300, ri=0.2, form="d7", nexp=2.0, wmode="r87", ynear=False)
    assert np.array_equal(a["U"], b["U"])


def test_cpflow_region():
    a = CP.solve(550.0, mode="G", U0=0, U2=0, G=1.0, cap="W", n=400, ret=550.0)
    b = CP.solve(550.0, mode="G", U0=0, U2=0, G=1.0, cap="region", n=400, ret=550.0)
    assert abs(b["Ub"][0] / a["Ub"][0] - 1) < 1e-6
    # pure Couette: one layer, T = 2, L_o = sqrt(2); zero stress at a wall: one layer, T = 1, L_o = 1/sqrt(2)
    assert abs(CP.region_length(1.0, 0.0)[0] - np.sqrt(2.0)) < 1e-12
    assert abs(CP.region_length(1.0, 0.5)[0] - 1 / np.sqrt(2.0)) < 1e-12
    # interior zero at s0 = 0.5: layers 0.25 and 0.75
    assert abs(CP.region_length(1.0, 2.0)[0] - np.sqrt(0.5 * (0.25**2 + 0.75**2))) < 1e-6
    # non-collinear vector stress: one layer
    assert len(CP.region_length([1.0, 0.3], [1.0, 0.0])[1]) == 1
