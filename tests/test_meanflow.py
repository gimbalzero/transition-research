"""Mean-flow verification against Schuabb et al., JFM 1017 A33 (2025), Table 1 and Sec. 2."""
import numpy as np

from hyptran.boundary_layer import similarity_profile
from hyptran.gas import PerfectGas
from hyptran.taylor_maccoll import cone_edge

GAS = PerfectGas()  # N2, Keyes, Pr 0.71
# Table 1: M1 = 8.08, p1 = 448.80 Pa, T1 = 43.90 K -> M2 = 7.07, p2 = 1010.02 Pa, T2 = 56.14 K
M1, p1, T1 = 8.08, 448.80, 43.90


def test_unit_reynolds_number_matches_table1():
    rho = p1 / (GAS.R * T1)
    U = M1 * GAS.sound_speed(T1)
    Re = rho * U / GAS.mu(T1)
    assert abs(Re / 12.2e6 - 1) < 0.01


def test_post_shock_state_matches_table1():
    # Table 1 "post-shock" values are the state just behind the oblique shock, not the
    # cone surface: oblique-shock relations at beta = 10.27 deg reproduce them.
    e = cone_edge(M1, p1, T1, 7.0, GAS)
    assert abs(e.shock_angle_deg - 10.27) < 0.05      # Sec. 2.2
    assert abs(e.M_shock / 7.07 - 1) < 0.005
    assert abs(e.p_shock / 1010.02 - 1) < 0.005
    assert abs(e.T_shock / 56.14 - 1) < 0.005


def test_cone_surface_pressure_matches_hypersonic_small_disturbance_theory():
    # Rasmussen: Cp/theta^2 = 1 + ((g+1)K^2+2)/((g-1)K^2+2) ln((g+1)/2 + 1/K^2), K = M theta.
    # It is an approximation; expect agreement within a few percent at K ~ 1.
    e = cone_edge(M1, p1, T1, 7.0, GAS)
    th, g = np.radians(7.0), GAS.gamma
    K2 = (M1 * th) ** 2
    cp = th**2 * (1 + ((g + 1) * K2 + 2) / ((g - 1) * K2 + 2) * np.log((g + 1) / 2 + 1 / K2))
    cp_tm = (e.p / p1 - 1) / (0.5 * g * M1**2)
    assert abs(cp_tm / cp - 1) < 0.03
    T0 = T1 * (1 + 0.2 * M1**2)
    assert abs(e.T * (1 + 0.2 * e.M**2) / T0 - 1) < 1e-9   # total temperature conserved


def test_similarity_profile_converged_in_eta_max():
    e = cone_edge(M1, p1, T1, 7.0, GAS)
    a = similarity_profile(e.M, e.T, 298.0, GAS, eta_max=12.0)
    b = similarity_profile(e.M, e.T, 298.0, GAS, eta_max=16.0)
    assert abs(a.y99 / b.y99 - 1) < 1e-3
    yq = np.linspace(0, a.y99, 50)
    assert np.max(np.abs(a.U(yq) - b.U(yq))) < 1e-4
    assert np.max(np.abs(a.T(yq) - b.T(yq))) < 1e-3 * np.max(b.T(yq))


def test_adiabatic_recovery_factor_near_sqrt_pr():
    Me = 4.5
    prof = similarity_profile(Me, 288.9, None, PerfectGas(Pr=0.72, law="sutherland_air"))
    Taw = prof.T(0.0)
    r = (Taw - 1) / (0.2 * Me**2)
    assert abs(r - np.sqrt(0.72)) < 0.02
