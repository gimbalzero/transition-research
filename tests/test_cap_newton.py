"""The cap by Newton steps: certified least change on made-up matrices, one motion against its closed form, nothing done where nothing is needed."""
import numpy as np

from turbmom.cap_newton import cap


def test_certified_and_exact():
    g = np.random.default_rng(3)
    for n in (6, 20):
        r = np.exp(-0.5 * np.arange(n))
        z = g.normal(size=(n, 2 * n)) + 1j * g.normal(size=(n, 2 * n))
        A = np.sqrt(r)[:, None] * z / np.sqrt(4 * n) * 1.2
        S = A @ A.conj().T
        M, ok, V, _ = cap(r, S, 1e-9)
        assert ok
        assert np.linalg.eigvalsh(np.diag(r) - M @ S @ M)[0] > -1e-8
        assert 0 < np.linalg.eigvalsh(M)[0] and np.linalg.eigvalsh(M)[-1] < 1 + 1e-10
    r, s = np.array([1.0, 0.3, 0.1]), np.array([4.0, 0.2, 0.1])
    M, ok, _, _ = cap(r, np.diag(s) + 0j, 1e-10)
    assert ok and np.allclose(M, np.diag([0.5, 1, 1]), atol=1e-5)


def test_too_few_steps_is_not_certified():
    r = np.exp(-0.5 * np.arange(12))
    g = np.random.default_rng(1)
    A = np.sqrt(r)[:, None] * (g.normal(size=(12, 24)) + 1j * g.normal(size=(12, 24))) / 5
    assert not cap(r, A @ A.conj().T, 1e-9, most=2)[1]
