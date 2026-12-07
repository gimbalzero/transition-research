"""Checks for the locally planar shock benchmark and its marching boundary."""
from types import SimpleNamespace

import numpy as np

from hyptran.acoustic_shock import planar_slow_wave
from hyptran.forced_pse import _couple_shock, _remap
from hyptran.gas import PerfectGas
from hyptran.lst import malik_grid
from hyptran.taylor_maccoll import cone_edge


def test_transmitted_acoustic_mode_obeys_dispersion_and_decays_into_shock_layer():
    gas = PerfectGas()
    response = planar_slow_wave(8.08, 448.8, 43.9, 10.25, 300e3, 0.0032, gas)
    acoustic, entropy, vorticity = response.modes
    downstream = response.downstream
    intrinsic = (2 * np.pi * response.frequency - downstream.ut * acoustic.kt
                 - downstream.un * acoustic.kn)
    sound_squared = gas.gamma * downstream.pressure / downstream.density
    np.testing.assert_allclose(intrinsic**2, sound_squared * (acoustic.kt**2 + acoustic.kn**2))
    assert acoustic.kn.imag > 0
    assert entropy.pressure == vorticity.pressure == 0
    assert response.residual < 1e-12


def test_moving_shock_boundary_recovers_local_half_space_solution():
    gas = PerfectGas()
    edge = cone_edge(8.08, 448.8, 43.9, 7, gas)
    response = planar_slow_wave(8.08, 448.8, 43.9, edge.shock_angle_deg, 300e3, 0.0032, gas)
    mean = SimpleNamespace(edge=edge, profile=SimpleNamespace(gas=gas), lref=1e-3)
    delta = np.radians(edge.shock_angle_deg - 7)
    incident_alpha = response.modes[0].kt * mean.lref / np.cos(delta)
    carrier = 0.95 * incident_alpha
    n = 3
    L, B, rhs = _couple_shock(np.eye(5*n, dtype=complex), np.zeros((5*n, 5*n), complex), response,
                              0.18, delta, carrier, mean, n)
    delta_p = sum(mode.pressure for mode in response.modes)
    ut = sum(mode.ut for mode in response.modes)
    un = sum(mode.un for mode in response.modes)
    delta_T = sum(mode.temperature for mode in response.modes)
    state = np.zeros(5*n + 1, complex)
    state[0] = delta_p / (edge.rho * edge.U**2)
    state[n] = (ut * np.cos(delta) + un * np.sin(delta)) / edge.U
    state[2*n] = (ut * np.sin(delta) - un * np.cos(delta)) / edge.U
    state[4*n] = delta_T / edge.T
    state[-1] = response.displacement / mean.lref
    rows = [n, 2*n, 4*n, 5*n]
    phase = np.exp(1j * (incident_alpha - carrier) * 0.18 / mean.lref)
    state *= phase
    derivative = 1j * (incident_alpha - carrier) * state
    np.testing.assert_allclose((L @ state + B @ derivative)[rows], rhs[rows], atol=1e-14)


def test_remap_preserves_polynomial_in_old_malik_coordinate():
    old_grid = malik_grid(10, 10, 2)
    new_grid = malik_grid(10, 12, 1)
    station = SimpleNamespace(y=new_grid.y * 0.8)
    xi = np.cos(np.pi * np.arange(11) / 10)
    q = np.tile(2 + xi**3, 5)
    a = 2 * 10 / (10 - 2 * 2)
    b = 1 + 2 * a / 10
    target = (b * station.y - a) / (station.y + a)
    np.testing.assert_allclose(_remap(q, old_grid, 1.0, station),
                               np.tile(2 + target**3, 5), atol=1e-13)
