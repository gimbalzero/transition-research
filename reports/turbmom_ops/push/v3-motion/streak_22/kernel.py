"""Drain of a slow streak's cross-shear motion by smaller waves, age by age (../streak_miss_22.md).  Linear geometry only, no form is run.
A weak gradient c = d u2/d x3 acts for a moment on a field of waves; the field then goes on in the shear U1 = S x2.  What it does to the flux <w2 w3> an age a later:
K(a) = - d<w2 w3>(a)/dc, divided by its value at a = 0.  K > 0: drains the streak; K < 0: gives back.  Waves meet pressure, turning and straining in full; no loss."""
import numpy as np

n = 48
z, wz = np.polynomial.legendre.leggauss(n)
ph = (np.arange(2 * n) + 0.5) * np.pi / n
Zz, Ph = np.meshgrid(z, ph, indexing="ij")
r = np.sqrt(1 - Zz**2)
K0 = np.stack([r * np.cos(Ph), r * np.sin(Ph), Zz], -1).reshape(-1, 3)
W = (wz[:, None] * np.ones(2 * n) / (4 * n)).ravel()          # mean over directions
SH, C0 = np.zeros((3, 3)), np.zeros((3, 3))
SH[0, 1], C0[1, 2] = 1.0, 1.0


def rhs(k, M, A):
    k2 = np.einsum("ni,ni->n", k, k)
    kA = k @ A
    return -kA, -np.einsum("ij,njl->nil", A, M) + 2 * np.einsum("ni,nj,njl->nil", k, kA, M) / k2[:, None, None]


def go(k, M, A, T, m):
    h = T / m
    for _ in range(m):
        a = rhs(k, M, A)
        b = rhs(k + h / 2 * a[0], M + h / 2 * a[1], A)
        c = rhs(k + h / 2 * b[0], M + h / 2 * b[1], A)
        d = rhs(k + h * c[0], M + h * c[1], A)
        k = k + h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        M = M + h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
    return k, M


def flux(M):
    return np.einsum("n,ni,ni->", W, M[:, 1], M[:, 2])


def kernel(ages, before, eps=1e-3, m=40):
    """waves start round, live `before` in the shear, meet the impulse, live `age` more.  M: start frame -> now (R = M M^T)"""
    P = np.eye(3) - np.einsum("ni,nj->nij", K0, K0)
    k, M = go(K0, P, SH, before, m) if before else (K0, P)
    out = []
    for a in ages:
        v = [flux(go(*go(k, M, s * C0, eps, 4), SH, a, m)[1] if a else go(k, M, s * C0, eps, 4)[1]) for s in (1, -1)]
        out.append(-(v[0] - v[1]) / (2 * eps))
    return np.array(out)


if __name__ == "__main__":
    ages = np.linspace(0, 6, 25)
    pick = [0, 2, 4, 6, 8, 12, 16, 24]
    print("shear times age            ", "  ".join(f"{ages[i]:5.2f}" for i in pick))
    Ks = {}
    for b in (0.0, 0.5, 1.0):
        Kk = kernel(ages, b)
        Ks[b] = Kk
        print(f"K/K(0), before {b:3.1f} in shear", "  ".join(f"{Kk[i] / Kk[0]:5.2f}" for i in pick), f"   K(0) = {Kk[0]:.4f}")
    for b, Kk in Ks.items():
        s = []
        for mem in (0.25, 0.5, 1.0, 2.0, 4.0):                     # forgetting exp(-a/mem) by hand, S = 1
            f = np.exp(-ages / mem) * Kk / Kk[0]
            s.append(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(ages)))
        print(f"drain, in K(0)/S, for memory .25 .5 1 2 4 (times S), before {b}:", " ".join(f"{x:6.3f}" for x in s))
