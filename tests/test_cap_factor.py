"""The cap in factors: certified in every motion's own size, also with a motion of energy 1e-12, and the same as the present cap."""
import numpy as np
from scipy.linalg import expm

from turbmom import cap_factor, cap_newton

H = lambda a: a.conj().T


def start(n, low, seed):
    rng = np.random.default_rng(seed)
    X = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2 * n)
    return np.sqrt(np.geomspace(1, low, n)), expm(0.8 * X - 0.3 * np.eye(n))


def test_certified_down_to_weak_motions():
    for low in (1e-4, 1e-12):
        for seed in range(3):
            a, E = start(6, low, seed)
            B = E * a
            K, D, ok, (room, price, gap), _ = cap_factor.cap(a, B)
            assert ok and room > -1e-8 and price < 1e-8 and gap < 1e-3
            assert np.linalg.norm(K, 2) < 1 + 1e-8 and np.linalg.eigvalsh(D)[0] > -1e-15
            S = B @ H(B)
            M, sure, _, _ = cap_newton.cap(a ** 2, (S + H(S)) / 2, 1e-14)
            assert sure and (np.linalg.norm(M @ B - a[:, None] * K, axis=1) / a).max() < 1e-5
            assert np.linalg.norm(cap_factor.memory(a, D, np.eye(6)) - M) < 1e-6


def test_nothing_is_cut_where_there_is_room():
    a, _ = start(5, 1e-8, 0)
    K, D, ok, _, _ = cap_factor.cap(a, 0.5 * np.diag(a))
    assert ok and np.abs(K - 0.5 * np.eye(5)).max() < 1e-6


def test_quick_way_gives_the_same():
    for low in (1e-4, 1e-12):
        a, E = start(8, low, 1)
        K, D, ok, _, _ = cap_factor.cap(a, E * a)
        K2, D2, ok2, _, _ = cap_factor.cap_quick(a, E * a)
        assert ok and ok2 and np.abs(K - K2).max() < 1e-5


def test_block_in_any_frame():
    rng = np.random.default_rng(4)
    a, E = start(6, 1e-8, 2)
    U, W = (np.linalg.qr(rng.normal(size=(6, 6)) + 1j * rng.normal(size=(6, 6)))[0] for _ in range(2))
    T, M, cert = cap_factor.cap_block(3 * (U * a) @ W, 3 * U @ (E * a) @ W)
    T0, M0, cert0 = cap_factor.cap_block(np.diag(a).astype(complex), E * a)
    assert cert["ok"] and cert0["ok"]
    assert np.abs(T - 3 * U @ T0 @ W).max() < 1e-9 and np.abs(M - U @ M0 @ H(U)).max() < 1e-7
    assert np.abs(M @ (3 * U @ (E * a) @ W) - T).max() < 1e-9
    assert np.abs(cap_factor.cap_block(np.diag(a), 0.5 * np.diag(a))[1] - np.eye(6)).max() < 1e-9          # nothing cut
