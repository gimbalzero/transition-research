"""Linear acoustic transmission through an oblique shock (hyptran.shock_transmission)."""
import numpy as np
import pytest

from hyptran.shock_transmission import nonlinear_rh_residual, transmit

M1, P1, T1 = 8.08, 448.80, 43.90            # Schuabb et al. 2025, Table 1
BETA = np.radians(10.27)                     # their shock angle (Sec. 2.2)


@pytest.mark.parametrize("psi_deg", [0.0, 20.0, -10.0])
def test_linearisation_satisfies_exact_jumps_to_second_order(psi_deg):
    """The linear solution leaves O(eps^2) residuals in the exact Rankine-Hugoniot jumps."""
    tr = transmit(M1, P1, T1, BETA, np.radians(psi_deg), 300e3)
    r = [max(np.max(abs(nonlinear_rh_residual(tr, eps, ph))) for ph in (0.0, 1.0, 2.0))
         for eps in (1e-2, 1e-3)]
    assert r[1] < 2e-5
    assert r[0] / r[1] > 50           # second order: a tenfold smaller eps gives ~100x


def test_weak_shock_limit_transmits_the_wave_unchanged():
    mu = np.arcsin(1 / M1)
    tr = transmit(M1, P1, T1, mu * 1.0005, 0.0, 300e3)
    assert abs(tr.p_ac - 1) < 0.02
    assert abs(tr.s_rho) * tr.down.c**2 < 0.02
    assert abs(tr.vort) * tr.down.rho * tr.down.c < 0.02


def test_post_shock_state_matches_table1():
    tr = transmit(M1, P1, T1, BETA, 0.0, 300e3)
    assert abs(tr.down.p / 1010.02 - 1) < 0.005
    assert abs(tr.down.T / 56.14 - 1) < 0.005
    assert abs(np.linalg.norm(tr.down.u) / tr.down.c / 7.07 - 1) < 0.005


def test_transmission_is_frequency_independent():
    a = transmit(M1, P1, T1, BETA, 0.1, 100e3)
    b = transmit(M1, P1, T1, BETA, 0.1, 400e3)
    assert abs(a.p_ac - b.p_ac) < 1e-10


def test_downstream_field_matches_jump_solution_at_the_shock():
    from hyptran.shock_transmission import downstream_field
    tr = transmit(M1, P1, T1, BETA, np.radians(30.0), 300e3)
    f = downstream_field(tr, 0.0, 0.0)
    d = tr.fields_dn
    assert abs(f["p"] - d["p"]) < 1e-12 and abs(f["T"] - d["T"]) < 1e-12
    assert abs(f["ua"] - d["u"][0]) < 1e-12 and abs(f["ur"] - d["u"][1]) < 1e-12
    # along the shock every wave carries the incident trace wavenumber
    s = 0.01
    g = downstream_field(tr, s * tr.t[0], s * tr.t[1])
    assert abs(g["p"] / f["p"] - np.exp(1j * tr.k_t * s)) < 1e-10
    assert abs(g["ua"] / f["ua"] - np.exp(1j * tr.k_t * s)) < 1e-10


def test_3d_transmission_reduces_to_2d_without_spanwise_wavenumber():
    from hyptran.shock_transmission import transmit3d
    for psi in (0.0, 30.0, -10.0):
        a = transmit(M1, P1, T1, BETA, np.radians(psi), 300e3)
        b = transmit3d(M1, P1, T1, BETA, (np.cos(np.radians(psi)), np.sin(np.radians(psi)), 0), 300e3)
        assert abs(a.p_ac - b.p_ac) < 1e-10
        for k in ("p", "rho", "T"):
            assert abs(a.fields_dn[k] - b.fields_dn[k]) < 1e-10
        assert np.allclose(a.fields_dn["u"], b.fields_dn["u"][:2], atol=1e-12)
        assert abs(b.fields_dn["u"][2]) < 1e-12


def test_3d_weak_shock_limit_transmits_oblique_wave_unchanged():
    from hyptran.shock_transmission import transmit3d
    mu = np.arcsin(1 / M1)
    e = (np.cos(0.3), np.sin(0.3) * np.cos(1.0), np.sin(0.3) * np.sin(1.0))
    tr = transmit3d(M1, P1, T1, mu * 1.0005, e, 300e3)
    assert abs(tr.p_ac - 1) < 0.02
    assert np.allclose(tr.fields_dn["u"], tr.fields_up["u"], atol=0.02 * np.linalg.norm(tr.fields_up["u"]))
