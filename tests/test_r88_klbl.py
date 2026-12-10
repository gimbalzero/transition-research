"""Result 88: the k-L boundary-layer march (src/turbmom/klbl.py). New module, no existing default changed."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import bl, klbl


def _state(n=200):
    y = bl.make_grid(n=n)
    d = 3000.0
    u = np.minimum((y / d) ** (1 / 7), 1.0)
    k = 1e-3 * np.clip(1 - y / (1.2 * d), 0, None) + 1e-10
    return y, u, k


def test_constants_d7():
    c = klbl.consts()
    assert abs(c["CK"] - np.sqrt(2 / (0.1374 * 0.8371))) < 1e-12
    assert abs(c["LW"] - 1.4292) < 1e-3
    # far from the wall the length tends to W, near the wall to 1.43 y
    assert abs(klbl.length(np.array([1e9]), 10.0, c)[0] - 10.0) < 1e-6
    assert abs(klbl.length(np.array([1e-3]), 10.0, c)[0] / (c["LW"] * 1e-3) - 1) < 1e-6


def test_bound_off_is_bit_identical_to_huge_bound():
    y, u, k = _state()
    r0 = klbl.march(u, k, y, None, x_end=2.0e4, dx_frac=0.05)
    r1 = klbl.march(u, k, y, None, x_end=2.0e4, dx_frac=0.05, a1=1e30)
    assert np.array_equal(r0["cf"], r1["cf"]) and np.array_equal(r0["final"]["u"], r1["final"]["u"])
    assert np.all(np.isfinite(r0["cf"])) and np.all(r0["cf"] > 0)


def test_width_of_linear_stress():
    y = np.linspace(0, 1, 2001)
    u = y - 0.5 * y**2                       # stress 1 - y (nu_t = 0): W = 1/2
    assert abs(klbl.width(y, u, np.zeros_like(y)) - 0.5) < 1e-3


def test_r94_wall_option_default_bit_identical():
    """Result 94: wall='patch' (default) is the Result 88 code path, bit for bit."""
    y, u, k = _state()
    for const in (None, dict(eps_cap=1.0)):
        r0 = klbl.march(u, k, y, None, x_end=2.0e4, dx_frac=0.05, const=const)
        r1 = klbl.march(u, k, y, None, x_end=2.0e4, dx_frac=0.05, const=const, wall="patch")
        assert np.array_equal(r0["cf"], r1["cf"]) and np.array_equal(r0["final"]["k"], r1["final"]["k"])


def test_r94_developed_limit_equals_klwidth_channel():
    """Treatment (W) in klbl, fully developed channel limit, against klwidth form d7 (to-wall, y* damping)."""
    from turbmom import klwidth as K
    with np.errstate(all="ignore"):
        for ec in (None, 1.0):
            a = K.solve("channel", 550.0, "tau", n=1600, form="d7", nexp=2.0, eps_cap=ec)["Ub_plus"]
            b = klbl.developed(550.0, n=800, const=dict(eps_cap=ec))["Ub_plus"]
            assert abs(b / a - 1) < 2e-4


def test_r94_wall_option_marches():
    y, u, k = _state()
    with np.errstate(all="ignore"):
        r = klbl.march(u, k, y, None, x_end=2.0e4, dx_frac=0.05, wall="klwidth")
    assert np.all(np.isfinite(r["cf"])) and np.all(r["cf"] > 0)
    assert r["final"]["k"][0] < 1e-9                     # k = 0 at the wall (no k+ tau patch)
