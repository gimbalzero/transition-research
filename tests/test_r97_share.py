"""Result 97: the wall-normal share option (candidate K2) in klwidth and klbl; defaults unchanged
(reports/turbmom_results/R97.md)."""
import numpy as np
import pytest
from turbmom import klwidth as K, klbl

SH = dict(phi_inf=0.5, xi=0.175)


def test_klwidth_share_none_is_default():
    a = K.solve("channel", 550, "tau", n=300, form="d7", nexp=2.0, eps_cap=1.0)
    b = K.solve("channel", 550, "tau", n=300, form="d7", nexp=2.0, eps_cap=1.0, share=None)
    assert np.array_equal(a["U"], b["U"]) and np.array_equal(a["k"], b["k"])


def test_klwidth_constant_share_equals_d7_with_half_cap():
    # Phi = 1/3 everywhere (xi 0): L_nu = Lambda/2 = D blend(1.43 y, c W/2), the d7 path with wfac 3/4 and eps_cap 2 (cap 0.75 W on L, 1.5 W on L_eps)
    a = K.solve("channel", 550, "tau", n=300, form="d7", nexp=2.0, eps_cap=1.5, share=dict(phi_inf=1 / 3, xi=0.0))
    b = K.solve("channel", 550, "tau", n=300, form="d7", nexp=2.0, eps_cap=2.0, wfac=0.75)
    assert np.allclose(a["U"], b["U"], rtol=1e-6, atol=1e-6)


def test_k2_log_layer_share_is_one_third():
    # xi_h = 0.175 fixes Phi = 1/3 at Lambda = 2 x 1.429 y (D29)
    assert abs(0.5 / (1 + 0.175 * 2 * K.LW7) - 1 / 3) < 5e-4


def test_klwidth_share_needs_eps_cap():
    with pytest.raises(ValueError):
        K.solve("channel", 550, "tau", n=100, form="d7", nexp=2.0, share=SH)


def test_klbl_share_off_and_constant_share():
    a = klbl.developed(550, n=200, const=dict(eps_cap=1.0))
    b = klbl.developed(550, n=200, const=dict(eps_cap=1.0, phi_inf=None))
    assert np.array_equal(a["u"], b["u"]) and np.array_equal(a["k"], b["k"])
    c = klbl.developed(550, n=200, const=dict(eps_cap=1.5, phi_inf=1 / 3, xi_h=0.0), fac=1.0)
    d = klbl.developed(550, n=200, const=dict(eps_cap=2.0), fac=0.75)
    assert np.allclose(c["u"], d["u"], rtol=1e-6, atol=1e-6)
    with pytest.raises(ValueError):
        klbl.developed(550, n=50, const=dict(phi_inf=0.5, xi_h=0.175))
