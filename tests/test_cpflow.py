"""Result 89: the Couette-Poiseuille solver reduces to the D7 k-L channel (klwidth form 'd7') and the two caps agree
wherever the stress of a region falls to zero."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import numpy as np
from turbmom import cpflow as CP, klwidth as K


def test_channel_matches_klwidth():
    a = K.solve("channel", 550, mode="tau", n=400, nexp=2.0, form="d7")["Ub_plus"]
    for cap in ("W", "ls"):
        b = CP.solve(550, mode="G", U0=0, U2=0, G=1.0, cap=cap, n=400, ret=550)["Ub"][0]
        assert abs(b - a) < 1e-10


def test_caps_equal_with_zero_stress_and_split():
    for T1, G in ((1.0, 0.5), (1.0, 0.7), (0.3, 0.4)):
        sa, a1, a2 = CP.caps(T1, G, "ls"); sb, b1, b2 = CP.caps(T1, G, "W")
        assert np.isclose(sa, min(T1 / G, 2.0)) and np.isclose(a1, b1, rtol=1e-6)
        if sa < 2:
            assert np.isclose(a2, b2, rtol=1e-6)
    s, c1, c2 = CP.caps(1.0, 0.0, "ls")                   # pure Couette: mid-gap, no cap
    assert s == 1.0 and np.isinf(c1) and np.isinf(c2)
    assert np.allclose(CP.caps(1.0, 0.0, "W")[1:], (1.0, 1.0))
