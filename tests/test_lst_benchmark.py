"""LST verification against NASA TP-2858 (Macaraeg, Streett & Hussaini 1988), Tables I and II.

Temporal problem; lengths scaled by displacement thickness; adiabatic flat plate;
Sutherland viscosity; Pr = 0.70; Stokes hypothesis; T_e = 520 R (288.9 K).
"""
import numpy as np
import pytest

from hyptran.boundary_layer import similarity_profile
from hyptran.gas import PerfectGas
from hyptran.lst import temporal_spectrum
from hyptran.units import displacement_thickness

GAS = PerfectGas(Pr=0.70, law="sutherland_air")
TE = 520.0 / 1.8


def most_unstable(w):
    w = w[(w.real > 0) & (w.real < 2)]
    return w[np.argmax(w.imag)]


@pytest.mark.parametrize("N", [100])
def test_table_I_near_incompressible(N):
    prof = similarity_profile(1e-5, TE, None, GAS)
    d = displacement_thickness(prof)
    w = most_unstable(temporal_spectrum(prof, 2200.0, 0.2, 0.0, N=N, scale=d, ymax_factor=15.0))
    ref = 5.983575084e-2 + 4.023291203e-3j
    assert abs(w - ref) < 1e-8


@pytest.mark.parametrize("N", [120])
def test_table_II_mach45_oblique_first_mode(N):
    prof = similarity_profile(4.5, TE, None, GAS)
    d = displacement_thickness(prof)
    w = most_unstable(temporal_spectrum(prof, 10000.0, 0.6, 1.0392, N=N, scale=d, ymax_factor=15.0))
    ref = 0.496104845 + 3.764820857e-3j
    print("Mach 4.5:", w)
    assert abs(w.real - ref.real) < 1e-6
    assert abs(w.imag / ref.imag - 1) < 1e-3
