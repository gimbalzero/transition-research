"""The imported-stress rule reduces to the local principle wherever the neighbour is a mirror image."""
import numpy as np

from turbmom import nonlocal_stress as NL
from turbmom import principle, rans1d


def _channel(C):
    h = rans1d.grid(550.0)
    y = np.concatenate([h, 1100.0 - h[::-1][1:]])
    return y, NL.two_wall(y, 1 - y / 550.0, 1.0, C)


def test_channel_excess_vanishes():
    _, r = _channel(2.578)
    assert np.max(np.abs(r["ex"])) < 1e-10


def test_zero_C_is_the_principle():
    y, r = _channel(0.0)
    half = y <= 550.0
    l_ref = principle.length(y[half], 1 - y[half] / 550.0)
    assert np.allclose(r["l"][half], l_ref, rtol=1e-12, atol=1e-12)


def test_asymmetric_neighbour_imports():
    # stress region of width 1 next to one of width 4 with a steeper stress: the small side gains
    y = np.linspace(0, 5, 2001)
    tau = np.where(y <= 1, 1 - y, -(y - 1) / 4 * 3)
    r = NL.two_wall(y, tau, 1e-3, 2.578, split=400)
    assert r["ex"][350:400].mean() > 0
