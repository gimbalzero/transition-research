"""HLNS solver (hyptran.hlns): unforced growth matches the linear PSE."""
import numpy as np
from scipy.interpolate import CubicSpline

from hyptran import hlns, pse
from hyptran.boundary_layer import similarity_profile
from hyptran.gas import PerfectGas
from hyptran.taylor_maccoll import cone_edge


def test_unforced_hlns_grows_like_pse():
    gas = PerfectGas()
    edge = cone_edge(8.08, 448.80, 43.90, 7.0, gas)
    prof = similarity_profile(edge.M, edge.T, 298.0, gas)
    mf = pse.ConeMeanFlow(prof, edge, 7.0, 1e-3)
    f, kw = 300e3, dict(N=90, ymax_factor=5.0)
    loc = pse.Config(nonparallel=False, curvature=True)
    x0 = 150.0
    st = pse.build_station(mf, x0, 2 * np.pi * f * 1e-3 / edge.U, loc, **kw)
    a0, qv = pse.local_problem(st).nearest(1.88 + 0.0j)
    assert abs(a0 - 1.88) < 0.05
    s = hlns.HLNS(mf, f, x0, 180.0, 1.0, edge.shock_angle_deg, N=90)
    yp, n, yh = st.grid.y, st.n, x0 * s.Y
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
    # compare growth between 160 and 178 mm (away from the inflow transient and outflow)
    dh = np.interp(178, sol.x, lnA) - np.interp(160, sol.x, lnA)
    dp = np.interp(178, xs, r.lnA_p) - np.interp(160, xs, r.lnA_p)
    assert abs(dh - dp) < 0.05, (dh, dp)
