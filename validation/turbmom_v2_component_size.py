"""Exploration, screen-grade, paper only, no data: size read by viscosity alone, component by component.   Page: reports/turbmom_ops/ideas/v2_equation_5.md.
Fourth form: C = [ln (Stokes)^(1/2), P (a.grad)].  The judge found that turning about the wall-normal axis, an exact symmetry of a channel, then causes fading next to walls.
A local first-gradient repair can't work: turning needs J u = c (grad a)^T u - (1 - c)(grad a) u beside (a.grad)u; streaks a_x(y,z) then act on streaks unless c = 0 and on cross-flow motion unless c = 1.
Here:  C = [ln Lam, a.grad] on each Cartesian component, Lam = (-Laplacian, zero at the walls)^(1/2), no pressure in it;  H = P <C^T C> P x time.
Demands written before the run, between walls unless said:
 (1) nothing varies along the flow: streamwise surroundings give exactly 0 for every swirl;   (2) uniform carrying along the wall gives 0;
 (3) turning about the wall-normal axis (stirrers of wave number e -> 0) over equal strain falls as e^2;   (for the fourth form the judge found 0.15 to 0.48 against 0.44 to 0.60; not repeated here);
 (4) |C u|^2 from 80 to 160 modes changes by less than 2% for all swirls tried;   (5) grows more slowly than l^(4/3) with the mode number l of the stirrer (10 to 60);
 (6) without walls: Ko finite, two grids within 1%; printed whatever it is, not adjusted (measured about 1.5 to 1.7, known)."""
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np  # noqa: E402
from numpy.polynomial import Legendre  # noqa: E402

y, w = np.polynomial.legendre.leggauss(1100)
NM = 640
n = np.arange(1, NM + 1) * np.pi / 2
SN, CS = np.sin(np.outer(n, y + 1)), np.cos(np.outer(n, y + 1)) * n[:, None]
lam = lambda k, m: 0.5 * np.log(k[0] ** 2 + k[1] ** 2 + n[:m] ** 2)


def swirl(k, i, j, c):
    """solenoidal, no slip: wall-normal velocity (1-y^2)^2 P_i, wall-normal vorticity (1-y^2) P_j; unit energy; returns (3, y)"""
    b = Legendre([2 / 3, 0, -2 / 3])
    v, e = b * b * Legendre.basis(i), b * Legendre.basis(j) * c
    k2 = k[0] ** 2 + k[1] ** 2
    dv = v.deriv()
    u = np.array([1j * (k[0] * dv(y) - k[1] * e(y)) / k2, v(y) + 0j, 1j * (k[1] * dv(y) + k[0] * e(y)) / k2])
    return u / np.sqrt((np.abs(u) ** 2 * w).sum())


def C(u, a, k, p, m):
    """coefficients of C u in m modes, each component"""
    f = (u * w) @ SN[:m].T
    g = f * lam(k, m)
    conv = lambda c, u0=None: 1j * (k[0] * a[0] + k[1] * a[2]) * (c @ SN[:m] if u0 is None else u0) + a[1] * (c @ CS[:m])
    return lam(k + p, m) * ((conv(f) * w) @ SN[:m].T) - (conv(g) * w) @ SN[:m].T


sq = lambda c: (np.abs(c) ** 2).sum()
k, p = np.array([1.0, 2.0]), np.array([1.5, -3.0])
k0, p0 = np.array([0.0, 2.0]), np.array([0.0, -3.0])
us = [(0, 0, 1.0), (2, 3, 5.0), (6, 7, 5.0), (14, 15, 20.0)]
a0 = swirl(p0, 1, 2, 5.0) * np.array([1, 0, 0])[:, None]
print("(1) streaks tear nothing:", "holds" if max(sq(C(swirl(k0, *s), a0, k0, p0, 160)) for s in us) == 0 else "FAILS")
one = np.array([1.0, 0, 0.5])[:, None] * np.ones(len(y))
print("(2) uniform carrying:", "holds" if max(sq(C(swirl(k, *s), one, k, 0 * p, 160)) for s in us) < 1e-20 else "FAILS")


def linear(G, u, e):
    """a = G (x, z) made from waves +-e along x and z"""
    t = 0
    for j in range(2):
        q = e * np.eye(2)[j]
        a = np.array([G[0][j], 0, G[1][j]])[:, None] * np.ones(len(y))
        t = t + (C(u, a, k, q, 160) - C(u, a, k, -q, 160)) / (2 * e)
    return np.sqrt(sq(t))


r = np.array([[linear([[0, 1], [-1, 0]], swirl(k, *s), e) / linear([[0, 1], [1, 0]], swirl(k, *s), e) for e in (1e-1, 1e-2)] for s in us])
print("(3) turning over strain, worst swirl, stirrer e = 0.1, 0.01: %.1e %.1e:" % tuple(r.max(0)), "holds" if (r[:, 1] < r[:, 0] / 50).all() else "FAILS")
a = swirl(p, 1, 2, 5.0)
S = np.array([[sq(C(swirl(k, *s), a, k, p, m)) for m in (40, 80, 160, 320, 640)] for s in us])
for s, v in zip(us, S):
    print("(4) swirl %2d: 40, 80, 160, 320, 640 modes: " % s[0] + " ".join("%8.4f" % x for x in v))
wst = np.abs(S[:, 2] / S[:, 1] - 1).max()
print("    worst change 80 to 160: %.2f%%:" % (100 * wst), "holds" if wst < 0.02 else "FAILS")
ls = np.arange(10, 61, 2)
g = [sq(C(swirl(k, *us[1]), swirl(p, l, l + 1, 1.0 * l), k, p, 320)) for l in ls]
sl = np.polyfit(np.log(ls), np.log(g), 1)[0]
print("(5) growth with the stirrer's mode number l^%.2f:" % sl, "holds" if sl < 4 / 3 else "FAILS")

FLUX = 0.3433 / 1.3428 ** 2


def ko(N):
    """as in turbmom_v2_plain_carrying, sum over directions now 2 s^2 (no projection of the result)"""
    x, wx = np.polynomial.legendre.leggauss(N)
    x, wx = (x + 1) / 2, wx / 2
    tot = 0
    for inv in (False, True):
        t, dt = x ** 3, 3 * x ** 2 * wx
        pp, dp = (1 / t, dt / t ** 2) if inv else (t, dt)
        c, dc = -1 + 2 * x ** 3, 6 * x ** 2 * wx
        Q, D = np.meshgrid(pp, c, indexing="ij")
        q = np.sqrt(1 + Q * Q + 2 * Q * D)
        tot += (np.outer(dp, dc) / 2 * Q ** (-5 / 3) * (1 - D * D) * np.log(q) ** 2 / (1 + Q ** (2 / 3) + q ** (2 / 3))).sum()
    return (tot / FLUX ** 2) ** (1 / 3)


K = [ko(N) for N in (64, 128)]
print("(6) OUTPUT, nothing put in: Kolmogorov constant Ko = %.3f (coarse %.3f):" % (K[1], K[0]), "converged" if abs(K[0] / K[1] - 1) < 0.01 else "NOT converged")
