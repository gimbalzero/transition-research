"""Checks of the test bench (src/turbmom/v2_bench.py) against exact facts and slow plain sums.  No turbulent flow is solved.  Lines fixed in reports/turbmom_ops/push/bench/plan.md."""
import itertools
import os
import sys
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
import scipy.linalg as sl  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from turbmom import v2_bench as B  # noqa: E402

herm = B.herm


def random_state(ch, seed, near_one=False):
    """a random allowed state: both symmetries on the lines kx = 0 and kz = 0"""
    g = np.random.default_rng(seed)
    a = (g.normal(size=(2, ch.nw, ch.n, ch.n)) + 1j * g.normal(size=(2, ch.nw, ch.n, ch.n))) / ch.n
    a = a + np.eye(ch.n) if near_one else a @ herm(a)
    return symmetric(ch, a)


def symmetric(ch, a):
    a = a.copy()
    for s in (0, 1):
        d = ch.flip[s]
        for w in range(ch.nw):
            if ch.kz[w] == 0:
                a[s, w] = (a[s, w] + d[:, None] * a[s, w] * d) / 2
            if ch.kx[w] == 0:
                a[s, w] = (a[s, w] + np.conj(d[:, None] * a[s, w] * d)) / 2
    a[:, 0] = 0
    return a


def full(ch, plane, X):
    """all waves, both signs of kx and kz, in plane's own basis of 2n fields: {(ix, iz): matrix}"""
    out = {}
    d = np.r_[np.ones(plane.M - plane.Nd), -np.ones(plane.Nd)]
    for w in range(1, ch.nw):
        A = np.zeros((plane.M, plane.M), complex)
        for s in (0, 1):
            A[np.ix_(ch.block[s], ch.block[s])] = X[s, w]
        ix, iz = w % ch.net.nx, w // ch.net.nx
        A1 = d[:, None] * A * d
        out[ix, iz], out[ix, -iz], out[-ix, -iz], out[-ix, iz] = A, A1, A.conj(), A1.conj()
    return out


def slow(ch, C, G, J, waves):
    """F, S and h by plain sums over all pairs, straight from products of basis fields; no transform, no mirror symmetry"""
    from turbmom.v2_plane import Plane
    Kx, Kz = ch.net.nx - 1, ch.net.nz - 1
    Lx, Lz = 2 * np.pi / ch.net.kx[1], 2 * np.pi / ch.net.kz[1]
    P = Plane(2 * Kx + 2, 2 * Kz + 2, Lx, Lz, ch.Nd - 2, ch.nu, workers=1)
    C, G, J = (full(ch, P, a) for a in (C, G, J))
    ny, y, w = len(P.y), P.y, P.w
    field, grad = {}, {}
    for m in range(P.nw):
        f = P.F.reshape(P.nw, 3, ny, P.M)[m]
        g = np.stack([P.dF[j][m] for j in range(3)])                     # [j, i, y, a] = d_j F_i
        k = (int(P.ix[m]), int(P.iz[m]))
        field[k], grad[k] = f, g
        field[-k[0], -k[1]], grad[-k[0], -k[1]] = f.conj(), g.conj()
    # the pressure with zero normal gradient: weak form on polynomials, solved for each wave without eigenfunctions
    leg = np.polynomial.legendre
    Q = np.stack([leg.legval(y, np.eye(P.Nd + 2)[j]) for j in range(P.Nd + 2)], 1)
    dQ = np.stack([leg.legval(y, leg.legder(np.eye(P.Nd + 2)[j])) if j else 0 * y for j in range(P.Nd + 2)], 1)
    b = {}

    def coef(k, p):
        """b[a, b, c]: projection on field a of wave k of -(u_p . grad) u_q - (u_q . grad) u_p over 2"""
        if (k, p) not in b:
            q = (k[0] - p[0], k[1] - p[1])
            t = np.einsum("jyb,jiyc->iybc", field[p], grad[q]) + np.einsum("jyc,jiyb->iybc", field[q], grad[p])
            b[k, p] = -np.einsum("iya,y,iybc->abc", field[k].conj(), w, t, optimize=True) / 2
        return b[k, p]
    out = {}
    for m in waves:
        k = (m % ch.net.nx, m // ch.net.nx)
        F, S, h = (np.zeros((P.M, P.M), complex) for _ in range(3))
        for p in field:
            q = (k[0] - p[0], k[1] - p[1])
            if q in field:
                bk = coef(k, p)
                F += 2 * np.einsum("abc,bd,ce,fde->af", bk, C[p], C[q], bk.conj(), optimize=True)
                # wave p at the earlier time was pushed by k and -q: b_p(k, -q)
                bp = coef(p, k)                                          # indices: out p, k, p - k = -q
                S += 4 * np.einsum("abc,bd,ce,dfe->af", bk, G[p], C[q], bp, optimize=True)
            # fading: wave p carries wave k; pressure of the pair at k + p
            r = (k[0] + p[0], k[1] + p[1])
            s = 2 * np.einsum("ijyb,jiya->yba", grad[p], grad[k], optimize=True)      # 2 d_i a_j d_j v_i
            K = np.einsum("yn,y,ym->nm", dQ, w, dQ) + ((r[0] * ch.net.kx[1]) ** 2 + (r[1] * ch.net.kz[1]) ** 2) * np.einsum("yn,y,ym->nm", Q, w, Q)
            Z = np.einsum("yn,y,yba->nba", Q, w, s)
            sol = (np.linalg.pinv(K, rcond=1e-11) @ Z.reshape(len(K), -1)).reshape(Z.shape)
            h += 0.5 * np.einsum("nba,db,nde->ae", Z.conj(), J[p], sol, optimize=True)
        out[m] = F, S, h
    return out


def c1_sums():
    """fast sums against plain ones; energy; h not negative"""
    ch = B.Channel(B.Even(2, 2, 2.0, 1.3), 6, 0.01, threads=1)
    R, G, J = random_state(ch, 1), random_state(ch, 2, True), random_state(ch, 3)
    F, S = ch.partners(G @ R, G)
    h = ch.fade(J)
    waves = range(1, ch.nw)
    ref = slow(ch, G @ R, G, J, waves)
    worst = {"F": 0, "S": 0, "h": 0}
    for m in waves:
        for name, mine, r in zip("FSh", (F, S, h), ref[m]):
            size = np.abs(r).max()
            for s in (0, 1):
                worst[name] = max(worst[name], np.abs(mine[s, m] - r[np.ix_(ch.block[s], ch.block[s])]).max() / size)
            worst[name] = max(worst[name], np.abs(r[np.ix_(ch.block[0], ch.block[1])]).max() / size)
    Y = (F + S @ R) @ herm(G)
    line("C1", "fast against plain sums, all %d waves: push F, return S, fading h" % len(waves), [worst[x] for x in "FSh"], 1e-10)
    line("C2", "energy made by the exchange over what it moves", [abs(ch.total(Y)) / ch.total(F @ herm(G))], 1e-12)
    line("C2", "lowest eigenvalue of h below zero, over its largest", [max(0, -np.linalg.eigvalsh(h).min() / np.linalg.eigvalsh(h).max())], 1e-12)


def line(name, what, miss, limit, show=False):
    """rounding-sized misses aren't printed as numbers: they differ from machine to machine"""
    ok = max(miss) <= limit
    print("%s  %s: %s the line %.0e%s" % (name, what, "within" if ok else "MISSES", limit, "" if ok and not show else "  (" + ", ".join("%.2e" % m for m in miss) + ")"), flush=True)
    return ok


def c3_linear():
    """laminar flow; the least stable wave of Orszag 1971 (Re 10000 on half gap and centre velocity, wave 1)"""
    ch = B.Channel(B.Even(1, 1, 2 * np.pi, 1.0), 56, 1e-4, threads=1)
    c = 1j * np.linalg.eigvals(ch.linear(B.mean_profile(ch, lambda y: 1 - y * y))[:, 1])
    c = c.ravel()[np.argmax(c.imag.ravel())]
    line("C3", "Orszag's least stable wave", [abs(c - (0.23752649 + 0.00373967j))], 1e-6)
    ch = B.Channel(B.Even(1, 1, 2.0, 2.0), 8, 1 / 30, threads=1)
    find = B.Search(ch, B.memory_rate(1.0), B.ages(0.1, 1.5, 2.0))
    Um, R = np.zeros(ch.Nd), np.zeros_like(ch.visc)
    for _ in range(30):
        Um, R, look = find.round(Um, R, 1e3)
    line("C3", "without swirls: laminar profile", [np.abs(ch.phi @ Um - 15 * (1 - ch.y ** 2)).max() / 15], 1e-10)


def c4_even():
    """equal energy in every motion, no viscosity, no mean flow: nothing is exchanged"""
    ch = B.Channel(B.Even(2, 3, 2.0, 1.3), 8, 1e-300, threads=1)
    s = B.ages(0.05, 1.4, 6.0)
    R = B.empty(ch)
    ev = B.evaluate(ch, B.memory_rate(1.0), np.zeros(ch.Nd), R, s)
    X, gain = B.exchange(ev, R), sum(w * F @ herm(G) for w, F, G in zip(ev["w"], ev["F"], ev["G"]))
    line("C4", "equal energy in every motion: exchange over its gain", [np.abs(X).max() / np.abs(gain).max()], 1e-12)


def stirring(ch, q):
    """given force: two smooth fields per wave and parity, white in time (first_user.md)"""
    y, w = ch.y, ch.w
    Q = np.zeros_like(ch.visc)
    for m in range(1, ch.nw):
        kx, kz, k2 = ch.kx[m], ch.kz[m], ch.k2[m]
        for odd in (0, 1):
            g, dg = ((1 - y * y) ** 2, -4 * y * (1 - y * y)) if not odd else (y * (1 - y * y) ** 2, (1 - y * y) ** 2 - 4 * y * y * (1 - y * y))
            e = (1 - y * y) * (y if odd else 1)
            pair = (np.stack([1j * kx * dg / k2, g + 0j, 1j * kz * dg / k2]), 1 - odd), (np.stack([-1j * kz * e, 0j * e, 1j * kx * e]) / np.sqrt(k2), odd)
            for f, s in pair:                                            # v even or vorticity odd: block 1; else block 0
                c = 2 * np.einsum("cya,cy->a", ch.fw[s, m].conj(), f[:, :ch.nh])
                Q[s, m] += q * np.outer(c, c.conj())
    return Q


if __name__ == "__main__":
    for job in (c1_sums, c3_linear, c4_even):
        job()
