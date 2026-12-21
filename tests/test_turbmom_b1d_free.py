"""Short checks of the B1D free-shear solver (src/turbmom/b1d_free.py).  No turbulence-model S is shown."""
import math

from turbmom import b1d_free as free

G = 0.003
TRY = dict(tol=1e-10, cfl=1.0, maxit=600)


def test_plane_jet_constant_eddy_viscosity():
    layer = free.Layer("plane_jet", "lam", 0.9, 1600)
    layer.frozen = G
    U, g, edge = layer.start(1.0)
    assert layer.newton(U, g, edge, **TRY)[0]
    assert abs(layer.measure(U)[0] / (math.acosh(math.sqrt(2)) * math.sqrt(4 * G)) - 1) < 1e-4


def test_plane_wake_constant_eddy_viscosity():
    layer = free.Layer("plane_wake", "lam", 7.0, 1600)
    layer.frozen = G
    U, g, edge = layer.start(1.0)
    g["S"] = 2 * G * math.log(2) * 1.3
    assert layer.newton(U, g, edge, **TRY)[0]
    assert abs(g["S"] / (2 * G * math.log(2)) - 1) < 1e-4


def test_sa_plane_jet_reaches_a_turbulent_solution():
    run = free.FreeRun("plane_jet", "sa", 1.0, lambda s: 1e-3 * abs(s)).run().refine()
    assert run.status == "turbulent"
