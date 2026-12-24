"""Rough-wall option (src/turbmom/b1d_rough.py): smooth limit bit for bit, exact properties of the shift and the law.
No benchmark row is solved here."""
import math

import numpy as np
import pytest

from turbmom import b1d_rough as R
from turbmom import b1d_v1 as V

Y, U, B0 = R.canonical()
ONSET = math.exp(V.KAPPA * (R.BS - B0))


@pytest.mark.parametrize("rough, smooth, keys", [
    (dict(flow="rough_channel", Re_tau=700, ks=0.0), dict(flow="channel", Re_tau=700), {"Ub_plus": "Ub_plus"}),
    (dict(flow="rough_pipe", Re_b=6e4, ks=0.0), dict(flow="pipe", Re_b=6e4), {"lambda": "lambda"}),
    (dict(flow="rough_annulus", alpha=0.3, R_b=3e4, ks=(0, 0)), dict(flow="annulus", alpha=0.3, R_b=3e4),
     {"Cf_inner": "Cf_inner", "Cf_outer": "Cf_outer"})])
def test_smooth_wall_is_version_1(rough, smooth, keys):
    a, b = R.solve(rough, 800)[0], V.solve(smooth, 800)[0]
    for mine, theirs in keys.items():
        if rough["flow"] == "rough_annulus":           # another start for the root search, so equal to its tolerance
            assert a[mine] == pytest.approx(b[theirs], rel=1e-9)
        else:
            assert a[mine] == b[theirs]


def test_a_smooth_wall_region_is_version_1s_own_function():
    g = V.Grid(400, 0.1)
    args = (g, 1.0, lambda d: 1 - d, 1.0, 1 / 700)
    for mine, theirs in zip(R.region(*args, 0.0), V.region_shear(*args)):
        assert np.array_equal(mine, theirs)


def test_a_case_without_roughness_goes_to_version_1():
    case = dict(flow="couette", Re_c=7000, utau=0.05)
    assert R.solve(case, 400) == V.solve(case, 400)


def test_law_is_zero_below_onset_smooth_there_and_reaches_the_definition_of_ks():
    assert R.sand(0.0, B0) == R.sand(0.99 * ONSET, B0) == 0.0
    k = np.geomspace(0.5, 5000, 4001)
    f = np.array([R.sand(x, B0) for x in k])
    assert np.all(np.diff(f) >= 0) and np.all(f >= 0)
    slope = lambda x, side: (R.sand(x * (1 + side * 1e-6), B0) - R.sand(x, B0)) / (side * 1e-6)
    assert abs(slope(ONSET, 1)) < 1e-4
    assert slope(R.K_ROUGH, 1) == pytest.approx(slope(R.K_ROUGH, -1), abs=1e-4)
    assert R.sand(500.0, B0) == pytest.approx(math.log(500.0) / V.KAPPA + B0 - R.BS, abs=1e-12)


@pytest.mark.parametrize("k_plus", [10.0, 60.0, 400.0])
def test_shift_identity_and_roughness_length(k_plus):
    """constant stress: the intercept drops by exactly Delta U+ (E-shift)."""
    d = R.shift(k_plus, R.sand)
    x = np.linspace(0.0, math.log1p(1e7), 200001)
    y = np.expm1(x)
    f = V.shear(1.0, 1.0, V.length(y + d, y + d, 1.0) ** 2) * (1 + y)
    drop = np.interp(1e7, Y, U) - np.trapezoid(f, x)
    assert drop == pytest.approx(R.sand(k_plus, B0), abs=2e-4)


def test_shift_tends_to_the_roughness_length():
    assert R.shift(1e6) / 1e6 == pytest.approx(math.exp(-V.KAPPA * R.BS), rel=2e-3)


def test_grid_convergence_and_flow_symmetry():
    a = R.solve(dict(flow="two_walls", Re_star=2000, ks=(0.05, 0.0), row_flow="rough_wall"), 1600)[0]
    b = R.solve(dict(flow="two_walls", Re_star=2000, ks=(0.0, 0.05), row_flow="rough_wall"), 1600)[0]
    assert a["tau_ratio"] * b["tau_ratio"] == pytest.approx(1.0, rel=1e-6)
    c = R.solve(dict(flow="two_walls", Re_star=2000, ks=(0.05, 0.0), row_flow="rough_wall"), 3200)[0]
    assert a["Ub"] == pytest.approx(c["Ub"], rel=5e-5)


def test_default_law_is_the_definition_of_ks():
    assert R.fully_rough(400.0, B0) == pytest.approx(R.sand(400.0, B0), abs=1e-12)
    case = dict(flow="rough_pipe", Re_b=3e6, ks=0.03, row_flow="rough_wall")
    assert R.solve(case, 800) == R.solve(case, 800, law=R.fully_rough)


@pytest.mark.parametrize("ks", [0.01, 0.3])
@pytest.mark.parametrize("flag", [{}, {"row_flow": "rough_wall_transitional"}])
def test_a_rough_wall_not_declared_fully_rough_is_refused(ks, flag):
    with pytest.raises(R.NoForm):
        R.solve(dict(flow="rough_channel", Re_tau=500, ks=ks, **flag), 400)
    with pytest.raises(R.NoForm):
        R.roughness_function(dict(flow="rough_channel", Re_tau=500, ks=ks, **flag), 400)


@pytest.mark.parametrize("k_plus", [100.0, 1000.0])
def test_origin_form_has_the_log_law_from_the_zero_plane(k_plus):
    """constant stress: U_r = U0(y) - U0(delta) above delta, so the input is lost nowhere (D90 revision 2)."""
    top = 1e5
    g = V.Grid(6400, 60.0 / top)
    d, S, _, span = R.layer(g, top, lambda y: np.ones_like(y), 1.0, 1.0, k_plus)
    assert d[0] == pytest.approx(R.shift(k_plus)) and span == pytest.approx(top - d[0])
    y = np.array([0.01, 0.1, 1.0]) * top
    lost = np.interp(y, Y, U) - np.interp(y, d, g.cumulative(S, span))
    assert lost == pytest.approx(np.full(3, R.fully_rough(k_plus, B0)), abs=2e-3)


def test_zero_shift_gives_the_smooth_nodes_through_the_same_formula():
    """a wall with k_s > 0 whose law gives delta = 0 goes through the rough branch and still is version 1, bit for bit."""
    g = V.Grid(400, 0.1)
    args = (g, 1.0, lambda d: 1 - d, 1.0, 1 / 700)
    *mine, span = R.layer(*args, 1e-3, law=lambda k, B: 0.0)
    assert span == 1.0
    for a, b in zip(mine, V.region_shear(*args)):
        assert np.array_equal(a, b)


def test_origin_form_in_a_channel_is_the_smooth_profile_less_a_constant():
    case = dict(flow="rough_channel", Re_tau=800, ks=0.15, row_flow="rough_wall")
    d = [R.solve(dict(case, ks=0.0), 6400)[0][q] - R.solve(case, 6400)[0][q] for q in ("Uc_plus", "Uband_plus")]
    assert d[0] == pytest.approx(d[1], abs=2e-5)


@pytest.mark.parametrize("flow", [None, "rough_wall", "rough_wall_transitional"])
def test_another_law_is_refused_on_every_benchmark_row_class(flow):
    case = dict(flow="rough_channel", Re_tau=500, ks=0.03, row_flow=flow)
    with pytest.raises(R.NoForm):
        R.solve(case, 400, law=R.sand)
    with pytest.raises(R.NoForm):
        R.roughness_function(case, 400, law=lambda k, B: 1.0)
