"""Exploration, screen-grade, paper only: can a one-time random exchange follow weak shear and turning?  Page with the checks, pushed before the results:
reports/turbmom_ops/ideas/v2_one_or_two_times.md"""
import numpy as np

e = np.einsum


def triad(rng):
    """b[m][a, b, c]: rate of member m, indices always in the order k, p, q; the sum over m is zero"""
    b = rng.normal(size=(3, 3, 3, 3))
    b[2] = -b[0] - b[1]
    return b


def act(t, L, transpose):
    a, b, c = [x.T if transpose else x for x in L]
    return e("ia,abc->ibc", a, t) + e("ib,abc->aic", b, t) + e("ic,abc->abi", c, t)


def source(b, R):
    """triple moment made per unit time by one member's rate while the other two keep their state"""
    return e("abc,jb,kc->ajk", b[0], R[1], R[2]) + e("abc,ia,kc->ibk", b[1], R[0], R[2]) + e("abc,ia,jb->ijc", b[2], R[0], R[1])


def read(b, M):
    out = [e("abc,ibc->ai", b[0], M), e("abc,ajc->bj", b[1], M), e("abc,abk->ck", b[2], M)]
    return np.array([x + x.T for x in out])


def white(b1, b2, R):
    """noise and drain of a one-time exchange, bilinear in the two coefficient sets, summed over both orders; equals read(b, source) if b1 = b2"""
    noise = lambda x, y: np.array([e("abc,bj,ck,ijk->ai", x[0], R[1], R[2], y[0]), e("abc,ai,ck,ijk->bj", x[1], R[0], R[2], y[1]), e("abc,ai,bj,ijk->ck", x[2], R[0], R[1], y[2])])
    def drain(x, y):                                                     # rate of a member whose partner has just been changed
        d0 = e("abc,ibl,lc,in->an", x[0], y[1], R[2], R[0]) + e("abc,ijc,jb,in->an", x[0], y[2], R[1], R[0])
        d1 = e("abc,ajl,lc,jn->bn", x[1], y[0], R[2], R[1]) + e("abc,ijc,ia,jn->bn", x[1], y[2], R[0], R[1])
        d2 = e("abc,ajl,jb,ln->cn", x[2], y[0], R[1], R[2]) + e("abc,ibl,ia,ln->cn", x[2], y[1], R[0], R[2])
        d = np.array([d0, d1, d2])
        return d + d.transpose(0, 2, 1)
    return noise(b1, b2) + noise(b2, b1) + (drain(b1, b2) + drain(b2, b1)) / 2


def compare(kind, state, n=200):
    rng = np.random.default_rng(5)
    zero = energy = timed = plain = size = 0.0
    off, best = [], []
    for _ in range(n):
        b = triad(rng)
        R = []
        for _ in range(3):
            a = rng.normal(size=(3, 3)); R.append(a @ a.T if state == "general" else rng.uniform(0.5, 2) * np.eye(3))
        L = []
        for _ in range(3):
            a = rng.normal(size=(3, 3)); L.append(a - a.T if kind == "turning" else a)
        M = source(b, R)
        c0, w0 = read(b, M), white(b, b, R)
        zero = max(zero, abs(c0 - w0).max() / abs(c0).max())
        c1 = read(b, act(M, L, False))                                   # times the integral of r S
        b1 = np.array([act(x, L, True) for x in b])                      # E_r^T on the rate, E_r on what it acts on
        w1 = white(b, b1, R)                                             # times the total weight of f times its first moment
        scale = abs(c0).max() * max(abs(x).max() for x in L)
        energy = max(energy, abs(e("maa->", c1)) / scale, abs(e("maa->", w1)) / scale)
        size = max(size, abs(c1).max() / scale, abs(w1).max() / scale)
        off.append(np.linalg.norm(w1 - c1) / max(np.linalg.norm(c1), 1e-12 * scale) if abs(c1).max() > 1e-9 * scale else 0.0)
        t = (w1 * c1).sum() / (w1 * w1).sum()                            # added after the first run: the best timing for this one triad
        best.append(np.linalg.norm(t * w1 - c1) / np.linalg.norm(c1))
        timed = max(timed, abs(w1 - c1).max() / scale)
        plain = max(plain, abs(2 * w1 - c1).max() / scale)
    return zero, energy, timed, plain, size, np.median(off), np.median(best), min(best)


if __name__ == "__main__":
    for state in ("round", "general"):
        for kind in ("shear", "turning"):
            z, en, t, p, s, o, m, lo = compare(kind, state)
            print("%-7s states, weak %-7s: zero order %.0e  energy %.0e  largest first-order change %.0e  off, f timed %.0e  (typically %.0f%%)  off, f at twice that time %.0e\n%30s best timing chosen triad by triad: typically %.0f%% off, at least %.0f%%" % (state, kind, z, en, s, t, 100 * o, p, "", 100 * m, 100 * lo))
