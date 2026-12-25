"""Exploration, screen-grade, paper only: do many large swirls, averaged, act on a three-swirl correlation as a loss?  Definition of rho and the guess, pushed before this file:
reports/turbmom_ops/pieces/memory/route_1.md, last part.   T = theta sigma, k^(-5/3) range;  Lambda_g: exact linear action of a uniform gradient on waves and amplitudes, constant in time"""
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.linalg import expm

import turbmom_v2_memory_bench as m
import turbmom_v2_timed_family_shear as tf

r2 = 2 ** -0.5
SYM = [np.array(x, float) * c for x, c in (([[0, 1, 0], [1, 0, 0], [0, 0, 0]], r2), ([[0, 0, 1], [0, 0, 0], [1, 0, 0]], r2), ([[0, 0, 0], [0, 0, 1], [0, 1, 0]], r2), ([[1, 0, 0], [0, -1, 0], [0, 0, 0]], r2), ([[1, 0, 0], [0, 1, 0], [0, 0, -2]], 6 ** -0.5))]
ANTI = [np.array(x, float) * r2 for x in ([[0, 1, 0], [-1, 0, 0], [0, 0, 0]], [[0, 0, 1], [0, 0, 0], [-1, 0, 0]], [[0, 0, 0], [0, 0, 1], [0, -1, 0]])]
H = 0.02


def T0(waves):
    th = 1 / sum(tf.length(x) ** (2 / 3) for x in waves)
    return th[:, None, None, None] * tf.source(tf.coefficients(*waves), [tf.R0(x) for x in waves])


def carried(waves, G, h):
    """T after the gradient G has acted for h, read at the given waves: waves k exp(-sG), amplitudes dA/ds = (-G + 2 k k.G/k^2) A"""
    back, A = [x @ expm(h * G) for x in waves], []
    for y in back:
        def rate(s, a):
            k = y @ expm(-s * G)
            return -G @ a + 2 * np.einsum("ni,nj,njl->nil", k, k @ G, a) / (k * k).sum(1)[:, None, None]
        a = np.broadcast_to(np.eye(3), (len(y), 3, 3))
        c1 = rate(0, a); c2 = rate(h / 2, a + h / 2 * c1); c3 = rate(h / 2, a + h / 2 * c2); c4 = rate(h, a + h * c3)
        A.append(a + h / 6 * (c1 + 2 * c2 + 2 * c3 + c4))
    return tf.turn(T0(back), A)


def job(a):
    grid, part = a
    b = m.Endless(m.Plain(), grid)
    k = b.k[b.i]
    x, y = b.s / k, b.g / k
    mu = np.clip((1 + x * x - y * y) / (2 * x), -1, 1)
    p = np.stack([x * np.sqrt(1 - mu * mu), 0 * x, x * mu], 1)
    one = np.tile([0, 0, 1.0], (len(p), 1))
    waves = (one, p, one - p)
    b0, plain = tf.coefficients(*waves), T0(waves)
    if part == "plain":
        T = plain
    else:
        basis = SYM if part == "straining" else ANTI
        T = sum(carried(waves, G, H) + carried(waves, G, -H) - 2 * plain for G in basis) / H ** 2 / len(basis)       # <S:S> or <W:W> = 1
    three = [np.trace(x, axis1=1, axis2=2) for x in tf.read(b0, T)]
    kept = np.abs(sum(three)).max() / np.abs(three).max()
    S = three[0]
    # per size: homogeneous of degree 2 (b) - 22/3 (R R) - 2/3 (theta), times k^3 of d3p and 4 pi k^2
    S = np.bincount(b.i, b.W / k ** 2 * 2 * np.pi * x * y * S, len(b.k)) * b.k ** (3 - 6 + 2) * 4 * np.pi
    lk, y = np.log(b.k), S * b.k
    j = len(lk) // 2
    whole = np.trapezoid(y, lk)
    at = lambda i: -np.trapezoid(y[:i + 1], lk[:i + 1])
    return at(j), whole, kept, (at(2 * len(lk) // 3) / at(len(lk) // 3) - 1)


if __name__ == "__main__":
    jobs = [(g, q) for g in ("coarse", "fine") for q in ("plain", "straining", "turning")]
    with ProcessPoolExecutor(3) as ex:
        out = dict(zip(jobs, ex.map(job, jobs)))
    rho = {}
    for g, q in jobs:
        F, whole, kept, same = out[g, q]
        if q != "plain":
            rho[g, q] = -F / out[g, "plain"][0]
        print("%-6s %-9s flux to small sizes %9.3f   whole transfer over it %5.2f   each triad cancels to %.0e   flux at 2/3 against 1/3 of the range %+.3f%s" % (g, q, F, whole / F, kept, same, "" if q == "plain" else "   rho %.3f" % rho[g, q]))
    ok = all(abs(rho["coarse", q] / rho["fine", q] - 1) < 0.05 for q in ("straining", "turning")) and max(abs(w / F) for F, w, *_ in out.values()) < 0.02
    print("two grids within 5%, whole transfer cancels within 2%:", "holds" if ok else "FAILS")
    print("added after that failed: each triad cancels within 1e-9 and the flux is the same through sizes 100 times apart within 3%:", "holds" if max(o[2] for o in out.values()) < 1e-9 and max(abs(o[3]) for o in out.values()) < 0.03 else "FAILS")
    b = m.Endless(m.Plain(), "fine")                                      # the plain flux again, by the bench's own balance: E = 4 pi k^(-5/3)
    b.rule.memory(b, 4 * np.pi * b.k ** (-5 / 3)); b.balance(np.log(4 * np.pi * b.k ** (-5 / 3)), b.rule.theta(b))
    j = len(b.k) // 2
    own = -np.trapezoid((b.T * b.k)[:j + 1], np.log(b.k[:j + 1]))
    print("plain flux by the bench over this program's: %.4f; two times the energy is counted here, so 0.5 expected:" % (own / out["fine", "plain"][0]), "holds" if abs(own / out["fine", "plain"][0] - 0.5) < 0.005 else "FAILS")
    for q in ("straining", "turning"):
        print("rho, %s: %.3f, guessed positive: %s" % (q, rho["fine", q], "holds" if rho["fine", q] > 0 else "FAILS"))
