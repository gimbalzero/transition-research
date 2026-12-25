"""Exploration, screen-grade, paper only: where exact motion, a long memory and non-negative averages collide.  Page with the test, pushed before the results:
reports/turbmom_ops/pieces/exact_motion/page.md (test 1)."""
import itertools

import numpy as np
from scipy.linalg import expm

# ---- (1a) three waves, exact coefficients, the present state alone ----
k1, p1 = np.array([1.0, 0, 0]), np.array([0.3, 1.1, 0.2])
WAVES = [k1, p1, -k1 - p1]


def frame(k):
    a = np.cross(k, [0.31, 0.52, 0.79]); a /= np.linalg.norm(a)
    return np.stack([a, np.cross(k, a) / np.linalg.norm(k)], 1)


FR = [frame(k) for k in WAVES]


def coefficient(m):
    """i d u_m* / dt = b_abc u_p u_q with the first index at wave m; the factor i is common and drops out of every average"""
    p, q = (m + 1) % 3, (m + 2) % 3
    x = np.einsum("ib,i->b", FR[p], WAVES[q]); y = np.einsum("ic,i->c", FR[q], WAVES[p])
    b = -(np.einsum("b,ia,ic->abc", x, FR[m], FR[q]) + np.einsum("c,ia,ib->abc", y, FR[m], FR[p]))
    return b.transpose(np.argsort([m, p, q]))                            # indices in the order k, p, q


BB = [coefficient(m) for m in range(3)]


def exchange_k(R, L, h=1.0):
    """exchange of wave k: T = int ds e^(-h s) (E x E x E) sigma(R), R the present state"""
    s = (np.einsum("abc,bB,cC->aBC", BB[0], R[1], R[2]) + np.einsum("abc,aA,cC->AbC", BB[1], R[0], R[2]) + np.einsum("abc,aA,bB->ABc", BB[2], R[0], R[1]))
    I = np.eye(2)
    M = h * np.eye(8) - np.kron(np.kron(L[0], I), I) - np.kron(np.kron(I, L[1]), I) - np.kron(np.kron(I, I), L[2])
    T = np.linalg.solve(M, s.ravel()).reshape(2, 2, 2)
    X = np.einsum("abc,dbc->ad", T, BB[0])
    return X + X.T


def part_a():
    turn = np.array([[0, -1.0], [1, 0]])
    rng = np.random.default_rng(1)
    u, w = rng.normal(size=2), rng.normal(size=2)
    f = np.einsum("abc,b,c->a", BB[0], u, w); f /= np.linalg.norm(f)     # the partners push along f only
    v = turn @ f
    R = [np.outer(f, f), np.outer(u, u), np.outer(w, w)]
    val = lambda e: v @ exchange_k(R, [e * turn * c for c in (1.0, 0.4, -0.7)]) @ v
    print("(1a) energy balance of k: sum of b's = %.1e" % abs(sum(BB)).max())
    print("     exchange along the empty direction, turning 0: %.1e" % val(0))
    out = {e: val(e) for e in (1e-4, -1e-4, 2e-4, -2e-4)}
    print("     turning +-1e-4: %.4e %.4e   +-2e-4: %.4e %.4e" % tuple(out.values()))
    r = out[2e-4] / out[1e-4]
    return abs(val(0)) < 1e-12 and out[1e-4] * out[-1e-4] < 0 and abs(r / 2 - 1) < 0.02 and abs(out[1e-4] / out[-1e-4] + 1) < 0.02


# ---- (1b, 1c) N waves that exchange alike; by symmetry two kinds: wave 1 and the N-1 others ----
def alike(N, h, dt, clip, time):
    """a = 1.  T_1j(s): what is left of the correlation born at age s.  g: what is left of wave 1's and of the others' motion.
    With clip, g^2 R(s) <= R(t) for every age (route 1).  Trapezoid in age, exchange taken at mid-step by two passes."""
    n = int(round(time / dt)); w = np.sqrt(N - h * h / 4)
    R, low = np.array([1.0, 0.0]), 0.0
    hist, g = np.zeros((n + 1, 2)), np.ones((n + 1, 2)); hist[0] = R
    age_loss = np.exp(-h * dt * np.arange(n + 1))
    trace = [R[0]]

    def flux(m, R_now, g):
        born = hist[:m + 1].copy(); born[m] = R_now
        f = age_loss[m::-1] * g[:m + 1, 0] * g[:m + 1, 1] * (born[:, 1] - born[:, 0])
        return dt * (f.sum() - 0.5 * f[0] - 0.5 * f[-1]) if m else 0.0

    def clipped(m, R_new, g):
        if not clip:
            return g
        g = g.copy()
        have = (g[:m] ** 2 * age_loss[m:0:-1, None]) * hist[:m]         # each of the two members carries half of the loss h
        with np.errstate(divide="ignore", invalid="ignore"):
            f = np.where(have > np.maximum(R_new, 0), np.sqrt(np.maximum(R_new, 0) / have), 1.0)
        g[:m] *= f
        return g

    for m in range(1, n + 1):
        F0 = flux(m - 1, R, g)
        new, gn = R + dt * F0 * np.array([N - 1, -1]), g
        for _ in range(4):
            gn = clipped(m, new, g)
            new = R + dt / 2 * (F0 + flux(m, new, gn)) * np.array([N - 1, -1])
        R, g = new, gn
        hist[m] = R
        low = min(low, R.min()); trace.append(R[0])
    return low, np.array(trace), w


def part_bc():
    ok_b, ok_c = True, True
    for N, r in itertools.product((3, 10, 100), (0.0, 0.1)):
        h = np.sqrt(N) * r / np.sqrt(1 + r * r / 4)                      # h = r omega
        w = np.sqrt(N - h * h / 4); time = 6 * np.pi / w
        lows, err = [], []
        for steps in (400, 800, 1600, 3200):
            low, tr, _ = alike(N, h, time / steps, False, time)
            t = np.linspace(0, time, steps + 1)
            exact = 1 / N + (1 - 1 / N) * np.exp(-h * t / 2) * (np.cos(w * t) + h / (2 * w) * np.sin(w * t))
            err.append(abs(tr - exact).max()); free = low
            lows.append(alike(N, h, time / steps, True, time)[0])
        print("     N %3d, h/omega %.1f: without the rule lowest %7.4f (formula %7.4f, largest gap %.1e); route 1 lowest at four steps %8.1e %8.1e %8.1e %8.1e"
              % (N, r, free, 1 / N - (1 - 1 / N) * np.exp(-np.pi * h / 2 / w), err[-1], *lows))
        ok_b &= err[-1] < 1e-3 and (N != 10 or r == 0 or free < 0)
        ok_c &= all(b > -1e-6 or b > a / 3 for a, b in zip(lows, lows[1:]))
    return ok_b, ok_c


if __name__ == "__main__":
    a = part_a()
    print("(1b, 1c) all energy in one of N waves that exchange alike, no main flow")
    b, c = part_bc()
    for n, o, t in (("1a", a, "present state alone: first-order exchange out of an empty direction, sign follows the turning"),
                    ("1b", b, "correlation kept: time stepping agrees with the formula, negative for N = 10"),
                    ("1c", c, "route 1: never negative, or shrinking threefold per halving")):
        print("(%s) %s: %s" % (n, t, "holds" if o else "FAILS"))
