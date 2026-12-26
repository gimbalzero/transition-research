"""The plane-channel simulation: transforms, energy exchange, trio weights, a known unstable wave, saved progress."""
import itertools

import numpy as np
import pytest

from turbmom.chdns import Channel


def rough(frame=0.0, seed=0):
    r = np.random.default_rng(seed)
    s = Channel(150, 4, 2, 5, 7, 24, frame=frame)
    for c in (s.a, s.b):
        c[:] = r.standard_normal(c.shape) + 1j * r.standard_normal(c.shape)
        c[:, 0, 0] = 0
        c[:, 8:, 0] = np.conj(c[:, 1:8, 0][:, ::-1])
    s.U[:], s.W[:] = r.standard_normal((2, s.ne))
    return s


def energy_rate(s, H):
    """work of the force H on the flow, and the size of its parts"""
    N = [np.zeros_like(s.a), np.zeros_like(s.b)]
    f = s.project(H, N)
    w = s.weight / np.where(s.k2 == 0, 1, s.k2)
    parts = [w * (np.conj(c) * n).real for c, n in zip((s.a, s.b), N)]
    return sum(p.sum() for p in parts) + s.U @ f[0] + s.W @ f[1], sum(np.abs(p).sum() for p in parts)


def brute(s, f):
    """amplitudes -> values with numpy's transforms"""
    g = np.zeros((s.nq, s.Mz, s.Mx // 2 + 1), complex)
    g[:, s.l % s.Mz, : s.nx] = f
    return np.fft.irfft(np.fft.ifft(g, axis=1), n=s.Mx, axis=2) * s.Mx * s.Mz


def test_product_and_divergence_against_numpy():
    s = rough(frame=3.0)
    u, o = s.synth()
    dv = np.tensordot(s.basis.dpsi, s.a, (1, 0))
    assert np.abs(1j * s.kx * u[0] + dv + 1j * s.kz[:, None] * u[2]).max() < 1e-13
    s.cross(u, o, s.H)
    P, Q = [brute(s, f) for f in u], [brute(s, f) for f in o]
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3
        h = np.fft.fft(np.fft.rfft(P[j] * Q[k] - P[k] * Q[j], axis=2), axis=1)[:, s.l % s.Mz, : s.nx] / s.Mx / s.Mz
        assert np.abs(h - s.H[i]).max() < 1e-12
    assert np.abs(s.to_physical(u[0]) - P[0]).max() < 1e-12


def test_energy_is_conserved_with_any_trio_weights():
    s = rough()
    s.synth()
    s.cross(s.uh, s.oh, s.H)
    exact = s.H.copy()
    e, size = energy_rate(s, exact)
    assert abs(e) < 1e-12 * size
    cls = np.where(s.k2 == 0, 0, np.where(s.k2 < 60, 1, np.where(s.k2 < 200, 2, 3)))
    s.set_classes(cls, np.ones((4, 4, 4)))
    s.cross(s.uh, s.oh, s.H)
    assert np.abs(s.H - exact).max() < 1e-12
    w = np.random.default_rng(1).random((4, 4, 4))
    s.set_classes(cls, sum(w.transpose(p) for p in itertools.permutations(range(3))))
    s.cross(s.uh, s.oh, s.H)
    e, size = energy_rate(s, s.H)
    assert abs(e) < 1e-12 * size and np.abs(s.H - exact).max() > 1
    with pytest.raises(ValueError):
        s.set_classes(cls, w)


def test_laminar_flow_and_unstable_wave():
    """Orszag 1971: Re 10000, wave number 1, c = 0.23752649 + 0.00373967 i"""
    import scipy.linalg as sl
    Re = 10000.0
    s = Channel(Re, 2 * np.pi, np.pi, 2, 1, 48, push=2 / Re, frame=0.3)
    s.set_mean(lambda y: 1 - y**2)
    B, U = s.basis, (1 - s.y**2)[:, None]
    M = lambda f, g: (f * s.w[:, None]).T @ g  # noqa: E731
    lap = M(B.psi, B.psi) + M(B.dpsi, B.dpsi)
    A = -(np.eye(s.nv) + 2 * M(B.dpsi, B.dpsi) + M(B.psi, B.psi)) / Re - 1j * (
        M(B.psi, U * B.psi) + M(B.dpsi, U * B.dpsi) + 2 * M(B.dpsi, s.y[:, None] * B.psi))
    lam, vec = sl.eig(A, lap)
    i = np.argmax(lam.real)
    assert abs(1j * lam[i] - (0.23752649 + 0.00373967j)) < 2e-8
    s.a[:, 0, 1] = 1e-6 * vec[:, i] / np.abs(vec[:, i]).max()
    a0 = s.a[:, 0, 1].copy()
    for _ in range(100):
        s.step(dt=0.05)
    r = np.vdot(a0, s.a[:, 0, 1]) / np.vdot(a0, a0) * np.exp(-1j * s.offset)
    assert abs(np.log(r) / s.t - lam[i]) < 1e-6
    assert np.abs(s.mean()[1] - (1 - s.y**2)).max() < 1e-10


def test_resume_gives_the_same_bits(tmp_path):
    s = Channel(150, 4, 2, 7, 7, 32, frame=5.0)
    s.set_mean(lambda y: 15 * (1 - y**8))
    s.add_noise(2.0, 1)
    for _ in range(3):
        s.step(cfl=0.7)
    s.save(tmp_path / "c.npz")
    z = Channel(150, 4, 2, 7, 7, 32, frame=5.0).load(tmp_path / "c.npz")
    for x in (s, z):
        for _ in range(3):
            x.step(cfl=0.7)
    assert np.array_equal(s.a, z.a) and np.array_equal(s.b, z.b) and np.array_equal(s.U, z.U) and s.t == z.t


def test_repeated_state_has_the_same_profiles():
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
    import chdns_tile
    s = rough(frame=3.0)
    z = chdns_tile.tile(s)
    e, r = chdns_tile.check(s, z)
    assert e < 1e-12 and r == 0
    one, two = s.to_physical(s.synth()[0][1]), z.to_physical(z.synth()[0][1])     # values repeat every half box
    assert np.abs(two - np.roll(two, z.Mx // 2, 2)).max() < 1e-12 and np.abs(two.std() - one.std()) < 1e-12
