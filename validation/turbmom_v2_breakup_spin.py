"""Exploration, screen-grade, paper only, no data: how much does spin slow the break-up of eddies?
Page: reports/turbmom_ops/ideas/v2_equation.md.  Prior work by name, from memory, not re-read: Waleffe (helical waves), Cambon & Jacquin 1989 (closure with rotation).
Exact: each wave of a spinning fluid turns at s 2W cos(angle to the axis), s = +1 or -1.  Three interacting waves therefore drift out of step at 2W n.(s_k k^ + s_p p^ + s_q q^).
Assumption (the closure): the joint memory of three waves otherwise fades at m = c e^(1/3)(k^(2/3) + p^(2/3) + q^(2/3)); c = lam sqrt(3 Ko/4), Ko = 1.722 derived in the LRA and
lam = 0.4918 the value that returns this Ko (fp28).  The transfer of a triad is then multiplied by m^2/(m^2 + drift^2); averaged over all directions of a round state this is
    atan(x)/x,   x = 2W |s_k k^ + s_p p^ + s_q q^| / m.      No number is added for spin.
Computed: the energy passed down through size K, as a fraction of its value without spin, against X = 2W / (e^(1/3) K^(2/3)), e^(1/3) from the state without spin; the spectrum
is held at k^(-5/3) and round, so this is the first response to spin, not a steady state.
Demands written before the run: (a) wave formula = the classical one, every triad; (b) flux without spin = 1 within 2%; (c) spin only lowers it; (d) at fast spin it falls as 1/W."""
import itertools
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

Ko, lam = 1.722, 0.4918
c = lam * np.sqrt(0.75 * Ko)
SIGNS = [(1, a, b) for a, b in itertools.product((1, -1), repeat=2)]


def E(k):
    return Ko * k ** (-5 / 3)


def memory(k, p, q):
    return c * (k ** (2 / 3) + p ** (2 / 3) + q ** (2 / 3))


def classical(k, p, q):
    """energy given to k by p and q, times m; symmetric in p, q"""
    x, y, z = (p * p + q * q - k * k) / (2 * p * q), (k * k + q * q - p * p) / (2 * k * q), (k * k + p * p - q * q) / (2 * k * p)
    f = (x * y + z ** 3) / q * E(q) * (k * k * E(p) - p * p * E(k))
    g = (x * z + y ** 3) / p * E(p) * (k * k * E(q) - q * q * E(k))
    return (f + g) / 2


def waves(k, p, q, X=None):
    """the same from helical waves; X: spin"""
    e = [E(a) / a ** 2 for a in (k, p, q)]
    s = (k + p + q) / 2
    area = 16 * s * (s - k) * (s - p) * (s - q) / (4 * (k * p * q) ** 2)
    ck, cp, cq = ((p * p + q * q - k * k) / (2 * p * q), (k * k + q * q - p * p) / (2 * k * q), (k * k + p * p - q * q) / (2 * k * p))
    out = 0
    for a, b, d in SIGNS:
        Ck, Cp, Cq = b * p - d * q, d * q - a * k, a * k - b * p
        t = k * p * q * area * (a * k + b * p + d * q) ** 2 * Ck * (Ck * e[1] * e[2] + Cp * e[0] * e[2] + Cq * e[0] * e[1])
        if X:
            # unit vectors of a closed triangle: k^.p^ = -cos(angle opposite q), and so on
            V = np.sqrt(np.maximum(3 - 2 * (a * b * cq + a * d * cp + b * d * ck), 0))
            x = np.maximum(X * V / memory(k, p, q), 1e-9)
            t = t * np.arctan(x) / x
        out = out + t
    return out


rng = np.random.default_rng(2)
p, q = np.exp(rng.uniform(-2, 2, (2, 4000)))
k = np.abs(p - q) + rng.uniform(0.02, 0.98, 4000) * (p + q - np.abs(p - q))
A = classical(k, p, q)
B = waves(k, p, q)
N = (A * B).sum() / (B * B).sum()
print("(a) wave formula against the classical one, 4000 triads: largest difference below 1e-8 of the largest term:", bool(np.abs(A - N * B).max() < 1e-8 * np.abs(A).max()), "; factor %.4f" % N)


def flux(X, n):
    """energy passed through K = 1: gains above K from pairs below, minus gains below K from pairs above"""
    g, w = np.polynomial.legendre.leggauss(n)
    g, w = (g + 1) / 2, w / 2
    # map both ends of each range smoothly (weights vanish at the ends)
    h, dh = g ** 3 * (10 - 15 * g + 6 * g * g), 30 * g ** 2 * (1 - g) ** 2 * w
    # part 1: p, q < 1 < k < p + q;  q the smaller
    q, u, v = np.meshgrid(h, h, h, indexing="ij")
    W = dh[:, None, None] * dh[None, :, None] * dh[None, None, :]
    lo = np.maximum(q, 1 - q)
    P = lo + (1 - lo) * u
    k = 1 + (P + q - 1) * v
    one = 2 * (W * (1 - lo) * (P + q - 1) * N * waves(k, P, q, X) / memory(k, P, q)).sum()
    # part 2: k < 1 < q < p < q + k;  q = 1/r
    k, r, v = np.meshgrid(h, h, h, indexing="ij")
    q = 1 / np.maximum(r, 1e-6)
    P = q + k * v
    two = 2 * (W * q * q * k * N * waves(k, P, q, X) / memory(k, P, q)).sum()
    # no extra 1/2: classical() is the whole gain of k per ordered pair (the 1/2 of the usual formula belongs to a T defined twice as large); first run had it, demand (b) caught it
    return one - two


f0 = [flux(None, n) for n in (24, 48)]
print("(b) flux without spin over the dissipation: %.3f (coarse %.3f)" % (f0[1], f0[0]))
Xs = [0.1, 0.3, 1, 2, 3, 5, 10, 30, 100, 300]
f = {n: np.array([flux(X, n) for X in Xs]) / flux(None, n) for n in (24, 48)}
print("X = 2W/(e^(1/3)K^(2/3)) ", " ".join("%7g" % X for X in Xs))
print("passed down / no spin   ", " ".join("%7.3f" % v for v in f[48]))
print("largest change, coarse to fine grid: %.4f" % np.abs(f[48] - f[24]).max())
print("(c) only lowers:", bool((np.diff(np.r_[1, f[48]]) < 0).all()), ";  (d) slope between X = 100 and 300: %.2f" % (np.log(f[48][-1] / f[48][-2]) / np.log(3)))
