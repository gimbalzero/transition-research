"""Exploration, screen-grade, paper only: the cards of Birgit (e5ea2e9) and Dragan (6ee24be) through the fixed memory tests (turbmom_v2_memory_bench.py, unchanged since 8023430b).
Written from the cards' equations, not from their programs.  All variants the cards list.  Results: reports/turbmom_ops/pieces/memory/cards_1.md"""
import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline

import turbmom_v2_memory_bench as m

W2, WS = 9 / 16, 0.503                          # wave growth over strain: weak strain (exact), and at round turbulence's strain (Birgit's computation)


def below(k, y):
    """int_0^k y dln k, power law between points and below the first"""
    r = np.diff(np.log(y)) / np.diff(np.log(k))
    part = np.where(np.abs(r) < 1e-9, y[1:] * np.diff(np.log(k)), np.diff(y) / np.where(np.abs(r) < 1e-9, 1, r))
    return np.concatenate([[0], np.cumsum(part)]) + 0.75 * y[0]


class Strain(m.Rate):
    """mu = lam (int_0^(c k) p^2 E dp)^(1/2)"""

    def __init__(self, name, lam, cut=1.0, own=False):
        self.name, self.lam, self.cut, self.own = name, lam, cut, own

    def rate(self, box, E):
        L = np.log(box.k)
        Q = below(box.k, box.k ** 3 * np.maximum(E, 1e-200))
        x = L + np.log(self.cut)
        out = np.exp(np.interp(x, L, np.log(Q)))
        out = np.where(x < L[0], Q[0] * np.exp(4 / 3 * (x - L[0])), out)
        if box.visc == 0 and self.cut > 1:                                  # endless range: the power law goes on above the last point
            out = np.where(x > L[-1], Q[-1] * np.exp(4 / 3 * (x - L[-1])), out)
        return self.lam * np.sqrt(out)

    def tilt(self, box, E):
        """A1 only.  d(mu^2) = (u.G.u) int p^2 E (2 A/21 + 2 B/105)/r dp: the lopsided neighbours enter at first order.  The mean flow's own (n.S.n)^2 is second order"""
        if not self.own:
            return None
        k, n = box.k, len(box.k)
        L = np.log(k)
        I = CubicSpline(L, np.eye(n) * (k ** 3 * E)).antiderivative()
        J = np.array([I(x) for x in np.minimum(L + np.log(self.cut), L[-1])]) * (np.arange(n)[:, None] >= 0)
        J[L + np.log(self.cut) < L[0]] = 0
        s = self.lam ** 2 / (2 / 15) / (2 * np.maximum(self.rate(box, E), 1e-300))
        return np.zeros(n), s[:, None] * np.concatenate([J * 2 / 21, J * 2 / 105], 1)


class Fading(m.Rate):
    """Dragan A2: 1/mu = time at which the variance of ln k is 1, neighbours' strain fading at their own mu"""
    name = "Dragan A2, neighbours fade"

    def rate(self, box, E):
        k = box.k
        ds = 2 / 15 * box.k ** 3 * np.maximum(E, 1e-200)
        g = lambda w: np.where(w > 1e-4, (w - 1 + np.exp(-w)) / np.maximum(w, 1e-4) ** 2, 0.5 - w / 6)
        mu = np.sqrt(2 / 15 * below(k, k ** 3 * np.maximum(E, 1e-200)))
        for _ in range(200):
            y = ds[None] * 2 * g(mu[None] / mu[:, None])                    # row k, column p
            low = [below(k[:j + 1], y[j, :j + 1])[-1] if j else 0.75 * y[0, 0] for j in range(len(k))]
            new = box.tidy(np.sqrt(np.array(low)))
            off = np.abs(np.log(new / mu)).max()
            mu = new
            if off < 1e-10:
                break
        return mu


def angular_check():
    """the two averages behind tilt, by quadrature"""
    c, w = np.polynomial.legendre.leggauss(20)
    f = 2 * np.pi * np.arange(16) / 16
    p = np.stack([np.outer(np.sqrt(1 - c * c), np.cos(f)), np.outer(np.sqrt(1 - c * c), np.sin(f)), np.repeat(c[:, None], 16, 1)], -1).reshape(-1, 3)
    w = np.repeat(w, 16) / 32
    G, n = np.array([[0.3, 0.2, -0.5], [0.2, 0.4, 0.1], [-0.5, 0.1, -0.7]]), np.array([0, 0, 1.0])
    P = m.ws.proj(p)
    s = np.einsum("ni,ij,nj->n", p, G, p)
    a = (w * p[:, 2] ** 2 * (P @ (2 * G) @ P)[:, 2, 2]).sum() / G[2, 2]
    b = (w * p[:, 2] ** 2 * P[:, 2, 2] * s).sum() / G[2, 2]
    return abs(a - 2 / 21) + abs(b - 2 / 105)


def eigen(n=200000):
    """Dragan B1: largest real part of the eigenvalues of a Gaussian round gradient with <S:S> = 1: mean and rms.  Own sampling"""
    g = np.random.default_rng(11).normal(size=(n, 3, 3))
    tr = np.trace(g, axis1=1, axis2=2)[:, None, None] * np.eye(3) / 3
    S, O = (g + g.transpose(0, 2, 1)) / 2 - tr, (g - g.transpose(0, 2, 1)) / 2
    a = S / np.sqrt(5) + O / np.sqrt(3)                                     # <S:S> = 5 and <O:O> = 3 for unit entries; equal in round incompressible flow
    r = np.maximum(np.linalg.eigvals(a).real.max(1), 0)
    return r.mean(), np.sqrt((r * r).mean())


def drain(a):
    """Birgit A: flux 2 sigma(k) int_k^inf E, sigma = a (Q/5)^(1/2).  Closed: Q as the variable, k^2 = b Q^(3/2)/(1/2 + Q), b = 2 a/5^(1/2), the range ends at Q = 1/2.
    Stress: each size fed at the exact rapid rate, lost at 2 sigma, from zero, S t = 2"""
    b = 2 * a / 5 ** 0.5
    Ko = (1 / (1.5 * b * 0.75 ** 0.5)) ** (2 / 3)
    S = 6 * np.sqrt(30) / 14 * quad(lambda Q: b * Q ** 1.5 / (0.5 + Q), 0, 0.5)[0] / 0.5 ** 1.5
    k = np.arange(4, 17) * m.ETA
    rate = b * np.sqrt(0.75 * Ko) * k ** (2 / 3)
    part = Ko * k ** (2 / 3) / rate * (1 - np.exp(-rate * 2 / (m.SHEAR * m.TAU)))
    n = -11 / 3
    return Ko, S, (part * (7 + n) / 15).mean(), (-part * (1 + n) / 15).mean()


if __name__ == "__main__":
    k = np.geomspace(0.01, 5, 30)
    x = np.abs(below(k, k ** (4 / 3)) / (0.75 * k ** (4 / 3)) - 1).max()
    b = m.Endless(Strain("check: 0.45", 0.45), "fine")
    print("integral of a power law off by %.0e; lambda 0.45 gives Ko %.3f, the bench's own classical closure 1.614" % (x, m.constant(b.rule, "fine")[0]))
    print("averages behind the change of A1 under shear, off by %.0e" % angular_check())
    lb = eigen()
    print("B1: largest eigenvalue, mean %.3f, rms %.3f (card 0.414, 0.498)" % lb)
    held = {g: m.Shear(m.Bench(None, g)) for g in m.GRIDS}                  # same sizes for every rule: geometry once, shared by the workers

    def shared(b):
        s = held["fine" if len(b.k) == m.GRIDS["fine"][0] else "coarse"]
        s.b = b
        return s
    m.Shear = shared
    a1 = np.sqrt(2 / 15)
    print("Birgit A, direct drain: not a triad time; closed form, endless Reynolds number")
    for name, a in (("rms strain, 9/16", W2), ("rms strain, 0.503", WS), ("mean strain, 9/16", 0.886 * W2), ("mean strain, 0.503", 0.886 * WS)):
        x = drain(a)
        print("  %-22s" % name + "  ".join("%s %.3f %s" % (t, v, "holds" if lo <= v <= hi else "FAILS") for t, v, lo, hi in zip(("Ko", "-S", "C1", "C2"), x, (1.45, 0.52, 0.44, 0.12), (1.79, 0.62, 0.76, 0.28))))
    m.run(Strain("Birgit B, sigma, 9/16", W2 / 5 ** 0.5), Strain("Birgit B, sigma, 0.503", WS / 5 ** 0.5), Strain("Birgit B, 2 sigma, 9/16", 2 * W2 / 5 ** 0.5), Strain("Birgit B, 2 sigma, 0.503", 2 * WS / 5 ** 0.5),
          Strain("Dragan A1, as written", a1, own=True), Strain("Dragan A1, mean modulus", a1 * np.sqrt(2 / np.pi), own=True), Strain("Dragan A1, doubling", a1 / np.log(2), own=True),
          Strain("Dragan A1, cut at k/2", a1, 0.5, True), Strain("Dragan A1, cut at 2k", a1, 2.0, True), Fading(), Strain("Dragan B1, mean", lb[0]), Strain("Dragan B1, rms", lb[1]))
