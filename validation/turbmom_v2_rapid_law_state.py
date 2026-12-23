"""What the rapid pressure part can depend on (reports/turbmom_ops/b1d/v2_rapid_law.md, points 1 and 2). Linear theory and algebra only: no split data, ours or published.
Axes 1 stream, 2 gradient, 3 span; S = 1; Omega_3 = -R S/2. M_ijkl = <u_i u_j n_k n_l>, n the direction of the wave vector; over q^2 = 2k.
R_ij = M_ijkk (stress), D_ij = M_kkij (dimensionality), Q*_ijk = symmetric part of e_ipq M_pjqk (stropholysis).  phi: rapid pressure-strain with the Coriolis part, over S k;
three numbers: 11-22, 33, 12."""
import itertools
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import linprog

I = np.eye(3)
E = np.zeros((3, 3, 3))
for p_, s_ in (((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)):
    E[p_] = s_


def dirs(nm, nph):
    x, w = np.polynomial.legendre.leggauss(nm)
    ph = 2 * np.pi * (np.arange(nph) + .5) / nph
    c, p = np.meshgrid(x, ph, indexing="ij")
    s = np.sqrt(1 - c * c)
    return np.stack([s * np.cos(p), s * np.sin(p), c], -1).reshape(-1, 3), np.repeat(w, nph) / (2 * nph)


def linear_theory(R, T, dt=.02, every=10, nm=48, nph=96):
    """rapid distortion of isotropic turbulence: [(S t, M not normalised)]"""
    Om = -R / 2
    k0, w = dirs(nm, nph)
    A = I - np.einsum("ni,nj->nij", k0, k0)

    def k(t):
        q = k0.copy()
        q[:, 1] -= t * k0[:, 0]
        return q

    def f(t, A):
        q = k(t)
        u, v = A[:, 0], A[:, 1]
        ph = (2 * (1 - Om) * q[:, 0, None] * v + 2 * Om * q[:, 1, None] * u) / (q * q).sum(1)[:, None]
        F = np.zeros_like(A)
        F[:, 0], F[:, 1] = -v + 2 * Om * v, -2 * Om * u
        return F + q[:, :, None] * ph[:, None, :]

    def M(t, A):
        q = k(t)
        n = q / np.linalg.norm(q, axis=1)[:, None]
        return np.einsum("n,nij,nk,nl->ijkl", w, np.einsum("nia,nja->nij", A, A), n, n, optimize=True)
    t, out = 0., [(0., M(0., A))]
    for i in range(int(round(T / dt))):
        a = f(t, A)
        b = f(t + dt / 2, A + dt / 2 * a)
        c = f(t + dt / 2, A + dt / 2 * b)
        A = A + dt / 6 * (a + 2 * b + 2 * c + f(t + dt, A + dt * c))
        t += dt
        if (i + 1) % every == 0:
            out.append((round(t, 6), M(t, A)))
    return out


def B(R):
    m = np.zeros((3, 3))
    m[0, 1], m[1, 0] = 1 + R / 2, -R / 2
    return m


def three(p):
    return 2 * np.array([p[0, 0] - p[1, 1], p[2, 2], p[0, 1]])


def phi(M, R):
    X = 2 * np.einsum("mn,nimj->ij", B(R), M)
    return three(X + X.T)


def parts(M):
    q2 = np.einsum("iikk", M)
    m = M / q2
    T = np.einsum("apq,pbqc->abc", E, m)
    return m, np.einsum("ijkk->ij", m), np.einsum("kkij->ij", m), sum(np.transpose(T, p) for p in itertools.permutations(range(3))) / 6


def M_rd(r, d):
    """the part of M fixed by R and D: isotropic forms linear in them; every coefficient follows from the two contractions and continuity"""
    a, b = r - I / 3, d - I / 3
    t = lambda x: np.einsum("ik,jl->ijkl", x, I) + np.einsum("il,jk->ijkl", x, I) + np.einsum("jk,il->ijkl", x, I) + np.einsum("jl,ik->ijkl", x, I)
    return (2 * np.einsum("ij,kl->ijkl", I, I) / 15 - (np.einsum("ik,jl->ijkl", I, I) + np.einsum("il,jk->ijkl", I, I)) / 30
            + (11 * np.einsum("ij,kl->ijkl", a, I) + 4 * np.einsum("ij,kl->ijkl", I, a) + 4 * np.einsum("ij,kl->ijkl", b, I) + 11 * np.einsum("ij,kl->ijkl", I, b)) / 21
            - (t(a) + t(b)) / 7)


def M_q(Q):
    X = np.einsum("ikp,pjl->ijkl", E, Q)
    return (X + X.transpose(1, 0, 2, 3) + X.transpose(0, 1, 3, 2) + X.transpose(1, 0, 3, 2)) / 4


def stress_only(r, R, g1s, g3s, g4, g5):
    b = r - I / 3
    G = np.array([[0, 1., 0], [0, 0, 0], [0, 0, 0]])
    S, W = (G + G.T) / 2, (G - G.T) / 2 * (1 + R)
    a = b @ S + S @ b
    return .5 * three(((.8 - g3s * np.sqrt((b * b).sum())) * S + g4 * (a - np.trace(a) * I / 3) + g5 * (b @ W.T + W @ b.T)) + g1s * 2 * b[0, 1] * b)


def span(M, R, level, U, N):
    """smallest and largest phi over all sets of eddies (velocity at right angles to n, weights not negative) with the same r (level 1), and d (2), and Q* (3)"""
    m, r, d, Q = parts(M)
    ix = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
    A, v = [U[:, i] * U[:, j] for i, j in ix], [r[i] for i in ix]
    if level > 1:
        A, v = A + [N[:, i] * N[:, j] for i, j in ix[:2] + ix[3:]], v + [d[i] for i in ix[:2] + ix[3:]]
    if level > 2:
        c = np.cross(U, N)                                # e_apq u_p n_q
        for a, b, e in itertools.combinations_with_replacement(range(3), 3):
            if (a, b, e) in ((0, 2, 2), (1, 2, 2), (2, 2, 2)):
                continue                                  # fixed by the vanishing trace
            q = sum(c[:, p[0]] * U[:, p[1]] * N[:, p[2]] for p in itertools.permutations((a, b, e))) / 6
            A, v = A + [q], v + [Q[a, b, e]]
    s = np.einsum("mn,tm,tn->t", B(R), N, U)
    X = 2 * np.einsum("t,ti,tj->tij", s, U, N)
    X = X + X.transpose(0, 2, 1)
    out = []
    for p in 2 * np.array([X[:, 0, 0] - X[:, 1, 1], X[:, 2, 2], X[:, 0, 1]]):
        lim = [linprog(z * p, A_eq=np.array(A), b_eq=np.array(v), bounds=(0, None), method="highs") for z in (1, -1)]
        out.append("%+.2f to %+.2f" % (lim[0].fun, -lim[1].fun) if all(o.status == 0 for o in lim) else "none")
    return "; ".join(out)


rms = lambda x: np.sqrt(np.mean(x**2))
MODELS = (("LRR", (0, 0, 1.75, 1.31)), ("isotropisation of production", (0, 0, 1.2, 1.2)), ("SSG's linear part", (1.8, 1.3, 1.25, .4)))

if __name__ == "__main__":
    runs = {R: linear_theory(R, 14.) for R in (0., -.5, -1.)}
    print("1. What is left of M after R, D and Q* are taken out is fully symmetric and without trace (nine numbers, five in plane flow): largest other part")
    worst = 0
    for R, s in runs.items():
        for t, M in s[::5]:
            m, r, d, Q = parts(M)
            X = m - M_rd(r, d) - M_q(Q)
            Y = sum(np.transpose(X, p) for p in itertools.permutations(range(4))) / 24
            worst = max(worst, abs(X - Y).max(), abs(np.einsum("iikl", X)).max())
    print(f"   {worst:.0e} over all rates and times")
    print("\n2. Exact rapid part (over S k: 11-22, 33, 12) against forms, rms error of the three numbers. 'life T': linear-theory states averaged with weight exp(-S t/T), a steady stand-in, not a flow")
    print("   state                      b11   b22   b12  | exact              | LRR   IP    SSG lin. | R, D linear   R, D, Q* linear (no constants)")
    pick = {}
    for R, s in runs.items():
        ts = np.array([x[0] for x in s])
        case = [(f"S t {t:.0f}", dict(s)[t]) for t in (1., 2., 4., 8.)] + [(f"life {T:g}", sum(w * x[1] for w, x in zip(np.exp(-ts / T), s))) for T in (1., 1.5)]
        for name, M in case:
            m, r, d, Q = parts(M)
            e, b = phi(m, R), r - I / 3
            pick[R, name] = M
            print(f"   R {R:+.1f} {name:8s}            {b[0,0]:+.2f} {b[1,1]:+.2f} {b[0,1]:+.2f} | " + " ".join("%+.2f" % x for x in e) + "  | " + " ".join("%.3f" % rms(stress_only(r, R, *c) - e) for _, c in MODELS)
                  + f"    | {rms(phi(M_rd(r, d), R) - e):.3f}         {rms(phi(M_rd(r, d) + M_q(Q), R) - e):.3f}")
    print("   check of the scale: isotropy gives 33, 12 = " + " ".join("%.3f" % x for x in stress_only(I / 3, 0., 0, 0, 1.75, 1.31)[1:]) + " and exactly " + " ".join("%.3f" % x for x in phi(parts(runs[0.][0][1])[0], 0.)[1:]))
    print("\n3. How far the rapid part is fixed by the state: range over all possible sets of eddies with the same tensors (finite set of directions: the true range is at least this wide)")
    n, _ = dirs(20, 40)
    a = np.cross(n, [.31, .52, .8])
    a /= np.linalg.norm(a, axis=1)[:, None]
    ang = np.pi * np.arange(12) / 12
    U = (np.cos(ang)[:, None, None] * a + np.sin(ang)[:, None, None] * np.cross(n, a)).reshape(-1, 3)
    N = np.tile(n, (12, 1))
    for R, name in ((0., "life 1.5"), (-.5, "life 1"), (-1., "life 1.5")):
        M = pick[R, name]
        print(f"   R {R:+.1f} {name}: exact " + "; ".join("%+.2f" % x for x in phi(parts(M)[0], R)))
        for lev, what in ((1, "same R         "), (2, "same R, D      "), (3, "same R, D, Q*  ")):
            print(f"      {what} {span(M, R, lev, U, N)}", flush=True)
    print("\n4. D against R in linear theory from isotropy: d_ij - 1/3 over r_ij - 1/3 (11, 22, 12)")
    for R, s in runs.items():
        print(f"   R {R:+.1f}: " + "; ".join(f"S t {t:.0f} " + "/".join("%+.2f" % (x / y if abs(y) > 5e-3 else np.nan) for x, y in zip((d - I / 3)[[0, 1, 0], [0, 1, 1]], (r - I / 3)[[0, 1, 0], [0, 1, 1]])) for t in (.2, 1., 2., 4., 8.) for _, r, d, _ in [parts(dict(s)[t])]))
    print("\n5. The mode uniform along x and y in runs from a fast start at R = -0.5, no viscosity: its energy grows as cosh(S t), k by linear theory")
    for t in (4., 6., 8.):
        K = np.einsum("iikk", dict(runs[-.5])[t]) / np.einsum("iikk", runs[-.5][0][1])
        print(f"   S t {t:.0f}: mode's energy x {np.cosh(t):.0f}, k x {K:.0f}: its share grows {np.cosh(t)/K:.0f} times")
    print("   all waves uniform along the stream (kx = 0), isotropic start: their mean energy grows by the factor below; over k's growth it is the factor of their share")
    for R in (0., -.5, -1.):
        th = 2 * np.pi * (np.arange(720) + .5) / 720
        g2 = np.sin(th)**2                                # (kz/k)^2; with kx = 0 the wave vector doesn't turn
        for t in (4., 6., 8.):
            grow = []
            for z2 in g2:
                L = np.array([[0, -(1 + R)], [R * z2, 0]])  # du/dt, dv/dt after the pressure; w follows from continuity: w^2 = v^2 (1 - z2)/z2
                lam, V = np.linalg.eig(L.astype(complex) + 1e-12 * np.array([[1, 2], [3, 4]]))
                P = (V * np.exp(lam * t)) @ np.linalg.inv(V)
                N = np.diag([1, 1 / np.sqrt(max(z2, 1e-12))])   # energy norm of (u, v)
                X = N @ P @ np.linalg.inv(N)
                grow.append((abs(X)**2).sum() / 2)
            K = np.einsum("iikk", dict(runs[R])[t]) / np.einsum("iikk", runs[R][0][1])
            print(f"      R {R:+.1f} S t {t:.0f}: waves x {np.mean(grow):.0f}, k x {K:.1f}: share x {np.mean(grow)/K:.1f}")
