"""Exploration, screen-grade, paper only, no data: the tearing operator M u = Q (a.grad) u between two walls.   Page: reports/turbmom_ops/ideas/v2_equation_2.md, choice h and the claim "H vanishes at the wall".
Fixed by geometry: the fields orthogonal to every solenoidal field without flow through the wall are exactly the gradients, so Q f = grad(phi) with  div grad phi = div f,  d phi/dy = f_y at the
wall (= 0 here, since a and u vanish there).  So the squeezing motion needs no boundary choice.
One wave k moved by one wave p, result q = k + p; no slip for both; a and u are smooth made-up fields.  Everything is a polynomial in y, solved by Chebyshev points.
Demands written before the run: (1) Q f is orthogonal to solenoidal no-flow fields (1e-8);  (2) a uniform a along the wall gives M u = 0 (1e-8);  (3) claim on the page: the fading H u = M^T M u,
relative to u, goes to zero at the wall.  Tested by the wall-normal vorticity of M^T M u against that of u for y -> 0, averaged over 200 random a: slope of the ratio in ln y clearly above 0."""
import numpy as np
from numpy.polynomial import chebyshev as T

rng = np.random.default_rng(4)
N = 64
x = np.cos(np.pi * np.arange(N + 1) / N)
ca = np.r_[2, np.ones(N - 1), 2] * (-1) ** np.arange(N + 1)
X = np.tile(x, (N + 1, 1)).T
D = np.outer(ca, 1 / ca) / (X - X.T + np.eye(N + 1))
D -= np.diag(D.sum(1))
wall = T.poly2cheb([1, 0, -1])
xq, wq = np.polynomial.legendre.leggauss(N)


def smooth(kx, kz, noslip=True):
    """random solenoidal field of a wave: from v and the wall-normal vorticity"""
    a, b = rng.normal(size=(2, 6)) + 1j * rng.normal(size=(2, 6))
    fv = T.chebmul(T.chebmul(wall, wall) if noslip else wall, a)
    fe = T.chebmul(wall, b) if noslip else b
    v, dv, eta = T.chebval(x, fv), T.chebval(x, T.chebder(fv)), T.chebval(x, fe)
    k2 = kx * kx + kz * kz
    return np.array([1j * (kx * dv - kz * eta) / k2, v, 1j * (kz * dv + kx * eta) / k2])


def move(a, u, k):
    """(a.grad) u for wave k of u"""
    return 1j * k[0] * a[0] * u + a[1] * (u @ D.T) + 1j * k[1] * a[2] * u


def Q(f, k):
    k2 = k[0] ** 2 + k[1] ** 2
    A = (D @ D - k2 * np.eye(N + 1)).astype(complex)
    b = 1j * k[0] * f[0] + D @ f[1] + 1j * k[1] * f[2]
    A[0], A[-1], b[0], b[-1] = D[0], D[-1], f[1][0], f[1][-1]
    phi = np.linalg.solve(A, b)
    return np.array([1j * k[0] * phi, D @ phi, 1j * k[1] * phi])


def dot(f, g):
    val = lambda h: np.array([T.chebval(xq, T.chebfit(x, r, N)) for r in h])
    return (wq * (val(f).conj() * val(g)).sum(0)).sum()


k, p = np.array([1.0, 2.0]), np.array([1.5, -3.0])
u, a = smooth(*k), smooth(*p)
f = move(a, u, k)
g = Q(f, k + p)
s = smooth(*(k + p), noslip=False)
print("(1) squeezing part orthogonal to solenoidal no-flow fields:", bool(abs(dot(s, g)) < 1e-8 * np.sqrt(abs(dot(s, s) * dot(g, g)))))
flat = np.array([np.ones(N + 1), np.zeros(N + 1), np.ones(N + 1)]) + 0j
c = move(flat, u, k)
print("(2) uniform carrying makes no squeezing:", bool(np.sqrt(abs(dot(Q(c, k), Q(c, k)) / dot(c, c))) < 1e-8))
# (3)  M^T g = -P (a*.grad) g;  its wall-normal vorticity needs no projection
ys = np.array([3e-3, 1e-2, 3e-2])
vort = lambda h: 1j * k[1] * h[0] - 1j * k[0] * h[2]
at = lambda h: T.chebval(1 - ys, T.chebfit(x, h, N))
total = 0
for _ in range(200):
    a = smooth(*p)
    total = total - vort(move(a.conj(), Q(move(a, u, k), k + p), k + p)) / 200
ratio = np.abs(at(total) / at(vort(u)))
slope = np.polyfit(np.log(ys), np.log(ratio), 1)[0]
print("(3) fading of the wall-normal vorticity relative to itself, at y = 0.003, 0.01, 0.03 of the half width, in units of its value at 0.03:", " ".join("%.2f" % v for v in ratio / ratio[-1]))
print("    slope %.2f: the claim" % slope, "holds" if slope > 0.3 else "is WRONG: the rate doesn't vanish at the wall")
