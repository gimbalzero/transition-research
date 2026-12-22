"""Damping options for version 2 (src/turbmom/eddy_damping.py).  No benchmark row is solved here."""
import numpy as np

from turbmom import b1d_v1 as V
from turbmom import eddy_damping as E

D = np.linspace(0.0, 1.0, 4001)


def test_option_off_is_version_1_bit_for_bit():
    for that, ratio in ((1 - D, 1.0), (1 - D, 1 - D), (1 + 2 * D, 1 + D)):
        assert np.array_equal(E.length(D, 150 * D, that, ratio), V.length(D, 150 * D, that, ratio))


def test_off_solve_is_the_version_1_channel():
    assert E.linear_stress(150.0, 400)[3] == V._channel(dict(Re_tau=150.0), 400, 1, 1e-9, None)[0]["Ub_plus"]


def test_constant_stress_is_unchanged():
    one = np.ones_like(D)
    for form in ("eddy", "driver"):
        assert np.allclose(E.length(D, 150 * D, one, 1.0, form), V.length(D, 150 * D, one), rtol=1e-13)


def test_driver_leaves_the_length_above_its_height():
    ye = E.driver_height(D, 150 * D, 1 - D)
    assert abs(150 * ye * np.sqrt(1 - ye) - V.A) < 1e-3
    above = D > ye
    assert np.allclose(E.length(D, 150 * D, 1 - D, 1.0, "driver")[above], V.length(D, 150 * D, 1 - D)[above], rtol=1e-12)


def test_driver_height_is_continuous_at_onset():
    onset = 1.5 * np.sqrt(3) * V.A
    low, high = (E.driver_height(D, R * D, 1 - D) for R in (0.9999 * onset, 1.0001 * onset))
    assert abs(low - 2 / 3) < 1e-3 and abs(high - 2 / 3) < 0.02


def test_wall_law():
    d = np.array([1e-4, 2e-4])
    y = np.r_[0.0, d, np.linspace(0.001, 1, 2000)]
    l = E.length(y, 150 * y, 1 - y, 1.0, "driver")
    assert abs(l[2] / l[1] - 4) < 0.01


def test_rule_changes_the_solvers_and_puts_everything_back():
    kept = V.length, V.A
    case = dict(flow="annulus_axial", alpha=0.3, R_b=20000.0)
    before = V._annular(case, 400, 1, 1e-8, None, 0.06)[0]
    with E.rule(False):
        same = V._annular(case, 400, 1, 1e-8, None, 0.06)[0]
    with E.rule("driver"):
        moved = V._annular(case, 400, 1, 1e-8, None, 0.06)[0]
        channel = V._channel(dict(Re_tau=150.0), 400, 1, 1e-9, None)[0]["Ub_plus"]
    assert (V.length, V.A, E.EDGE) == (*kept, 1.0)
    assert same == before
    assert all(moved[k] < before[k] for k in before)
    assert channel == E.linear_stress(150.0, 400, eddy="driver")[3]
