"""Linear PSE (hyptran.pse): consistency with local LST and with an x-independent flow."""
import numpy as np
import pytest

from hyptran import lst, pse
from hyptran.boundary_layer import similarity_profile
from hyptran.gas import PerfectGas
from hyptran.nfactor import find_second_mode, station
from hyptran.taylor_maccoll import cone_edge

GAS = PerfectGas()
EDGE = cone_edge(8.08, 448.80, 43.90, 7.0, GAS)          # Schuabb et al. 2025 cone
PROF = similarity_profile(EDGE.M, EDGE.T, 298.0, GAS)
L0 = 1e-3
F = 300e3
KW = dict(N=80, ymax_factor=5.0)


@pytest.fixture(scope="module")
def mode():
    """LST second mode at x = 0.25 m in local (L) units, and L."""
    x = 0.25
    a = find_second_mode(PROF, EDGE, F, x, **KW)
    return x, a, station(EDGE, x)[0]


@pytest.mark.parametrize("truncate", [True, False])
def test_parallel_limit_is_local_lst(mode, truncate):
    """Nonparallel and curvature off: the PSE operator's A is the LST operator."""
    x, a_lst, L = mode
    mf = pse.ConeMeanFlow(PROF, EDGE, 7.0, L0)
    om = 2 * np.pi * F * L0 / EDGE.U
    cfg = pse.Config(nonparallel=False, curvature=False, truncate=truncate)
    a, _ = pse.local_problem(pse.build_station(mf, x / L0, om, cfg, **KW)).nearest(a_lst * L0 / L)
    assert abs(a * L / L0 - a_lst) < 1e-10


class FrozenMeanFlow(pse.ConeMeanFlow):
    """The x = x_ref profile at every station: PSE must then return the LST mode."""

    def __init__(self, *a, x_ref, **k):
        super().__init__(*a, **k)
        self.x_ref = x_ref

    def Lt(self, x):
        return super().Lt(self.x_ref)

    def dlnL_dx(self, x):
        return 0.0

    def fields(self, x, y, cfg):
        return super().fields(self.x_ref, y, cfg)


def test_march_on_x_independent_flow_reproduces_lst(mode):
    x, a_lst, L = mode
    mf = FrozenMeanFlow(PROF, EDGE, 7.0, L0, x_ref=x / L0)
    cfg = pse.Config(nonparallel=False, curvature=False)
    xs = x / L0 + np.arange(6) * 2.0
    a0 = a_lst * L0 / L
    r = pse.march(mf, F, xs, a0, cfg, **KW)
    assert np.max(abs(r.alpha - a0)) < 1e-8 * abs(a0)
    assert np.max(abs(r.p_wall / r.p_wall[0] - 1)) < 1e-6
    assert np.allclose(r.sigma_p, -a0.imag, rtol=1e-5)


def test_cone_far_field_inflow_has_no_spurious_mode():
    """V ~ -y/x above a cone boundary layer: with the p = 0 inflow condition the
    spectrum near the second mode has no strongly growing boundary mode."""
    mf = pse.ConeMeanFlow(PROF, EDGE, 7.0, L0)
    om = 2 * np.pi * F * L0 / EDGE.U
    st = pse.build_station(mf, 144.0, om, pse.Config(), N=100, ymax_factor=5.0)
    assert st.inflow_top
    w, _ = pse.local_problem(st).spectrum()
    w = w[(abs(w.real - 2) < 0.6) & (w.imag > -3)]
    assert w.imag.min() > -0.05
    # the second mode itself (resolution-converged value 1.8608 - 0.01072i)
    a, _ = pse.local_problem(st).nearest(1.86 - 0.0107j)
    assert abs(a - (1.8608 - 0.01072j)) < 2e-4
