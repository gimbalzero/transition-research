"""Exploration, screen-grade, paper only: shared terms in the loss of a three-swirl correlation.  Statements, written first: reports/turbmom_ops/pieces/memory/route_1.md"""
import numpy as np

import turbmom_v2_timed_family_shear as tf
import turbmom_v2_weak_shear as ws

P = ws.proj


def sigma(waves):
    """Gaussian source for E ~ k^(-5/3), k + p + q = 0 (tf counts k = p + q, so its first wave is minus ours; R is even)"""
    k, p, q = waves
    w = (-k, p, q)
    return tf.source(tf.coefficients(*w), [tf.R0(x) for x in w])


def act(T, i, k, m, a):
    """L(k;m) on index i of T, member i arriving at k from k - m; the factor -i kept apart"""
    T = np.moveaxis(T, i + 1, 1)
    ak = np.einsum("nj,nj->n", a, k)
    X = ak[:, None, None, None] * T + a[:, :, None, None] * np.einsum("nj,njbc->nbc", m, T)[:, None]
    return np.moveaxis(np.einsum("nij,njbc->nibc", P(k), X), 1, i + 1)


def second(waves, m, a, shared):
    """sum of L_i(m) L_j(-m) on the source, both signs of m; (-i)^2 = -1"""
    out = 0
    for s in (1, -1):
        for i in range(3):
            for j in range(3):
                if i != j and not shared:
                    continue
                if i == j:                                                 # k -> k - m -> k
                    mid = waves[i] - s * m
                    X = act(sigma(waves), i, mid, -s * m, a)
                    out = out - act(X, i, waves[i], s * m, a)
                else:
                    w = [x.copy() for x in waves]
                    w[i] = w[i] - s * m; w[j] = w[j] + s * m
                    X = act(sigma(w), j, waves[j], -s * m, a)
                    out = out - act(X, i, waves[i], s * m, a)
    return out


def size(T):
    return np.sqrt((T ** 2).sum((1, 2, 3)))


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    n = 200
    k, p = rng.normal(size=(2, n, 3))
    waves = [k, p, -k - p]
    e, a = rng.normal(size=(2, n, 3))
    e /= tf.length(e)[:, None]
    a = np.einsum("nij,nj->ni", P(e), a); a /= tf.length(a)[:, None]
    base = size(sigma(waves)) * sum((x ** 2).sum(1) for x in waves)
    rows = []
    for d in (0.04, 0.02, 0.01):
        rows.append([np.median(size(second(waves, d * e, a, s)) / base) for s in (False, True)])
        print("stirring wave %.2f: loss without shared terms %.4f, with them %.2e" % (d, *rows[-1]))
    power = np.log2(rows[1][1] / rows[2][1])
    print("(1) carrying: with shared terms it falls as m^%.2f, asked at least 1.9:" % power, "holds" if power > 1.9 and rows[2][0] > 0.05 else "FAILS")

    def linear(G, h=1e-5):
        """summed first-order action of a uniform gradient: amplitudes and waves moved together"""
        out = []
        for s in (h, -h):
            back = [tf.moved(x, G, -s)[0] for x in waves]
            A = [tf.moved(x, G, s)[1] for x in back]
            out.append(tf.turn(sigma(back), A))
        return size((out[0] - out[1]) / (2 * h)) / size(sigma(waves))
    G = rng.normal(size=(3, 3)); G -= np.eye(3) * np.trace(G) / 3
    G /= np.linalg.norm(G)
    turn, strain = np.median(linear((G - G.T) / 2)), np.median(linear((G + G.T) / 2))
    print("(2) turning by a large swirl, over straining: %.0e:" % (turn / strain), "holds" if turn < 1e-6 * strain else "FAILS")
    W, h, out = (G - G.T) / 2, 1e-5, []                                      # added after (2) failed: only turned, as by an observer, waves and amplitudes alike
    for t in (h, -h):
        back = [x + t * x @ W for x in waves]
        out.append(tf.turn(sigma(back), [np.broadcast_to(np.eye(3) + t * W, (n, 3, 3))] * 3))
    print("    added afterwards: turned by an observer instead, over straining: %.0e" % (np.median(size((out[0] - out[1]) / (2 * h)) / size(sigma(waves))) / strain))
    print("(3) straining moves the source, rate over gradient %.2f:" % strain, "holds" if strain > 0.01 else "FAILS")
    x = np.array([[1.0, 0, 0]]); y = np.array([[-0.5, 0.75 ** 0.5, 0]])
    for off in (0.0, 0.01, 0.1):
        t = [x, y * (1 + off), -x - y * (1 + off)]
        w = (-t[0], t[1], t[2]); R = [tf.R0(v) for v in w]; b = tf.coefficients(*w)
        parts = [np.einsum("nabc,njb,nkc->najk", b[0], R[1], R[2]), np.einsum("nabc,nia,nkc->nibk", b[1], R[0], R[2]), np.einsum("nabc,nia,njb->nijc", b[2], R[0], R[1])]
        z = size(sigma(t))[0] / sum(size(v)[0] for v in parts)
        print("source over the sum of its parts, one side %3.0f%% longer: %.1e" % (100 * off, z))
        if off == 0:
            zero = z
    print("(4) source zero for three equal sizes:", "holds" if zero < 1e-12 else "FAILS")

    # added 2026-12-25 with form_b.md: the nine terms split into three groups by the member hit last; each group has one and the same set of four waves in between
    def group(i, m, a):
        out = 0
        for s in (1, -1):
            for j in range(3):
                w = [x.copy() for x in waves]
                if i == j:
                    X = act(sigma(waves), i, waves[i] - s * m, -s * m, a)
                else:
                    w[i] = w[i] - s * m; w[j] = w[j] + s * m
                    X = act(sigma(w), j, waves[j], -s * m, a)
                out = out - act(X, i, waves[i], s * m, a)
        return out
    parts = [max(np.median(size(group(i, d * e, a)) / base) for i in range(3)) for d in (0.02, 0.01)]
    whole = np.max(size(sum(group(i, 0.3 * e, a) for i in range(3)) - second(waves, 0.3 * e, a, True)) / base)
    print("(5) each group of three cancels for carrying by itself: %.1e, then as m^%.2f; the groups add up to the whole within %.0e:" % (parts[1], np.log2(parts[0] / parts[1]), whole), "holds" if np.log2(parts[0] / parts[1]) > 1.9 and whole < 1e-10 else "FAILS")
