"""Exploration, screen-grade, paper only: second computation of the shared-kick principle.  The whole three-swirl relation is solved from M T = sigma, with no
'one time per triad' and no table.  Page: reports/turbmom_ops/ideas/round_3/anselm/equations.md.  Units as in the first script.
Exact form of an isotropic, mirror-symmetric relation:  T_ijm = P(k)P(p)P(q) [A(k,p;q) d_ij k_m + A(p,q;k) d_jm p_i + A(q,k;p) d_mi q_j + B p_i q_j k_m],
A odd under exchange of its first two sizes, B odd under every exchange.  The source has A = U(q)[U(p) - U(k)], B = 0.
A and B are smooth functions: U U rho^(-2/3) times polynomials of degree D in z = (size/rho)^(2/3), rho^2 = k^2+p^2+q^2; coefficients by least squares over many shapes."""
import sys
from itertools import permutations, product
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_shared_kick as one  # noqa: E402
from turbmom_v2_shared_kick import U, given, n2, points, source, triad  # noqa: E402

dot = lambda a, b: np.sum(a * b, -1)
HOME = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)]  # 0 in the plane, 1 normal; the other four vanish by mirror symmetry
CYC = ((0, 1, 2), (1, 2, 0), (2, 0, 1))


def scalars(ks, D):
    """values of every basis function for the four scalars: array (4 scalars, functions, points)"""
    s2 = np.stack([n2(k) for k in ks])
    rho2 = s2.sum(0)
    z, u = (s2 / rho2) ** (1 / 3), s2 ** (-11 / 6) / (4 * np.pi)
    mono = [e for e in product(range(D + 1), repeat=3) if sum(e) <= D]
    pw = lambda i, e: z[i] ** e
    t = rho2 ** (-1 / 3)
    out = []
    for e in mono:  # U(q)[U(p) Q(k,p,q) - U(k) Q(p,k,q)]
        out.append([t * u[c] * (u[b] * pw(a, e[0]) * pw(b, e[1]) - u[a] * pw(b, e[0]) * pw(a, e[1])) * pw(c, e[2]) for a, b, c in CYC] + [0 * t])
    for e in mono:
        if e[0] > e[1]:  # U(k)U(p) times an odd polynomial
            out.append([t * u[a] * u[b] * (pw(a, e[0]) * pw(b, e[1]) - pw(b, e[0]) * pw(a, e[1])) * pw(c, e[2]) for a, b, c in CYC] + [0 * t])
    for e in mono:
        if e[0] > e[1]:  # B: odd under exchange
            tot = 0
            for a, b, c in permutations(range(3)):
                sign = 1 if (a, b, c) in CYC else -1
                tot = tot + sign * u[a] * u[b] * pw(a, e[0]) * pw(b, e[1]) * pw(c, e[2])
            out.append([0 * t, 0 * t, 0 * t, t * tot / rho2])
    return np.array(out).transpose(1, 0, 2)


def one_time(D):
    """combinations of the basis that equal theta(k,p,q) sigma with theta even under every exchange (choice C1 of the first forms)"""
    mono = [e for e in product(range(D + 1), repeat=3) if sum(e) <= D]
    orbits = sorted({tuple(sorted(e)) for e in mono})
    S = np.zeros((len(mono) + 2 * sum(e[0] > e[1] for e in mono), len(orbits)))
    for i, e in enumerate(mono):
        S[i, orbits.index(tuple(sorted(e)))] = 1
    return S


def contract(X, ks):
    """X[m][a]: three vectors per home direction a, already projected on member m.  Returns (4 home, 4 scalars, points)"""
    k, p, q = ks
    out = []
    for a, b, c in HOME:
        x, y, z = X[0][a], X[1][b], X[2][c]
        out.append([dot(x, y) * dot(z, k), dot(y, z) * dot(x, p), dot(z, x) * dot(y, q), dot(x, p) * dot(y, q) * dot(z, k)])
    return np.array(out)


def project(v, k):
    return v - k * (dot(v, k) / n2(k))[..., None]


def home(p, q):
    ks = triad(p, q)
    n = np.array([0, 1.0, 0])
    return ks, [[np.cross(n, k) / np.sqrt(k @ k), n] for k in ks]


def block(args):
    """four rows of M (home directions) by basis functions, and the source, for one shape"""
    p, q, full, m, lo, seed, D = args
    ks, F = home(p, q)
    l0, wt = points(ks, m, lo, seed)
    at_home = [k[None] for k in ks]
    G0 = contract([[f[None] for f in F[i]] for i in range(3)], at_home)[..., 0]
    basis0 = scalars(at_home, D)[..., 0]
    row, own = 0, np.zeros((4, 4))
    for sgn in (1, -1):
        l = sgn * l0
        g = wt * U(l) * n2(l) ** (-1 / 3) / 2
        e1 = np.cross(l, np.array([0.36, 0.48, 0.8]))
        e1 /= np.sqrt(n2(e1))[:, None]
        e2 = np.cross(l, e1) / np.sqrt(n2(l))[:, None]
        G = [0, 0, 0]
        for w in (e1, e2):
            hit = [[dot(w, ks[i])[:, None] * F[i][a] + full * dot(w, F[i][a])[:, None] * ks[i] for a in (0, 1)] for i in range(3)]
            for i in range(3):
                kap = ks[i] - l
                eta = [np.sum(g * dot(project(hit[i][a], kap), dot(w, ks[i])[:, None] * F[i][a] + full * w * dot(kap, F[i][a])[:, None])) for a in (0, 1)]
                own += np.diag([eta[h[i]] for h in HOME])
            for z, (i, j, r) in enumerate(((0, 1, 2), (0, 2, 1), (1, 2, 0))):
                moved = [None] * 3
                moved[i], moved[j], moved[r] = ks[i] - l, ks[j] + l, np.broadcast_to(ks[r], l.shape)
                X = [None] * 3
                X[i], X[j], X[r] = [project(v, moved[i]) for v in hit[i]], [project(v, moved[j]) for v in hit[j]], F[r]
                G[z] = G[z] + 2 * g * contract(X, moved)
        for z, (i, j, r) in enumerate(((0, 1, 2), (0, 2, 1), (1, 2, 0))):
            moved = [None] * 3
            moved[i], moved[j], moved[r] = ks[i] - l, ks[j] + l, np.broadcast_to(ks[r], l.shape)
            row = row + np.einsum("hsn,sfn->hf", G[z], scalars(moved, D), optimize=True)
    S = source(*at_home)[0]
    sig = np.array([np.einsum("ijm,i,j,m", S, F[0][a], F[1][b], F[2][c]) for a, b, c in HOME])
    return row + own @ G0 @ basis0, sig, G0 @ basis0


def shapes(n):
    """about n^2/2 shapes 1 >= p >= q, denser where the smallest member is small"""
    x = (np.arange(n) + 0.5) / n
    return [(max(q, 1 - q) + s * (1 - max(q, 1 - q)), q) for q in 0.004 ** (1 - x) * 0.99 for s in x[::2] ** 2 * 0.98 + 0.01]


def solve(pool, full, m, seed, D, n, lo):
    """whole relation in two norms, and the one-time form from the same rows"""
    sh = shapes(n)
    out = pool.map(block, [(p, q, full, m, lo, seed, D) for p, q in sh], chunksize=1)
    v = lambda x: U(np.array([x, 0, 0]))
    res = []
    for size in ([1 / (q * v(q) * v(p)) for p, q in sh], [q * np.sqrt(p * (1 - max(q, 1 - q)) / (v(q) * v(p))) for p, q in sh]):
        A = np.concatenate([o[0] * s for o, s in zip(out, size)])
        b = np.concatenate([o[1] * s for o, s in zip(out, size)])
        c = np.linalg.lstsq(A, b, rcond=1e-9)[0]
        along = np.array([o[1] @ (o[2] @ c) / (o[1] @ o[1]) for o in out])
        res.append((c, np.linalg.norm(A @ c - b) / np.linalg.norm(b), along))
    S = one_time(D)
    P = np.array([o[1] @ o[0] / (o[1] @ o[1]) for o in out]) @ S
    a = np.linalg.lstsq(P, np.ones(len(P)), rcond=1e-9)[0]
    res.append((S @ a, np.sqrt(np.mean((P @ a - 1) ** 2)), np.array([o[1] @ (o[2] @ S @ a) / (o[1] @ o[1]) for o in out])))
    return res


def flux(c, D, n=100):
    """energy handed down; (energy exchanged by the wave 1) / (rate at which that exchange is built); exchange-weighted mean of T along sigma (V3)"""
    x, wx = np.polynomial.legendre.leggauss(n)
    lq, wq = (x - 1) / 2 * np.log(1e4), wx / 2 * np.log(1e4)
    tot = num = den = v3 = all3 = 0
    for a, wa in zip(np.exp(lq), wq):
        lo = max(a, 1 - a)
        p = lo + (1 - lo) * (x + 1) / 2
        w = wa * a * wx * (1 - lo) / 2 * 16 * np.pi ** 2 * p * a
        v = np.array([triad(b, a) for b in p])
        k = [v[:, i] for i in range(3)]
        s = np.einsum("f,sfn->sn", c, scalars(k, D))
        d = np.eye(3)
        T = sum(s[r][:, None, None, None] * np.einsum(sub, d, k[r]) for r, sub in enumerate(("ij,nm->nijm", "jm,ni->nijm", "im,nj->nijm")))
        T = T + s[3][:, None, None, None] * np.einsum("ni,nj,nm->nijm", k[1], k[2], k[0])
        T = np.einsum("nia,njb,nmc,nabc->nijm", one.proj(k[0]), one.proj(k[1]), one.proj(k[2]), T, optimize=True)
        S0 = source(*k)
        th = np.sum(T * S0, (1, 2, 3)) / np.sum(S0 * S0, (1, 2, 3))
        got = [[given(X, k[0]), given(np.transpose(X, (0, 2, 1, 3)), k[1]), given(np.transpose(X, (0, 3, 1, 2)), k[2])] for X in (T, S0)]
        tot += np.sum(w * (got[0][1] * np.log(p) + got[0][2] * np.log(a)))
        for i, z in enumerate((np.ones_like(p), p, a * np.ones_like(p))):
            v3 += np.sum(w * sum(abs(y) for y in got[0]) * th * z ** (2 / 3))
            all3 += np.sum(w * sum(abs(y) for y in got[0]))
            num += np.sum(w * abs(got[0][i]))
            den += np.sum(w * abs(got[1][i]) * z ** (-2 / 3))
    return tot, num / den, v3 / all3


if __name__ == "__main__":
    for full in (0, 1):
        # the relation sigma * rho^(-2/3) put into both programs, same points (first program: smooth theta given in place of its table)
        keep = one.corners
        one.corners = lambda k, p, q: (np.zeros((1, len(k)), int), np.ones((1, len(k))), (n2(k) + n2(p) + n2(q)) ** (-1 / 3))
        first = one.wear((0.8, 0.5, full, 11, 1e-2, 5, (one.QS, one.SS)))[0].sum()
        one.corners = keep
        r, s, _ = block((0.8, 0.5, full, 11, 1e-2, 5, 0))
        print(f"check: wear of the source, this program {r[:, 0] @ s / (s @ s):.8f}, first program {first:.8f}")
    ko = lambda life, f: np.cbrt(life / f ** 2)
    with Pool(4) as pool:
        for full, names in ((0, "CA"), (1, "DB")):
            for D, m, sd, n, lo in ((4, 14, 1, 14, 1e-3), (4, 14, 2, 14, 1e-3), (3, 14, 1, 14, 1e-3), (5, 13, 3, 18, 1e-3), (4, 14, 1, 14, 1e-4)) + (((5, 15, 3, 18, 1e-3),) if not full else ()):
                r = solve(pool, full, m, sd, D, n, lo)
                print(f"kicks {'carry and stretch' if full else 'carry'}; degree {D}, 2^{m} points, draw {sd}, {len(shapes(n))} shapes, smallest l {lo:g}", flush=True)
                for (c, miss, along), norm in zip(r[:2], (0, 1)):
                    f, life, _ = flux(c, D)
                    print(f"   form {names[0]} norm {norm}: equation missed by {miss:.1%}; relation along its source {along.min():.3f} to {along.max():.3f} ({int((along <= 0).sum())} <= 0); flux {f:.4f};  "
                          f"Ko: W1 {ko(life, f):.3f}, W2 {ko(3 * life, f):.3f}, W3 {ko(0.75 * life, f):.3f}")
                if m == 15:
                    print("   form C, relation over source by shape (p, q: value): " + "; ".join(f"{p:.2f}, {q:.3f}: {t:.2f}" for (p, q), t in list(zip(shapes(n), along))[::9]))
                c, miss, along = r[2]
                f, _, v3 = flux(c, D)
                h = scalars([np.array([[1.0 + d, 0, 0]]) for d in (1e-4, 0, -1e-4)], D)[0, :, 0] @ c  # theta next to three equal sizes
                h0 = scalars([np.array([[1.0 + d, 0, 0]]) for d in (1e-4, 0, -1e-4)], 0)[0, 0, 0] * 3 ** (1 / 3)
                t1 = h / h0
                print(f"   form {names[1]}: equation missed by {miss:.1%}; theta {along.min():.3f} to {along.max():.3f} ({int((along <= 0).sum())} <= 0), theta(1,1,1) {t1:.3f}; flux {f:.4f};  "
                      f"Ko: V1 {ko(t1, f):.3f}, V2 {ko(3 * t1, f):.3f}, V3 {ko(v3, f):.3f}")
