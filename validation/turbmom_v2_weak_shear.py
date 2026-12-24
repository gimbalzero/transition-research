"""Exploration, screen-grade, paper only: small swirls in weak uniform shear, fifth form (reports/turbmom_ops/ideas/v2_equation_5.md) without walls.   Page: ideas/v2_weak_shear.md.
Round state R0 = Ko/(4 pi) e^(2/3) k^(-11/3) P, rate h = A0 e^(1/3) k^(2/3), Ko and A0 outputs.  To first order in the mean gradient G_mn = dU_m/dx_n (symmetry leaves only these):
   dR_ij = e^(1/3) k^(-13/3) [ A (P_im P_jn + P_in P_jm) + B P_ij k_m k_n / k^2 ] G_mn,      dh = g (k_m k_n / k^2) G_mn.
A, B, g follow from:  exact linear action of the shear on R0 + change of the exchange = 0,   and from the equation for h.  No number put in.
Demands written before the run:
 (1) R0 is steady: exchange of the power law is zero (below 1e-3 of its gain part);   (2) two grids agree within 2% in A and B;
 (3) A in [-0.19, -0.13] and B in [-0.50, -0.34]: the range of the three published sets with their errors (Yoshida, Ishihara & Kaneda 2003: -0.16 +- 0.03, -0.40 +- 0.06;
     -0.15 +- 0.01, -0.48 +- 0.02; wind tunnel there -0.17, -0.45).  Known to the author before: not blind, but nothing is adjusted.
JUDGED: demand (3) compares an endless range with measurements in short ones, so its FAILS is no verdict on the form (judge/version2_weak_shear_audit.md).
Changed after the first run, demands untouched: points clustered at p = 0 as x^1.5 instead of x^3.  With x^3 the smallest wave is 1e-10 and rounding spoils the cancellation
of the largest eddies: the grids disagreed (A -0.20 and 0.01).  Exponents 1.5 and 2 now both printed.   Added: (0) the formulas against a second, separately written version."""
import numpy as np

FLUX = 0.3433 / 1.3428 ** 2


CLUSTER = 1.5


def grid(n, nphi=8):
    """p with |p| < |q|, q = k - p, k = z: clustered at p = 0"""
    x, w = np.polynomial.legendre.leggauss(n)
    x, w = (x + 1) / 2, w / 2
    P, W = [], []
    for part in range(2):
        if part == 0:                                          # p < 1/2: all directions
            p, dp = 0.5 * x ** CLUSTER, 0.5 * CLUSTER * x ** (CLUSTER - 1) * w
            lo, hi = -np.ones(n), np.ones(n)
        else:                                                  # p > 1/2: mu < 1/(2 p)
            t, dt = x ** 1.5, 1.5 * x ** 0.5 * w
            p, dp = 0.5 / t, 0.5 * dt / t ** 2
            lo, hi = -np.ones(n), 0.5 / p
        for a, da, l, h in zip(p, dp, lo, hi):
            mu, dmu = l + (h - l) * x, (h - l) * w
            for f in 2 * np.pi * (np.arange(nphi) + 0.5) / nphi:
                s = np.sqrt(1 - mu ** 2)
                P.append(np.stack([a * s * np.cos(f), a * s * np.sin(f), a * mu], 1))
                W.append(a * a * da * dmu * 2 * np.pi / nphi)
    return np.concatenate(P), np.concatenate(W)


unit = lambda k: k / np.linalg.norm(k, axis=-1, keepdims=True)
proj = lambda k: np.eye(3) - unit(k)[..., :, None] * unit(k)[..., None, :]


class State:
    def __init__(self, Ko, A0, G, A=0.0, B=0.0, g=0.0, eps=0.0):
        self.Ko, self.A0, self.G, self.v, self.eps = Ko, A0, (G + G.T) / 2, (A, B, g), eps

    def R(self, k):
        n, P, u = np.linalg.norm(k, axis=-1)[..., None, None], proj(k), unit(k)
        s = np.einsum("...m,mn,...n->...", u, self.G, u)[..., None, None]
        return self.Ko / (4 * np.pi) * n ** (-11 / 3) * P + self.eps * n ** (-13 / 3) * (2 * self.v[0] * P @ self.G @ P + self.v[1] * P * s)

    def h(self, k):
        u = unit(k)
        return self.A0 * np.linalg.norm(k, axis=-1) ** (2 / 3) + self.eps * self.v[2] * np.einsum("...m,mn,...n->...", u, self.G, u)


k = np.array([0, 0, 1.0])
Pk = proj(k)


def exchange(S, p, w, parts=False):
    """2 Q + D R + h.c. at k = z; the half |p| < |q| with both orders of the pair"""
    q = k - p
    Rk, th = S.R(k), w / (S.h(k) + S.h(p) + S.h(q))
    gain, D = 0, 0
    for a, b in ((p, q), (q, p)):
        Ra, Rb = S.R(a), S.R(b)
        gain = gain + 2 * np.einsum("n,nij,n->ij", th, Ra, Rb[:, 2, 2]) + 2 * np.einsum("n,ni,nj->ij", th, Ra[:, :, 2], Rb[:, 2, :])
        Pb = proj(b)
        # v from a, answer w in b:  -k_j b_l [R_an P_jn z_l + R_al P_jn z_n + P_an R_jn z_l + P_an R_jl z_n]
        M = np.einsum("nac,nc,nl->nal", Ra, Pb[:, 2], b) + np.einsum("nal,nl,nm->nam", Ra, b, Pb[:, 2]) + np.einsum("nac,nc,nl->nal", Pb, Ra[:, 2], b) \
            + Pb * np.einsum("nl,nl->n", Ra[:, 2], b)[:, None, None]
        D = D - np.einsum("n,nal->al", th, M)
    gain, D = Pk @ gain @ Pk, Pk @ D @ Pk
    return (gain, D @ Rk + (D @ Rk).T) if parts else gain + D @ Rk + (D @ Rk).T


def fade(S, p, w):
    t = 0
    for a, b in ((p, k - p), (k - p, p)):
        # result wave k + a or k - a: same by symmetry of R; b = k - a
        t = t + (w * np.log(np.linalg.norm(b, axis=1)) ** 2 * S.R(a)[:, 2, 2] / (S.h(k) + S.h(a) + S.h(b))).sum()
    return t


def shear(Ko, G):
    """exact linear action on R0 at k = z: -G R - R G^T + 2 k k.(G R)/k^2 + h.c. + (k_m G_mn d/dk_n) R"""
    S = State(Ko, 1.0, G)
    R = S.R(k)
    L = -G + 2 * np.outer(k, k @ G)
    d = 1e-4
    adv = (S.R(k + d * (k @ G)) - S.R(k - d * (k @ G))) / (2 * d)
    F = L @ R + (L @ R).T + adv
    return Pk @ F @ Pk


def solve(n):
    p, w = grid(n)
    one = State(1.0, 1.0, np.zeros((3, 3)))
    # A0 = Ko c / A0 and 1 = FLUX Ko^2 / A0
    c = fade(one, p, w)
    Ko = (c / FLUX ** 2) ** (1 / 3)
    A0 = FLUX * Ko ** 2
    gain, loss = exchange(State(Ko, A0, np.zeros((3, 3))), p, w, True)
    bal = abs(np.trace(gain + loss) / np.trace(gain))
    Ga, Gb = np.diag([-0.5, -0.5, 1.0]), np.diag([1.0, -1.0, 0])

    def out(v, eps):
        a, b = State(Ko, A0, Ga, *v, eps), State(Ko, A0, Gb, *v, eps)
        Ta, Tb = exchange(a, p, w), exchange(b, p, w)
        return np.array([Ta[0, 0] + Ta[1, 1], Tb[0, 0] - Tb[1, 1], fade(a, p, w) - a.h(k)])

    e = 1e-3
    M = np.stack([(out(v, e) - out(v, -e)) / (2 * e) for v in np.eye(3)], 1)
    Fa, Fb = shear(Ko, Ga), shear(Ko, Gb)
    x = np.linalg.solve(M, -np.array([Fa[0, 0] + Fa[1, 1], Fb[0, 0] - Fb[1, 1], 0]))
    return Ko, A0, bal, x


def trio(k, p, q, Rk, Rp, Rq):
    """gain and loss at k = p + q from du_i = -i/2 M_ijn u_j(p) u_n(q) alone, waiting time left out"""
    def M(x):
        return np.einsum("j,in->ijn", x, proj(x)) + np.einsum("n,ij->ijn", x, proj(x))
    gain = 2 * np.einsum("iab,jcd,ac,bd->ij", M(k), M(k), Rp, Rq)
    D = -np.einsum("iab,bcj,ac->ij", M(k), M(q), Rp) - np.einsum("iab,acj,bc->ij", M(k), M(p), Rq)
    return gain, D @ Rk + (D @ Rk).T


def formulas():
    rng = np.random.default_rng(1)
    e1 = e2 = 0
    for _ in range(100):
        a, b = rng.normal(size=(2, 3))
        X = [proj(x) @ (lambda y: y @ y.T)(rng.normal(size=(3, 3))) @ proj(x) for x in (a, b, a - b)]
        t = [trio(a, b, a - b, *X), trio(b, a, b - a, X[1], X[0], X[2]), trio(a - b, a, -b, X[2], X[0], X[1])]
        e1 = max(e1, abs(sum(np.trace(g + l) for g, l in t)) / sum(np.trace(g) for g, l in t))
        S = State(2.0, 0.8, np.array([[-0.3, 0.2, 0], [0.2, -0.7, 0], [0, 0, 1.0]]), -0.2, 0.3, -0.5, 0.05)
        q = k - b
        g, l = exchange(S, b[None], np.ones(1), True)
        g2, l2 = trio(k, b, q, S.R(k), S.R(b), S.R(q))
        e2 = max(e2, abs(g + l - (g2 + l2) / (S.h(k) + S.h(b) + S.h(q))).max() / abs(g).max())
    G = rng.normal(size=(3, 3))
    G -= np.eye(3) * np.trace(G) / 3

    def moved(dt):                                  # waves and swirls carried by the mean flow for a short time
        k0 = k + dt * (k @ G)
        m = (k0 + k) / 2
        A = np.eye(3) + dt * (-G + 2 * np.outer(m, m @ G) / (m @ m))
        return A @ State(1.0, 1.0, G).R(k0) @ A.T
    F = shear(1.0, G)
    return e1, e2, abs(Pk @ (moved(1e-4) - moved(-1e-4)) @ Pk / 2e-4 - F).max() / abs(F).max()


if __name__ == "__main__":
    e = formulas()
    print("(0) each trio conserves energy; exchange and shear equal a second version:", "holds" if max(e) < 1e-6 else "FAILS")
    r = []
    for CLUSTER in (2.0, 1.5):
        for n in (32, 48):
            r.append(solve(n))
            print("cluster %.1f, grid %d: Ko %.3f  A0 %.3f   A %.3f  B %.3f  g %.3f" % (CLUSTER, n, *r[-1][:2], *r[-1][3]))
    x, y = np.array([z[3] for z in r]), r[-1][3]
    print("(1) round state steady:", "holds" if max(z[2] for z in r) < 1e-3 else "FAILS")
    print("(2) converged:", "holds" if np.abs(x[:, :2] / y[:2] - 1).max() < 0.02 else "FAILS")
    for name, v, lo, hi in (("A", y[0], -0.19, -0.13), ("B", y[1], -0.50, -0.34)):
        print("(3) %s = %.3f, asked %.2f to %.2f:" % (name, v, lo, hi), "holds" if lo <= v <= hi else "FAILS")
    s = lambda a, b: 4 * np.pi / 15 * (7 * a - b)
    print("momentum carried per wave number, -E12/(e^(1/3) S k^(-7/3)): %.3f; published sets give %.3f, %.3f, %.3f" % (-s(*y[:2]), -s(-0.16, -0.40), -s(-0.15, -0.48), -s(-0.17, -0.45)))
