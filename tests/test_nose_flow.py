"""Tests for hyptran.nose_flow (module A: blunt-cone Navier-Stokes mean flow).

Fast checks on small grids (geometry, conservation, Jacobian, mapping derivatives) plus
checks on the cached solutions in validation/ when they are present.
"""
from pathlib import Path

import numpy as np
import pytest

from hyptran import nose_flow as nf
from hyptran.taylor_maccoll import cone_edge

ROOT = Path(__file__).resolve().parents[1]
CASES = {0.5: ROOT / "validation" / "nose_flow_Rn0.5.npz",
         0.05: ROOT / "validation" / "nose_flow_Rn0.05.npz"}
M1, P1, T1, TW = 8.08, 448.8, 43.9, 298.0


def small_solver(Rn=0.5, NJ=24):
    geom = nf.SphereCone(Rn)
    setup = nf.CaseSetup(Rn, s_max=8 * Rn + 2, NJ=NJ, ds0_over_Rn=0.1, growth=0.2, ds_max=1.0)
    s = setup.s_nodes()
    H = nf.initial_outer_boundary(geom, M1, 10.25, s)
    gd = nf.make_griddef(geom, s, H, NJ, setup.dn_wall)
    return nf.NSSolver(nf.Grid(geom, gd), M1, T1, P1, TW)


def test_geometry_continuity():
    g = nf.SphereCone(0.5)
    st = g.s_t
    e = 1e-9
    for f in (g.r_w, g.x_w):
        assert abs(f(st - e) - f(st + e)) < 1e-8
    assert abs(g.theta_w(st - e) - g.theta_w(st + e)) < 1e-8
    assert g.kappa(0.1) == pytest.approx(2.0) and g.kappa(1.0) == 0.0
    # theta_w is the wall slope angle: d(x_w, r_w)/ds = (cos, sin) theta_w
    s = np.array([0.2, 0.6, 3.0])
    h = 1e-6
    assert np.allclose((g.x_w(s + h) - g.x_w(s - h)) / (2 * h), np.cos(g.theta_w(s)), atol=1e-6)
    assert np.allclose((g.r_w(s + h) - g.r_w(s - h)) / (2 * h), np.sin(g.theta_w(s)), atol=1e-6)
    assert np.allclose(g.s_of_x(g.x_w(s)), s)


def test_correlations():
    # Rayleigh pitot: normal shock, then isentropic compression of the subsonic state
    g, M = 1.4, 8.08
    p2 = 1 + 2 * g / (g + 1) * (M**2 - 1)
    M2 = np.sqrt((1 + 0.5 * (g - 1) * M**2) / (g * M**2 - 0.5 * (g - 1)))
    p02 = p2 * (1 + 0.5 * (g - 1) * M2**2) ** (g / (g - 1))
    assert nf.rayleigh_pitot(M, 1.0) == pytest.approx(p02, rel=1e-12)
    assert nf.rayleigh_pitot(8.0, 1.0) == pytest.approx(82.87, rel=1e-3)   # NACA 1135
    d, Rc, f = nf.billig(8.08, 1.0, 10.25)
    assert d == pytest.approx(0.150, rel=0.01)
    assert f(0.0) == pytest.approx(-d)


def test_freestream_preserved():
    sv = small_solver()
    R = sv.residual(sv.freestream())
    assert np.abs(R[:, 2:]).max() < 1e-10      # away from the wall the free stream is exact


def test_jacobian_columns():
    sv = small_solver()
    X = sv.g.Xc
    W = sv.freestream()
    W[..., 0] *= 1 + 0.3 * np.sin(3 * X[..., 0]) * np.cos(2 * X[..., 1])
    W[..., 3] *= 1 + 0.2 * np.cos(2 * X[..., 0] + X[..., 1])
    W[..., 1] *= 1 - 0.5 * np.exp(-sv.g.n_c / 0.1)
    R0 = sv.residual(W)
    J = sv.jacobian(W, R0)
    NJ = sv.g.NJ
    for (i, j, k) in [(0, 0, 1), (1, 1, 2), (5, 5, 0), (8, NJ - 1, 3)]:
        d = np.zeros_like(W)
        d[i, j, k] = 1e-7
        fd = (sv.residual(W + d) - R0) / 1e-7
        col = J[:, (i * NJ + j) * 4 + k].toarray().reshape(W.shape)
        assert np.abs(fd - col).max() < 1e-3 * np.abs(fd).max()


def test_mapping_derivatives():
    geom = nf.SphereCone(0.5)
    s = nf.s_distribution(0.5, 20.0, 0.02, 0.08, 0.5)
    H = nf.initial_outer_boundary(geom, M1, 10.25, s)
    gd = nf.make_griddef(geom, s, H, 40, lambda x: 1e-3 * np.sqrt(1 + np.asarray(x) / 0.5))
    mf = nf.NoseMeanFlow.__new__(nf.NoseMeanFlow)
    mf.gd = gd
    n = np.linspace(0.001, 0.9, 7) * gd.H(3.0)
    eta, es, en, ess, esn, enn = mf._eta_derivs(3.0, n)
    assert np.allclose(gd.n_of(3.0, eta), n)
    h = 1e-4
    E = lambda s_, n_: mf._eta_derivs(s_, n_)[0]
    assert np.allclose(es, (E(3 + h, n) - E(3 - h, n)) / (2 * h), rtol=1e-5, atol=1e-8)
    assert np.allclose(en, (E(3, n + h) - E(3, n - h)) / (2 * h), rtol=1e-5)
    assert np.allclose(enn, (E(3, n + h) - 2 * eta + E(3, n - h)) / h**2, rtol=1e-3, atol=1e-5)
    assert np.allclose(ess, (E(3 + h, n) - 2 * eta + E(3 - h, n)) / h**2, rtol=1e-3, atol=1e-5)
    hs = 1e-4
    fd = (E(3 + hs, n + hs) - E(3 + hs, n - hs) - E(3 - hs, n + hs) + E(3 - hs, n - hs)) / (4 * hs**2)
    assert np.allclose(esn, fd, rtol=1e-3, atol=1e-5)


def test_coarse_converges_quickly():
    """A tiny Rn = 0.5 mm case converges (Newton) from the shock-layer initial guess."""
    sv = small_solver(NJ=24)
    geom = sv.g.geom
    nb = nf.billig_normal_distance(geom, M1, 10.25, sv.g.s_c)
    nb = np.maximum(nb, np.maximum(sv.g.s_c - geom.s_t, 0) * np.tan(np.radians(10.25) - geom.thc))
    W, hist = sv.solve(nf.initial_guess(sv, nb), tol=1e-6, max_it=150, verbose=False)
    assert hist[-1, 1] / hist[0, 1] < 1e-5
    pw, qw, tw = sv.wall(W)
    assert pw[0] / nf.rayleigh_pitot(M1, 1.0) == pytest.approx(1.0, abs=0.03)


# --------------------------------------------------------------------------- cached solutions

@pytest.fixture(scope="module", params=[0.5, 0.05])
def cached(request):
    path = CASES[request.param]
    if not path.exists():
        pytest.skip(f"{path.name} not present (run validation/nose_flow_solve.py)")
    return request.param, nf.NoseMeanFlow.load(path)


def test_interface(cached):
    Rn, mf = cached
    edge = cone_edge(M1, P1, T1, 7.0)
    assert mf.edge.U == pytest.approx(edge.U) and mf.Re == pytest.approx(edge.U * 1e-3 / edge.nu)
    assert mf.profile.Me == pytest.approx(edge.M) and mf.l0 == 1e-3
    assert mf.geometry.Rn == Rn and mf.geometry.s_t == pytest.approx(Rn * (np.pi / 2 - np.radians(7)))
    assert set(mf.freestream) >= {"M1", "p1", "T1", "U1"}
    n = np.linspace(0, 1.0, 50)
    m = mf.fields(20.0, n)
    keys = [f + d for f in "UVT" for d in ("", "_x", "_y", "_xx", "_xy", "_yy")]
    keys += ["P", "P_x", "P_y", "M0", "MT", "MTT"]
    for k in keys:
        assert m[k].shape == n.shape and np.all(np.isfinite(m[k])), k
    # wall conditions
    assert abs(m["U"][0]) < 1e-12 and abs(m["V"][0]) < 1e-12
    assert m["T"][0] == pytest.approx(TW / edge.T)
    ns, dns = mf.shock(20.0)
    assert 0 < dns < 0.2 and ns > 0.5


def test_derivative_consistency(cached):
    """Interpolated derivatives agree with finite differences of the interpolant."""
    Rn, mf = cached
    s0 = 30.0
    ns, _ = mf.shock(s0)
    n = np.linspace(0.02, 0.6 * ns, 40)
    m = mf.fields(s0, n)
    h = 1e-4
    mp, mm = mf.fields(s0 + 50 * h, n), mf.fields(s0 - 50 * h, n)
    for q in ("U", "T"):
        fd_y = (mf.fields(s0, n + h)[q] - mf.fields(s0, n - h)[q]) / (2 * h)
        assert np.allclose(m[q + "_y"], fd_y, rtol=1e-4, atol=1e-4 * np.abs(fd_y).max())
        fd_x = (mp[q] - mm[q]) / (100 * h)
        assert np.allclose(m[q + "_x"], fd_x, atol=2e-3 * np.abs(m[q + "_y"]).max() + 1e-6)


def test_second_derivatives_smooth(cached):
    """U_yy and T_yy across the boundary layer have no grid-scale noise."""
    Rn, mf = cached
    n = np.linspace(0, 1.5, 600)
    m = mf.fields(40.0, n)
    for q in ("U_yy", "T_yy"):
        f = m[q]
        d3 = np.abs(np.diff(f, 3)).max()
        assert d3 < 0.05 * np.abs(f).max(), q


def test_downstream_pressure_near_cone(cached):
    Rn, mf = cached
    s, pw, qw, tw = mf.wall()
    i = np.searchsorted(s, 55.0)
    assert pw[i] * P1 / mf.edge.p == pytest.approx(1.0, abs=0.06)
