"""Linear PSE verification (hyptran.pse, hyptran.cone_meanflow).

1. The axisymmetric metric terms reproduce Cartesian Navier-Stokes for an axisymmetric
   field with swirl (independent check of the transverse-curvature terms).
2. Parallel limit: with the mean flow frozen at one station (no V, no x-derivatives, no
   curvature) the PSE operator equals the LST operator of lst.py, and a march started from the
   LST eigenfunction keeps (or, from a perturbed alpha, recovers) the LST eigenvalue.
3. The nonparallel mean flow: analytic x-derivatives against finite differences and the
   (Mangler) continuity residual.
"""
import numpy as np
import pytest
import sympy as sp

from hyptran import lst, pse
from hyptran.boundary_layer import similarity_profile
from hyptran.cone_meanflow import ConeMeanFlow
from hyptran.gas import PerfectGas
from hyptran.nfactor import station
from hyptran.taylor_maccoll import cone_edge


@pytest.fixture(scope="module")
def cone():
    gas = PerfectGas()
    edge = cone_edge(8.08, 448.80, 43.90, 7.0, gas)
    return edge, similarity_profile(edge.M, edge.T, 298.0, gas)


def test_axisymmetric_metric_terms_match_cartesian_navier_stokes():
    x, y, z, t = sp.symbols("x y z t", real=True)
    A, Y, Z = sp.symbols("A Y Z", real=True)
    th = sp.Rational(7, 57)                         # any angle
    s, c = sp.sin(th), sp.cos(th)
    Re, Ma, Pr, ga = sp.Rational(1000), sp.Rational(3), sp.Rational(7, 10), sp.Rational(7, 5)
    # smooth test fields of (x, y), with swirl
    fU = lambda X_, Y_: 1 + X_ * Y_ / 3 + Y_**2
    fV = lambda X_, Y_: X_ / 10 - Y_**2 / 5 + X_ * Y_ / 7
    fW = lambda X_, Y_: 3 * X_ * Y_ / 10 + Y_ / 5 + X_**2 / 9
    fT = lambda X_, Y_: 1 + X_ / 2 + Y_**2 / 4 + X_ * Y_ / 6
    fp = lambda X_, Y_: 2 + X_ * Y_ / 10 + X_**2 / 8
    fmu = lambda T_: T_**sp.Rational(3, 4)
    curv = pse.equations([fU(x, y), fV(x, y), fW(x, y)], fp(x, y), fT(x, y), fmu(fT(x, y)),
                         (x, y, z), t, 1 / (s * x + c * y), s, c, Re, Ma, Pr, ga)
    # Cartesian: axis A, radius sqrt(Y^2 + Z^2); x = c a + s r, y = -s a + c r
    r = sp.sqrt(Y**2 + Z**2)
    xs_, ys_ = c * A + s * r, -s * A + c * r
    er, ep = sp.Matrix([0, Y / r, Z / r]), sp.Matrix([0, -Z / r, Y / r])
    ea = sp.Matrix([1, 0, 0])
    ex, ey = c * ea + s * er, -s * ea + c * er
    u = fU(xs_, ys_) * ex + fV(xs_, ys_) * ey + fW(xs_, ys_) * ep
    T_, p_ = fT(xs_, ys_), fp(xs_, ys_)
    mu = fmu(T_)
    rho = ga * Ma**2 * p_ / T_
    C = [A, Y, Z]
    grad = sp.Matrix(3, 3, lambda i, j: sp.diff(u[i], C[j]))
    div = grad.trace()
    tau = mu * (grad + grad.T) - sp.Rational(2, 3) * mu * div * sp.eye(3)
    cont = sum(sp.diff(rho * u[j], C[j]) for j in range(3))
    mom = [rho * sum(u[j] * grad[i, j] for j in range(3)) + sp.diff(p_, C[i])
           - sum(sp.diff(tau[i, j], C[j]) for j in range(3)) / Re for i in range(3)]
    Dd = lambda q: sum(u[j] * sp.diff(q, C[j]) for j in range(3))
    Phi = sum(tau[i, j] * grad[i, j] for i in range(3) for j in range(3))
    en = rho * Dd(T_) - (ga - 1) * Ma**2 * Dd(p_) \
        - sum(sp.diff(mu * sp.diff(T_, C[j]), C[j]) for j in range(3)) / (Re * Pr) \
        - (ga - 1) * Ma**2 * Phi / Re
    M = sp.Matrix(mom)
    cart = [cont, ex.dot(M), ey.dot(M), ep.dot(M), en]
    a0, r0 = sp.Rational(13, 10), sp.Rational(7, 10)     # test point (Z = 0)
    pt_c = {A: a0, Y: r0, Z: 0}
    pt_x = {x: c * a0 + s * r0, y: -s * a0 + c * r0}
    for e_curv, e_cart in zip(curv, cart):
        v1 = complex(sp.N(e_curv.subs(pt_x), 30))
        v2 = complex(sp.N(e_cart.subs(pt_c), 30))
        assert abs(v1 - v2) < 1e-12 * max(1.0, abs(v2)), (v1, v2)


def test_cartesian_limit_equals_lst_operator(cone):
    edge, prof = cone
    x0, f = 0.2, 400e3
    L, R = station(edge, x0)
    om = 2 * np.pi * f * L / edge.U
    mf = ConeMeanFlow(prof, edge, lref=L, frozen_x=x0)
    opts = pse.PSEOptions(curvature=False, N=60, ymax_factor=15.0)
    P = lst.build(prof, R, om, 0.0, N=60, ymax_factor=15.0)
    st = pse.Station(mf, x0, om, opts, P.grid)
    al = 0.15 + 0.01j
    Lm, Bm = st.matrices(al)
    A = P.A[0] + al * P.A[1] + al**2 * P.A[2]
    assert np.max(abs(Lm - A)) < 1e-12 * np.max(abs(A))


def test_parallel_limit_march_reproduces_lst_alpha(cone):
    edge, prof = cone
    x0, f = 0.2, 400e3
    L, R = station(edge, x0)
    om = 2 * np.pi * f * L / edge.U
    P = lst.build(prof, R, om, 0.0, N=100, ymax_factor=15.0)
    a, v = P.nearest(0.15573 - 0.00032j)
    mf = ConeMeanFlow(prof, edge, lref=L, frozen_x=x0)
    opts = pse.PSEOptions(curvature=False, N=100, ymax_factor=15.0)
    xs = x0 + np.arange(12) * 2e-3
    q0 = v[: 5 * P.n]
    m = pse.march(mf, f, xs, a, q0, P.grid, opts, stop_N_drop=None)
    assert np.max(abs(m.alpha * L - a)) < 1e-6
    # from a perturbed alpha the march relaxes to the LST eigenvalue
    m2 = pse.march(mf, f, xs, a * (1 + 2e-3), q0, P.grid, opts, stop_N_drop=None)
    assert abs(m2.alpha[-1] * L - a) < 1e-6


def test_nonparallel_meanflow_derivatives_and_continuity(cone):
    edge, prof = cone
    mf = ConeMeanFlow(prof, edge, lref=1e-3, v_cutoff=None)
    x = 0.2
    eta = np.linspace(0, 60, 601)
    F = mf.fields(x, eta)
    yv = F["y"]
    for nm in ("U", "T", "V"):
        at = lambda xx: mf.fields(xx, yv / (mf.L(xx) / mf.lref))[nm]
        h = 1e-6
        fx = (at(x + h) - at(x - h)) / (2 * h / mf.lref)
        assert np.max(abs(fx - F[nm + "x"])) < 1e-5 * np.max(abs(F[nm + "x"]))
    # boundary-layer continuity with r = r_w: d(x G)/dx / x + d(rho V)/dy = 0, G = U/T
    T = F["T"]
    Gx = (F["Ux"] * T - F["U"] * F["Tx"]) / T**2
    rVy = (F["Vy"] * T - F["V"] * F["Ty"]) / T**2
    res = F["U"] / T / (x / mf.lref) + Gx + rVy
    assert np.max(abs(res)) < 1e-6 * np.max(abs(Gx))
    # outside the layer V -> -y/x (+ displacement), the inviscid conical-flow value
    far = eta > 3 * prof.y99
    slope = np.polyfit(yv[far], F["V"][far], 1)[0]
    assert abs(slope * (x / mf.lref) + 1) < 1e-6
