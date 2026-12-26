"""The fast partner sum against closed forms: convolutions of Gaussians, all parities, phases, and the C++ products against numpy."""
import numpy as np
import pytest

from turbmom.pair_sum import Axis, PairSum, products, vector_sum


@pytest.fixture(scope="module")
def ps():
    return PairSum(Axis(14, 50.0, 28, slide=60))


def gauss(ps, a, side):
    """exp(-(kx^2 + kz^2)/a) times (1 + 0.3 i kx) and, for side -1, i kz: so that f(-k) = conj f(k), as for every real field"""
    x, z = ps.ax.k[:, None, None], ps.az.k[None, None, :]
    return np.exp(-(x**2 + z**2) / a) * (1 + 0.3j * x) * (1j * z if side < 0 else 1)


def exact(ps, a, b, sa, sb):
    p, w = np.polynomial.legendre.leggauss(200)
    p, w = 40 * p, 40 * w
    f = lambda c, k: np.exp(-(k**2) / c)
    k = ps.ax.k[:, None]
    X = (w * f(a, p) * (1 + 0.3j * p) * f(b, k - p) * (1 + 0.3j * (k - p))).sum(1)
    Z = (w * f(a, p) * (1j * p if sa < 0 else 1) * f(b, k - p) * (1j * (k - p) if sb < 0 else 1)).sum(1)
    return np.outer(X, Z)


@pytest.mark.parametrize("sa, sb", [(1, 1), (1, -1), (-1, 1), (-1, -1)])
@pytest.mark.parametrize("kind", ["C", "G"])
def test_gaussians(ps, sa, sb, kind):
    a, b = 9.0, 30.0
    got = ps.backward(ps.forward(gauss(ps, a, sa), "C", sa) * ps.forward(gauss(ps, b, sb), kind, sb), kind, sa * sb)[:, 0]
    ref = exact(ps, a, b, sa, sb)
    assert abs(got - ref).max() < 0.01 * abs(ref).max()


def test_products_against_numpy():
    g = np.random.default_rng(0)
    c, h = ([g.normal(size=(3, 5, 7)) for _ in range(m)] for m in (9, 18))
    for a, b in zip(products(c, h), products(c, h, plain=True)):
        assert np.allclose(a, b, rtol=1e-12, atol=1e-12)


def test_drifting_fields(ps):
    """averages and a flat memory carried over a distance X: right with the drift taken out, wrong with it left in"""
    X, a, b = 0.8, 9.0, 300.0
    drift = np.exp(-1j * ps.ax.k * X)[:, None, None]
    C, G = np.zeros((9, 14, 1, 14), complex), np.zeros((18, 14, 1, 14), complex)
    C[0], G[0] = gauss(ps, a, 1) * drift, gauss(ps, b, 1) * drift  # C_uu and the answer of u to a flux uu
    ref = 4 * exact(ps, a, b, 1, 1) * drift[:, 0]  # loss of flux uu: 2 (C_uu g_u,uu + C_uu g_u,uu)
    miss = [abs(vector_sum(ps, C, G, shift=s)[1][0, :, 0] - ref).max() / abs(ref).max() for s in (np.array([X]), None)]
    assert miss[0] < 0.01 < 0.05 < miss[1]
