"""Checks of the second form-1c program against known answers (no turbulent flow, no row).  Part names as arguments, so that they can run side by side."""
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import numpy as np

from turbmom.v2_second_form1c import H, Channel, ZS, expm, herm, poly


def made_up(ch, rng, power=0.5):
    out = []
    for s in (0, 1):
        A = rng.normal(size=(len(ch.k), ch.n, ch.n)) + 1j * rng.normal(size=(len(ch.k), ch.n, ch.n))
        A = A * np.exp(-power * np.arange(ch.n))[:, None]
        out.append(A)
    return out


def field(ch, m, sx, sz, s):
    """basis fields of the wave (sx kx, sz kz), written out from the node's by the two symmetries: conj for -k, and w -> -w for -kz"""
    e, g = ch.e[s][m], None
    if sx < 0:                                            # (-kx, -kz) is conj; then mirror z to reach (-kx, kz)
        return field_mirror(np.conj(e)) if sz > 0 else np.conj(e)
    return field_mirror(e) if sz < 0 else e


def field_mirror(e):
    return e * ZS[:, None, None]


def plain_pairs(ch, C, G):
    """Y's two parts for every node by a double loop over all waves, fields at all heights, no transform, no mirror symmetry in y"""
    waves = {}
    y, wy = ch.y, ch.wy
    for m, (i, j) in enumerate(ch.ij):
        for sx in (1, -1) if i else (1,):
            for sz in (1, -1) if j else (1,):
                e = [field(ch, m, sx, sz, s) for s in (0, 1)]
                c = [np.conj(C[s][m]) if sx < 0 else C[s][m] for s in (0, 1)]
                g = [np.conj(G[s][m]) if sx < 0 else G[s][m] for s in (0, 1)]
                waves[sx * i, sz * j] = (np.concatenate(e, -1), np.block([[c[0], 0 * c[0]], [0 * c[0], c[1]]]), np.block([[g[0], 0 * g[0]], [0 * g[0], g[1]]]))
    base = ch.k[-1] / ch.ij[-1]
    # d/dy of the fields by the polynomial through the Gauss points
    n = len(y)
    from numpy.polynomial import legendre as Leg
    Vm = Leg.legvander(y, n - 1)
    dV = np.array([poly(np.eye(n)[q], y, 1) for q in range(n)]).T
    Dy = dV @ np.linalg.inv(Vm)

    def strain(key):
        e = waves[key][0]
        k = np.array([key[0] * base[0], 0, key[1] * base[1]])
        g = 1j * k[:, None, None, None] * e[None]
        g[1] = np.einsum("yz,izn->iyn", Dy, e)
        return 0.5 * (g + g.transpose(1, 0, 2, 3))
    st = {key: strain(key) for key in waves}
    ker = {key: np.einsum("iya,ab,jzb->ijyz", e, c, e.conj(), optimize=True) for key, (e, c, g) in waves.items()}
    res = {key: np.einsum("iya,ab,mnzb->imnyz", e, g, st[key].conj(), optimize=True) for key, (e, c, g) in waves.items()}
    F, S = [], []
    for i, j in map(tuple, ch.ij):
        f = s = 0
        for p in waves:
            q = (i - p[0], j - p[1])
            if q in waves:
                f = f + np.einsum("ikyz,jlyz->ijklyz", ker[p], ker[q])
                s = s + np.einsum("jnyz,imnyz->ijmyz", ker[q], res[p])
        a = st[i, j].conj() * wy[:, None]
        F.append(2 * np.einsum("ijya,ijklyz,klzc->ac", a, f, st[i, j] * wy[:, None], optimize=True))
        S.append(4 * np.einsum("ijya,ijmyz,mzd->ad", a, s, waves[i, j][0] * wy[:, None], optimize=True))
    return np.array(F), np.array(S), waves


def physical(ch, R):
    """averages that have the channel's symmetries: in kx = 0 the wave and its mirror image are conjugates, so D conj(R) D = R there"""
    d = np.concatenate([np.ones(ch.nv), -np.ones(ch.ne)])
    out = []
    for s in (0, 1):
        r = R[s].copy()
        for m, (i, j) in enumerate(ch.ij):
            # e(-k) = conj e(k); for kx = 0: v-type (0, v, i kz v'/k2), eta-type (kz f, 0, 0): mirror of k is -k and conj e = mirrored e times 1, 1
            if i == 0 or j == 0:
                r[m] = project(ch, s, m, r[m], i, j)
        out.append(r)
    return out


def project(ch, s, m, r, i, j):
    if j == 0:                                            # mirror z leaves the wave: u, v don't mix with w
        t = np.concatenate([np.ones(ch.nv), -np.ones(ch.ne)])
        r = 0.5 * (r + t[:, None] * r * t)
    if i == 0:                                            # mirror z turns k to -k: conj(e) = t e mirrored, so r = T conj(r) T
        e = ch.e[s][m]
        t = np.array([np.sign((np.vdot(field_mirror(e)[:, :, a], np.conj(e[:, :, a]) * ch.wy)).real) for a in range(ch.n)])
        r = 0.5 * (r + t[:, None] * np.conj(r) * t)
    return r


def pairs():
    ch = Channel(20, 4.0, 2.5, 2, 2, 3, 3)
    rng = np.random.default_rng(3)
    A = made_up(ch, rng)
    R = physical(ch, [a @ H(a) for a in A])
    G = physical(ch, made_up(ch, rng, 0.1))
    C = [G[s] @ R[s] for s in (0, 1)]
    F, S = ch.exchange(C, G)
    F2, S2, waves = plain_pairs(ch, C, G)
    n = ch.n
    worst = 0
    for a, b in ((F, F2), (S, S2)):
        big = np.abs(b).max()
        worst = max(worst, np.abs(b[:, :n, n:]).max() / big, np.abs(b[:, n:, :n]).max() / big, *(np.abs(a[s] - b[:, s * n:(s + 1) * n, s * n:(s + 1) * n]).max() / big for s in (0, 1)))
    print(f"C1 exchange, F and S against plain sums over all pairs: largest difference {worst:.1e} of the largest entry")
    parts = [np.einsum("m,maa->", ch.w, f).real for f in (sum_tr(F, G), sum_tr(S, C))]
    print(f"C2 energy of the exchange at one age: {sum(parts):.1e}, its two halves +-{abs(parts[0]):.1e}: relative {abs(sum(parts)) / abs(parts[0]):.1e}")
    # fading, by solving the pressure of each pair: h_ab = 1/2 sum_p <(grad Q s_a)^H (grad Q s_b)>, s = 2 d_i a_j d_j e_i, finite expansion in polynomials
    h = ch.fading_of(R)
    y, wy = ch.y, ch.wy
    base = ch.k[-1] / ch.ij[-1]
    ng = len(y)
    from numpy.polynomial import legendre as Leg
    Dy = np.array([poly(np.eye(ng)[q], y, 1) for q in range(ng)]).T @ np.linalg.inv(Leg.legvander(y, ng - 1))
    np_ = ch.npress
    P0 = np.array([poly(np.eye(np_)[q], y) for q in range(np_)]).T
    P1 = np.array([poly(np.eye(np_)[q], y, 1) for q in range(np_)]).T

    def grads(key):
        e = waves[key][0]
        k = np.array([key[0] * base[0], 0, key[1] * base[1]])
        g = 1j * k[:, None, None, None] * e[None]
        g[1] = np.einsum("yz,izn->iyn", Dy, e)
        return g
    gr = {key: grads(key) for key in waves}
    miss = low = 0
    for m, (i, j) in enumerate(map(tuple, ch.ij)):
        tot = 0
        for p, (e, _, _) in waves.items():
            r = np.zeros((2 * n, 2 * n), complex)
            mm = [q for q in range(len(ch.k)) if tuple(ch.ij[q]) == (abs(p[0]), abs(p[1]))][0]
            for s in (0, 1):
                r[s * n:(s + 1) * n, s * n:(s + 1) * n] = np.conj(R[s][mm]) if p[0] < 0 else R[s][mm]
            src = 2 * np.einsum("ijyc,jiya->yca", gr[p], gr[i, j])
            q = np.array([(p[0] + i) * base[0], (p[1] + j) * base[1]])
            q2 = q @ q
            lo = 1 if q2 < 1e-14 else 0
            K = q2 * (P0 * wy[:, None]).T @ P0 + (P1 * wy[:, None]).T @ P1
            b = np.einsum("yn,yca->nca", P0 * wy[:, None], src)[lo:]
            sol = np.linalg.solve(K[lo:, lo:], b.reshape(len(b), -1)).reshape(b.shape)
            tot = tot + 0.5 * np.einsum("nca,cd,ndb->ab", b.conj(), np.conj(r), sol, optimize=True)
        for s in (0, 1):
            t = tot[s * n:(s + 1) * n, s * n:(s + 1) * n]
            miss = max(miss, np.abs(h[s][m] - t).max() / np.abs(t).max())
            low = min(low, np.linalg.eigvalsh(h[s][m])[0] / np.linalg.eigvalsh(h[s][m])[-1])
    print(f"C1 fading against the pressure solved pair by pair: {miss:.1e}; lowest eigenvalue over the largest {low:.1e}")


def sum_tr(A, B):
    return sum(a @ H(b) for a, b in zip(A, B))


def linear():
    ch = Channel(20, 4.0, 2.5, 2, 2, 5, 5)
    U = np.linalg.solve(ch.visc_U, ch.push_U)
    print(f"C3 laminar flow: largest miss of U = Re_tau (1 - y^2)/2 over its size {np.abs(ch.phi @ U - 10 * (1 - ch.y**2)).max() / 10:.1e}")
    # Orszag 1971: U = 1 - y^2, Re 10000, wave 1, v even
    c = Channel(10000, 2 * np.pi, 2 * np.pi, 1, 0, 30, 30)
    U = c.phi.T @ (c.wy * (1 - c.y**2))
    ev = np.linalg.eigvals(c.linear(U)[1][0]) * 1j
    best = ev[np.argmax(ev.imag)]
    print(f"C3 least stable wave: difference from the published one {abs(best - (0.23752649 + 0.00373967j)):.1e}")


def equal():
    """C4: equal energy in all motions of the span, no viscosity, no mean flow: exchange zero (fading as a number per wave, any age)"""
    ch = Channel(20, 4.0, 2.5, 2, 2, 4, 4)
    one = [np.broadcast_to(np.eye(ch.n, dtype=complex), (len(ch.k), ch.n, ch.n)).copy() for _ in (0, 1)]
    F, S = ch.exchange(one, one)
    print(f"C4 equal energy in all motions: exchange over its given half {max(np.abs(F[s] + S[s] + H(F[s] + S[s])).max() / np.abs(F[s]).max() for s in (0, 1)):.1e}")


def response():
    """C6: linear response to steady stirring with the mean flow held, marched, against the closed sum over decaying motions"""
    ch = Channel(20, 4.0, 2.5, 2, 2, 5, 5)
    U = np.linalg.solve(ch.visc_U, ch.push_U)
    L = ch.linear(U)
    _, Q = ch.stirred(U, 1.0)
    worst = [0, 0]
    for s in (0, 1):
        for m in range(len(ch.k)):
            lam, V = np.linalg.eig(L[s][m])
            Vi = np.linalg.inv(V)
            q = Vi @ Q[s][m] @ Vi.conj().T
            closed = V @ (-q / (lam[:, None] + lam.conj()[None])) @ V.conj().T
            for n, dt in enumerate((0.0008, 0.0004)):
                E, R = expm(dt * L[s][m][None])[0], 0 * Q[s][m]
                M, P = E, 0.5 * dt * (E @ Q[s][m] @ E.conj().T + Q[s][m])
                for _ in range(20):                          # doubling: 2^20 trapezoid steps
                    P, M = M @ P @ M.conj().T + P, M @ M
                worst[n] = max(worst[n], np.abs(P - closed).max() / np.abs(closed).max())
    print(f"C6 linear response, trapezoid steps 0.0008 and 0.0004 against the closed sum: {worst[0]:.1e}, {worst[1]:.1e}, order {np.log2(worst[0] / worst[1]):.2f}")


def caps():
    """the cap: conditions of the least value on made-up pairs; no allowed change is cheaper; two programs (Python, compiled) give one map"""
    from turbmom.v2_second_cap import cap, many
    rng, n = np.random.default_rng(1), 10
    cplx = lambda: rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    Ss, rs = [], []
    for _ in range(120):
        V = np.linalg.qr(cplx())[0]
        r = np.exp(-rng.choice([0.2, 0.7, 1.3]) * np.arange(n))[::-1]
        K = np.eye(n) + rng.choice([0.02, 0.3, 2]) * herm(cplx()) / n**0.5
        A = np.sqrt(r)[:, None] * (V @ K @ V.conj().T)
        Ss.append(A @ A.conj().T)
        rs.append(r)
    S, r = np.array(Ss), np.array(rs)
    first = (r <= 1e-8 * r[:, -1:]).sum(1)
    M, over, cuts, ok = many(S, r, first, 2)
    diff = cheaper = 0
    for a in range(len(S)):
        f = first[a]
        s, q, m = S[a][f:, f:], r[a][f:], M[a][f:, f:]
        diff = max(diff, np.abs((cap(s, q)[0] - m) * np.sqrt(q)).max() / np.sqrt(q[-1]))
        e, W = np.linalg.eigh(s)
        W = W * np.sqrt(np.maximum(e, 0))
        moved = np.linalg.norm(W - m @ W) ** 2
        for _ in range(20):                                   # any other allowed answer: a contraction near this one, times R^(1/2)
            Z = (m @ W) / np.sqrt(q)[:, None] + 10 ** rng.uniform(-4, 0) * cplx()[f:, f:] / n
            u, t, v = np.linalg.svd(Z)
            cheaper = max(cheaper, 1 - np.linalg.norm(W - np.sqrt(q)[:, None] * ((u * np.minimum(t, 1)) @ v)) ** 2 / max(moved, 1e-6 * q.sum()))
    print(f"C8 cap on {len(S)} made-up pairs, up to {cuts.max()} motions cut: without certificate {(~ok).sum()}, demand missed by {over.max():.0e} at most (relative, motion by motion)")
    print(f"C8 2400 other allowed answers: the best is cheaper by {max(cheaper, 0):.0e} of the energy moved; compiled against Python {diff:.0e}")


if __name__ == "__main__":
    for name in sys.argv[1:] or ["pairs", "linear", "equal", "response", "caps"]:
        globals()[name]()
