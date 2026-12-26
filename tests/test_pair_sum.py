"""The fast partner sum against closed forms: convolutions of Gaussians, all parities, phases, and the C++ products against numpy."""
import numpy as np
import pytest

from turbmom.pair_sum import Axis, PairSum, products, vector_sum


@pytest.fixture(scope="module")
def ps():
    return PairSum(Axis(14, 50.0, 28, slide=60))


def gauss(ps, a, side):
    """exp(-(kx^2 + kz^2)/a) times (1 + 0.3 i kx) and, for side -1, kz"""
    x, z = ps.ax.k[:, None, None], ps.az.k[None, None, :]
    return np.exp(-(x**2 + z**2) / a) * (1 + 0.3j * x) * (z if side < 0 else 1)


def exact(ps, a, b, sa, sb):
    p, w = np.polynomial.legendre.leggauss(200)
    p, w = 40 * p, 40 * w
    f = lambda c, k: np.exp(-(k**2) / c)
    k = ps.ax.k[:, None]
    X = (w * f(a, p) * (1 + 0.3j * p) * f(b, k - p) * (1 + 0.3j * (k - p))).sum(1)
    Z = (w * f(a, p) * (p if sa < 0 else 1) * f(b, k - p) * ((k - p) if sb < 0 else 1)).sum(1)
    return np.outer(X, Z)


@pytest.mark.parametrize("sa, sb", [(1, 1), (1, -1), (-1, 1), (-1, -1)])
@pytest.mark.parametrize("kind", ["C", "G"])
def test_gaussians(ps, sa, sb, kind):
    a, b = 9.0, 30.0
    got = ps.backward(ps.forward(gauss(ps, a, sa), "C", sa) * ps.forward(gauss(ps, b, sb), kind, sb), kind, sa * sb)[:, 0]
    ref = exact(ps, a, b, sa, sb)
    assert abs(got - ref).max() < 0.01 * abs(ref).max()


def test_products_and_shift(ps):
    g = np.random.default_rng(0)
    c, h = ([g.normal(size=(3, 5, 7)) for _ in range(m)] for m in (9, 18))
    for a, b in zip(products(c, h), products(c, h, plain=True)):
        assert np.allclose(a, b, rtol=1e-12, atol=1e-12)
    from turbmom.pair_sum import SIDE_C, SIDE_G
    C, G = np.array([gauss(ps, 9.0, s) for s in SIDE_C]), np.array([gauss(ps, 30.0, s) for s in SIDE_G])
    plain, moved = vector_sum(ps, C, G), vector_sum(ps, C, G, shift=np.array([0.3]))
    for a, b in zip(plain, moved):
        assert abs(a - b).max() < 0.01 * abs(a).max()
