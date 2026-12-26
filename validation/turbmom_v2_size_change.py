"""Exploration, screen-grade, paper only, no data: does the "size change" fading rate exist between walls?   Page: reports/turbmom_ops/ideas/v2_size_change.md (idea: Rafael; tested by someone else).
C = [ln Lam, M_a],  Lam = (Stokes operator with no slip)^(1/2),  M_a u = P(curl u x a);   rate of a swirl u:  |C u|^2, summed over the modes it can turn into, times a time.
One wave u (k), one stirring wave a (p), result q = k + p, half width 1.  Everything in Stokes modes:  C_mn = (ln L_m - ln L_n)/2 <mode m of q, curl u_n x a>,  L = eigenvalue.
Demands written before the run:  (0) Stokes modes right: the vorticity ones have L = k^2 + (n pi/2)^2 (1e-6);  (1) uniform a along the wall gives zero (1e-8 of the uncommuted size);
(2) |C u|^2 for the 1st, 5th, 10th u-mode settles: from 80 to 160 result modes it changes by less than 2%;  (3) the fading itself, |C^T C u|, settles the same way (u-modes up to 80, 160);
(4) small stirring swirls don't blow up: for a of unit energy and mode number l, |C u|^2 grows more slowly than l^(4/3) from l = 10 to 60 (what a k^(-5/3) spectrum with its turnover time needs).
First run discarded: demand (0) missed, the set of functions lacked the lowest ones.  Demands unchanged."""
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np  # noqa: E402
import scipy.linalg as sl  # noqa: E402
from numpy.polynomial import legendre as G  # noqa: E402

NB = 220
y, w = G.leggauss(500)


def basis(clamped):
    """Shen's combinations of Legendre polynomials: vanish at the walls (with slope if clamped); value and two derivatives"""
    out = []
    for j in range(NB):
        c = np.zeros(j + 5)
        if clamped:
            c[j], c[j + 2], c[j + 4] = 1, -2 * (2 * j + 5) / (2 * j + 7), (2 * j + 3) / (2 * j + 7)
        else:
            c[j], c[j + 2] = 1, -1
        c /= np.sqrt((w * G.legval(y, G.legder(c)) ** 2).sum())
        out.append([G.legval(y, c), G.legval(y, G.legder(c)), G.legval(y, G.legder(c, 2))])
    return np.array(out)


VB, EB = basis(True), basis(False)


def modes(kx, kz):
    """Stokes modes of a wave, unit energy, ordered by eigenvalue: velocity and its y-derivative (3, mode, y)"""
    k2 = kx * kx + kz * kz
    a = lambda f, g: np.einsum("iq,jq,q->ij", f, g, w)
    M = a(VB[:, 1], VB[:, 1]) / k2 + a(VB[:, 0], VB[:, 0])
    K = a(VB[:, 2], VB[:, 2]) / k2 + 2 * a(VB[:, 1], VB[:, 1]) + k2 * a(VB[:, 0], VB[:, 0])
    lv, X = sl.eigh(K, M)
    le, Z = sl.eigh(a(EB[:, 1], EB[:, 1]) + k2 * a(EB[:, 0], EB[:, 0]), a(EB[:, 0], EB[:, 0]) / k2)
    le = le / k2
    keep = NB - 60
    v = np.einsum("jdq,jm->dmq", VB, X[:, :keep])
    e = np.einsum("jdq,jm->dmq", EB, Z[:, :keep])
    z = 0 * v[0]
    u = [np.array([1j * kx * v[d + 1], k2 * v[d], 1j * kz * v[d + 1]]) / k2 for d in (0, 1)]
    h = [np.array([-1j * kz * e[d], z, 1j * kx * e[d]]) / k2 for d in (0, 1)]
    lam = np.r_[lv[:keep], le[:keep]]
    o = np.argsort(lam)
    return lam[o], np.concatenate([u[0], h[0]], 1)[:, o], np.concatenate([u[1], h[1]], 1)[:, o], le


def curl(u, du, k):
    return np.array([du[2] - 1j * k[1] * u[1], 1j * k[1] * u[0] - 1j * k[0] * u[2], 1j * k[0] * u[1] - du[0]])


k, p = np.array([1.0, 2.0]), np.array([1.5, -3.0])
lk, uk, dk, le = modes(*k)
lq, uq, _, _ = modes(*(k + p))
lp, ap, _, _ = modes(*p)
# a computed mode's sign is free and changes with the processor, and the stirrer below adds two modes: signs fixed so that the streamwise part times -i is positive next to the lower wall.
# The word of demand (2) hangs on this choice: with the other relative sign it holds instead of failing
ap = ap * np.sign(ap[0, :, 0].imag)[None, :, None]
print("(0) vorticity modes right:", bool(np.abs(le[:60] / (k @ k + (np.arange(1, 61) * np.pi / 2) ** 2) - 1).max() < 1e-6))
om = curl(uk, dk, k)


def C(a, um=uq, lm=lq):
    f = np.array([om[1] * a[2] - om[2] * a[1], om[2] * a[0] - om[0] * a[2], om[0] * a[1] - om[1] * a[0]])
    M = np.einsum("imq,inq,q->mn", um.conj(), f, w)
    return M, (np.log(lm)[:, None] - np.log(lk)[None]) / 2 * M


flat = np.array([np.ones(len(y)), 0 * y, np.ones(len(y))])
M0, C0 = C(flat, uk, lk)
print("(1) uniform carrying gives no fading:", bool(np.linalg.norm(C0[:80, :80]) < 1e-8 * np.linalg.norm(M0[:80, :80])), " (uncommuted size %.1f)" % np.linalg.norm(M0[:80, :80], 2))
_, c = C(ap[:, 3] + 0.5 * ap[:, 4])
cols = [0, 4, 9]
S = {n: (np.abs(c[:n, cols]) ** 2).sum(0) for n in (20, 40, 80, 160, 320)}
print("(2) |C u|^2 with 20, 40, 80, 160 and (shown only) 320 result modes:")
for i, j in enumerate(cols):
    print("    u-mode %2d: " % (j + 1), " ".join("%8.4f" % S[n][i] for n in S))
ok2 = all(abs(S[160][i] / S[80][i] - 1) < 0.02 for i in range(3))
print("   ", "holds" if ok2 else "FAILS")
F = {n: np.linalg.norm(c[:160, :n].conj().T @ c[:160, cols], axis=0) for n in (20, 40, 80, 160)}
print("(3) |C^T C u| with 20, 40, 80, 160 u-modes:")
for i, j in enumerate(cols):
    print("    u-mode %2d: " % (j + 1), " ".join("%8.4f" % F[n][i] for n in F))
print("   ", "holds" if all(abs(F[160][i] / F[80][i] - 1) < 0.02 for i in range(3)) else "FAILS")
ls = np.arange(10, 61)
g = np.array([(np.abs(C(ap[:, l])[1][:160, 0]) ** 2).sum() for l in ls])
sl4 = np.polyfit(np.log(ls), np.log(g), 1)[0]
print("(4) growth with the mode number of the stirring swirl: l^%.2f:" % sl4, "holds" if sl4 < 4 / 3 else "FAILS")
# after the verdict, a diagnosis without a demand: how the share of a single result mode falls with its number m (steeper than m^-1: the sum ends)
m = np.arange(1, 321)
print("diagnosis: shares |M|^2 of the result modes without the logarithm fall as")
for j in cols:
    M = np.abs(C(ap[:, 3] + 0.5 * ap[:, 4])[0][:320, j]) ** 2
    e = []
    for a, b in ((20, 80), (80, 320)):
        # sums over blocks: modes alternate between kinds and parities
        ed = np.unique(np.geomspace(a, b, 7).astype(int))
        s = np.array([M[u:v].sum() / (v - u) for u, v in zip(ed[:-1], ed[1:])])
        e.append(np.polyfit(np.log(np.sqrt(ed[:-1] * ed[1:])), np.log(s), 1)[0])
    print("    u-mode %2d:  m^%.2f (20 to 80), m^%.2f (80 to 320)" % (j + 1, *e))
