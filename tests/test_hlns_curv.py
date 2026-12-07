"""Curvilinear shock-fitted HLNS (hyptran.hlns_curv)."""
import functools

import numpy as np
import pytest
import sympy as sp
from scipy.interpolate import CubicSpline

from hyptran import hlns, pse
from hyptran import hlns_curv as hc
from hyptran.boundary_layer import similarity_profile
from hyptran.gas import PerfectGas
from hyptran.shock_transmission import transmit
from hyptran.taylor_maccoll import cone_edge

M1, P1, T1 = 8.08, 448.80, 43.90


@functools.lru_cache(maxsize=1)
def _cone():
    gas = PerfectGas()
    edge = cone_edge(M1, P1, T1, 7.0, gas)
    prof = similarity_profile(edge.M, edge.T, 298.0, gas)
    mf = pse.ConeMeanFlow(prof, edge, 7.0, 1e-3)
    return gas, edge, mf, hc.ConeSimilarityCurv(mf, M1, P1, T1)


def test_sharp_cone_limit_equals_pse_operator():
    S = hc.linearised_equations()
    P = pse.linearised_equations()
    for a, b in zip(S["lin"], P["lin"]):
        assert sp.expand(hc.sharp_cone_limit(a, S) - b) == 0


def test_operator_matches_cartesian_navier_stokes():
    """Curvature (kappa, dkappa/ds), variable mean pressure, azimuthal mode, viscous terms."""
    op, ref = hc.manufactured_check(s0=1.9, n0=0.4, n_az=3, alpha=-0.4, Re=5.0)
    assert np.max(np.abs(op - ref) / np.abs(ref)) < 1e-10


def test_discrete_operator_second_order_on_curved_shock_grid():
    e1, e2 = hc.discrete_operator_check(0.05), hc.discrete_operator_check(0.025)
    assert e1 < 3e-3 and 3.2 < e1 / e2 < 5.0, (e1, e2)


def test_interior_blocks_equal_hlns_for_sharp_cone():
    gas, edge, mf, ad = _cone()
    x = np.array([100.0, 101.0, 102.5, 104.0])
    Ys = np.tan(np.radians(edge.shock_angle_deg - 7.0))
    h = hlns.HLNS(mf, 300e3, 0, 0, 1, edge.shock_angle_deg, N=30, x=x, Yi=0.3 * Ys)
    c = hc.HLNSCurv(ad, 300e3, x, N=30, Yi=0.3, truncate=True)
    A2, A1, B, Cn, _ = h._blocks(2)
    blk = c.interior_blocks(2)[0]
    for k, Mh in ((-2, A2), (-1, A1), (0, B), (1, Cn)):
        assert np.max(np.abs(blk[k] - Mh)) < 1e-8 * np.max(np.abs(Mh))


def _uniform_solve(fl, field, Zf, n_az, incident=None, N=40, ds=0.05):
    s = np.arange(0.0, 8.0 + 1e-9, ds)
    sv = hc.HLNSCurv(fl, 300e3, s, N=N, Yi=0.35, n_az=n_az)
    al = sv.alpha_ref
    sol = sv.solve(incident=incident,
                   q_in=field(s[0], sv.n_points(0)).ravel() * np.exp(-1j * al * s[0]),
                   Z_in=Zf(s[0]) * np.exp(-1j * al * s[0]),
                   bottom=lambda x: field(x, np.array([0.0]))[:, 0] * np.exp(-1j * al * x))
    i = s.size - 3
    ex = field(s[i], sv.n_points(i))
    qt = sol.q[i] * sol.phase[i]
    return (np.max(np.abs(qt - ex)) / np.max(np.abs(ex)),
            abs(sol.Z_full[i] - Zf(s[i])) / abs(Zf(s[i])))


@pytest.mark.parametrize("psi, chi", [(0.0, 0.0), (20.0, 0.0), (30.0, 60.0)])
def test_shock_fitting_reproduces_transmit3d(psi, chi):
    """Uniform flow behind a plane oblique shock, no wall influence, inviscid limit."""
    edge = _cone()[1]
    fl = hc.UniformShockFlow(M1, P1, T1, np.radians(edge.shock_angle_deg))
    fl.Re = 1e9
    e = (np.cos(np.radians(psi)), np.sin(np.radians(psi)) * np.cos(np.radians(chi)),
         np.sin(np.radians(psi)) * np.sin(np.radians(chi)))
    inc, field, Zf, kz, _ = fl.transmitted(300e3, e)
    err_q, err_Z = _uniform_solve(fl, field, Zf, kz * (fl.R0 + fl.n0), incident=inc)
    assert err_q < 1e-3 and err_Z < 1e-3, (err_q, err_Z)


def test_shock_fitting_reflects_waves_from_below():
    edge = _cone()[1]
    fl = hc.UniformShockFlow(M1, P1, T1, np.radians(edge.shock_angle_deg))
    fl.Re = 1e9
    field, Zf, kz, amp = fl.reflected(300e3, 2100.0, 0.0)
    err_q, err_Z = _uniform_solve(fl, field, Zf, 0.0, N=60)
    assert err_q < 1e-2 and err_Z < 1e-3, (err_q, err_Z)


def test_unforced_growth_matches_pse():
    gas, edge, mf, ad = _cone()
    f, kw = 300e3, dict(N=90, ymax_factor=5.0)
    loc = pse.Config(nonparallel=False, curvature=True)
    x0 = 150.0
    st = pse.build_station(mf, x0, 2 * np.pi * f * 1e-3 / edge.U, loc, **kw)
    a0, qv = pse.local_problem(st).nearest(1.88 + 0.0j)
    Ys = np.tan(np.radians(edge.shock_angle_deg - 7.0))
    Yi = min(mf.profile.y99 * mf.Lt(165.0) / 165.0, 0.4 * Ys) / Ys
    s = hc.HLNSCurv(ad, f, np.arange(x0, 180.5, 1.0), N=90, Yi=Yi, truncate=True)
    yp, n, yh = st.grid.y, st.n, s.n_points(0)
    o = np.argsort(yp)
    qin = np.zeros((5, s.n), complex)
    ins = yh <= yp.max()
    for e in range(5):
        v = qv[e * n:(e + 1) * n][o]
        qin[e, ins] = CubicSpline(yp[o], v.real)(yh[ins]) + 1j * CubicSpline(yp[o], v.imag)(yh[ins])
    sol = s.solve(q_in=(qin * np.exp(-1j * s.alpha_ref * x0)).ravel())
    lnA = np.log(np.abs(sol.q[:, 0, -1]))
    xs = np.arange(x0, 180.5, 2.0)
    r = pse.march(mf, f, xs, a0, pse.Config(), **kw)
    dh = np.interp(178, sol.s, lnA) - np.interp(160, sol.s, lnA)
    dp = np.interp(178, xs, r.lnA_p) - np.interp(160, xs, r.lnA_p)
    assert abs(dh - dp) < 0.05, (dh, dp)


def test_characteristic_top_reproduces_hlns_and_shock_fitting_runs():
    gas, edge, mf, ad = _cone()
    x = np.arange(5.0, 15.01, 0.5)
    Ys = np.tan(np.radians(edge.shock_angle_deg - 7.0))
    h = hlns.HLNS(mf, 300e3, 5, 15, 0.5, edge.shock_angle_deg, N=40, x=x, Yi=0.3 * Ys)
    tr = transmit(M1, P1, T1, np.radians(edge.shock_angle_deg), 0.0, 300e3, gas)
    fo = hlns.transmitted_forcing(tr, mf, h.alpha_ref, ramp=5.0)
    ph = h.solve(forcing=fo).p_wall
    c = hc.HLNSCurv(ad, 300e3, x, N=40, Yi=0.3, truncate=True)
    pc = c.solve(characteristic_forcing=fo).p_wall
    assert np.max(np.abs(pc - ph)) < 1e-5 * np.max(np.abs(ph))
    ps = c.solve(incident=hc.plane_wave_incident(ad, 300e3, 0.0, 0), ramp=5.0).p_wall
    assert np.all(np.isfinite(ps)) and 0.2 < np.abs(ps[-1]) / np.abs(ph[-1]) < 5


def test_symmetry_inflow_runs():
    """Code path of the stagnation-point inflow option (physically meaningful only on a
    blunt nose; here only finiteness and the imposed u = 0 at s0 are checked)."""
    gas, edge, mf, ad = _cone()
    x = np.arange(5.0, 10.01, 0.5)
    c = hc.HLNSCurv(ad, 300e3, x, N=30, Yi=0.3, truncate=True)
    sol = c.solve(incident=hc.plane_wave_incident(ad, 300e3, 0.0, 0), inflow="symmetry")
    assert np.all(np.isfinite(sol.q)) and np.max(np.abs(sol.q[0, 1])) == 0.0
    assert np.abs(sol.q[0, 0, -1]) > 0


def test_split_scheme_stable_at_small_steps():
    """The 'upwind' scheme marches upstream-running acoustic content and blows up for
    ds = 0.05 mm at 40 mm; the characteristic 'split' scheme stays bounded and agrees
    with 'upwind' where the latter is stable."""
    gas, edge, mf, ad = _cone()
    sc = edge.rho * edge.U**2
    inc = hc.plane_wave_incident(ad, 300e3, 0.0, 0)
    s = np.arange(40.0, 43.0 + 1e-9, 0.05)
    pw = {}
    for sch in ("upwind", "split"):
        sol = hc.HLNSCurv(ad, 300e3, s, N=60, Yi=0.15, store_single=True, scheme=sch).solve(
            incident=inc, ramp=1.0)
        pw[sch] = np.abs(sol.p_wall) * sc
    assert pw["upwind"].max() > 1e2
    assert pw["split"].max() < 1e-2
    s = np.arange(5.0, 9.0 + 1e-9, 0.1)
    pw = {}
    for sch in ("upwind", "split"):
        sol = hc.HLNSCurv(ad, 300e3, s, N=60, Yi=0.15, store_single=True, scheme=sch).solve(
            incident=inc, ramp=1.0)
        pw[sch] = np.abs(sol.p_wall)[-10:] * sc
    assert np.allclose(pw["split"], pw["upwind"], rtol=0.03)


def test_blunt_nose_quasi_steady_stagnation_response():
    """Rn = 0.5 mm NS mean flow, 30 kHz planar slow wave from the stagnation point: the
    response is quasi-steady, p_w'/p' = (1 - 2 (1/(gamma M) + (gamma-1)/(2 gamma))) p02/p1
    = 45.4 at the stagnation point, and with the inviscid top characteristic it does not
    depend on N (with the viscous top row N = 100 is wrong by an order of magnitude)."""
    import os
    from hyptran import nose_flow as nf
    path = os.path.join(os.path.dirname(__file__), "..", "validation", "nose_flow_Rn0.5.npz")
    if not os.path.exists(path):
        pytest.skip("validation/nose_flow_Rn0.5.npz missing")
    mf = nf.NoseMeanFlow.load(path)

    def top(s):
        h = 1e-3 * max(s, 0.01)
        f = lambda x: float(mf.shock(x, "down")[0])
        return f(s), (f(s + h) - f(s - h)) / (2 * h)
    s = hc.stretched_s(0.02, 0.0125, 1.0, 0.25, 1.03)
    inc = hc.plane_wave_incident(mf, 30e3, 0.0, 0)
    sc = mf.edge.rho * mf.edge.U**2
    out = {}
    for N in (60, 100):
        S = hc.HLNSCurv(mf, 30e3, s, N=N, shock_fn=top, store_single=True, scheme="split",
                        top_inviscid=True)
        out[N] = np.abs(S.solve(incident=inc, inflow="symmetry").p_wall) * sc
    gam, M = 1.4, M1
    ratio = (1 - 2 * (1 / (gam * M) + (gam - 1) / (2 * gam))) * nf.rayleigh_pitot(M, 1.0)
    assert out[100][0] == pytest.approx(ratio, rel=0.05)
    assert np.allclose(out[60], out[100], rtol=0.02)
