"""The optional C++ backend of flow3d_rans (flow3d_fast) against the Python path, on small random problems."""
import shutil

import numpy as np
import pytest

from turbmom import flow3d_rans as FR
from turbmom.rolls import QCR_FLOOR, b_model

pytestmark = pytest.mark.skipif(shutil.which("g++") is None, reason="no C++ compiler")


def _solver(nx=1, backend=None, threads=1, model="rdt2"):
    p = FR.RansParams(nx=nx, ny=25, nz=12, Lx=2 * np.pi, Lz=np.pi, Re=500.0, dt=0.01, model=model, flow="channel",
                      Px=1.0, c_qcr=0.3 if model == "qcr" else None)
    return FR.Solver(p, backend=backend, threads=threads)


@pytest.mark.parametrize("nx", [1, 4])
def test_columns_match_lapack(nx):
    S, T = _solver(nx, "python"), _solver(nx, "cpp", 2)
    rng = np.random.default_rng(0)
    sh = S._pshape()
    dg = 100 + 50 * rng.random(sh); G = 1e-2 * (1 + rng.random(sh)); c1 = 0.1 * rng.standard_normal(sh)
    c0 = rng.standard_normal(sh); rhs = rng.standard_normal(sh)
    for rows, vals in ((S.k_rows, 0.0), (S.om_rows, S.lam_rows)):
        a = S._columns(dg, G, c1, c0, rhs, rows, vals)
        b = T._columns(dg, G, c1, c0, rhs, rows, vals)
        assert np.max(np.abs(a - b)) <= 1e-12 * np.max(np.abs(a))


@pytest.mark.parametrize("model", ["boussinesq", "qcr", "rdt2"])
def test_stress_matches_b_model(model):
    from turbmom import flow3d_fast as FF
    rng = np.random.default_rng(1)
    A = rng.standard_normal((7, 5, 3, 3)); om = 1 + rng.random((7, 5)); k = rng.random((7, 5))
    b = b_model(model, A, om, 0.3)
    o = FF.stress(model, A, om, k, 0.3, QCR_FLOOR, ("R", "b", "bA", "pc", "P"), threads=3)
    R = 2 * k[..., None, None] * (b + np.eye(3) / 3)
    assert np.allclose(o["b"], b, rtol=0, atol=1e-14 * np.max(np.abs(b)))
    assert np.allclose(o["R"], R, rtol=0, atol=1e-14 * np.max(np.abs(R)))
    assert np.allclose(o["bA"], np.einsum("...ij,...ij->...", b, A), rtol=1e-12, atol=1e-12)
    assert np.allclose(o["P"], -np.einsum("...ij,...ij->...", R, A), rtol=1e-12, atol=1e-12)
    assert np.allclose(o["pc"], -2 * np.einsum("...ij,...ij->...", b + np.eye(3) / 3, A), rtol=1e-12, atol=1e-12)


def test_transforms_bit_identical_nx1():
    S, T = _solver(1, "python"), _solver(1, "cpp")
    X = np.random.default_rng(2).standard_normal(S._pshape())
    Xh = S.to_spectral(X)
    assert np.array_equal(T.to_spectral(X), Xh)
    assert np.array_equal(T.to_physical(Xh), S.to_physical(Xh))


def test_threads_do_not_change_results():
    S1, S3 = _solver(1, "cpp", 1), _solver(1, "cpp", 3)
    rng = np.random.default_rng(3)
    N = S1.N
    y = S1.y
    vh = np.zeros((N + 1, S1.nkz, S1.nkx), complex)
    vh[:, 1, 0] = 1e-2 * (1 - y**2) ** 2
    vh[:, -1, 0] = np.conj(vh[:, 1, 0])
    k = 1e-2 * (1 - y**2) + 1e-3 * rng.random(N + 1); om = 10 + rng.random(N + 1)
    s1 = S1.state_from_modes(vh, U=0.5 * 500 * (1 - y**2) * 0.05, k=k, om=om)
    s3 = s1.copy()
    for _ in range(5):
        S1.step(s1); S3.step(s3)
    assert all(np.array_equal(a, b) for a, b in zip(s1.arrays().values(), s3.arrays().values()))


def test_default_backend_is_python(monkeypatch):
    monkeypatch.delenv("TURBMOM_FLOW3D_BACKEND", raising=False)
    assert _solver().backend == "python"
    monkeypatch.setenv("TURBMOM_FLOW3D_BACKEND", "cpp")
    assert _solver().backend == "cpp"
