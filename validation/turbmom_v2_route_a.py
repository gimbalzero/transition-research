"""Algebra behind reports/turbmom_ops/ideas/v2_route_a.md. Properties of the rapid-pressure form linear in the stress; no fit, no flow solved, no target.
phi_rapid = k [g3 S + g4 (bS + Sb - 2/3 tr(bS) I) + g5 (b W^T + W b^T)], W the absolute rotation. Axes 1 stream, 2 gradient, 3 span; R = 2 Omega/S.

1. The exact symmetries of M = <n_i n_j u_k u_l> leave ONE free number in a form linear in b.
2. Rapid limit of rotating shear: where each form grows. Exact linear theory of stream-invariant eddies depends on R(1 + R) only: symmetric about -1/2.
3. How well the calibration flows as listed can tell the constants apart (condition number at measured states; nothing is solved for)."""
import itertools
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import brentq

rng = np.random.default_rng(3)
I = np.eye(3)


def sym0():
    b = rng.normal(size=(3, 3))
    b = b + b.T
    return b - np.trace(b) / 3 * I


def basis(b):
    """Every isotropic tensor linear in b with M_ijkl = M_jikl = M_ijlk (n n ; u u)."""
    e = np.einsum
    return [e("ij,kl->ijkl", I, I), e("ik,jl->ijkl", I, I) + e("il,jk->ijkl", I, I), e("ij,kl->ijkl", I, b), e("ij,kl->ijkl", b, I),
            e("ik,jl->ijkl", I, b) + e("il,jk->ijkl", I, b) + e("jk,il->ijkl", I, b) + e("jl,ik->ijkl", I, b)]


rows, rhs = [], []
for _ in range(6):                                                    # M over q^2; contraction on n n gives R/q^2; contraction of n with u gives 0
    b = sym0()
    B = basis(b)
    rows.append(np.array([np.einsum("iikl->kl", m).ravel() for m in B]).T), rhs.append((b + I / 3).ravel())
    rows.append(np.array([np.einsum("ijil->jl", m).ravel() for m in B]).T), rhs.append(np.zeros(9))
A, y = np.vstack(rows), np.concatenate(rhs)
c0, *_ = np.linalg.lstsq(A, y, rcond=None)
null = np.linalg.svd(A)[2][np.linalg.matrix_rank(A, tol=1e-9):]
print(f"1. unknowns 5, left free by the exact conditions: {len(null)}; conditions met to {abs(A @ c0 - y).max():.1e}")


def g_of(c):
    """g3, g4, g5 of a coefficient vector, from phi_ij = 2 G_lm (M_li,mj + M_lj,mi), G_lm = dU_l/dx_m."""
    X, Y = [], []
    for _ in range(6):
        b, G = sym0(), rng.normal(size=(3, 3))
        G -= np.trace(G) / 3 * I
        S, W = (G + G.T) / 2, (G - G.T) / 2
        M = sum(a * m for a, m in zip(c, basis(b)))
        p = 2 * (np.einsum("lm,limj->ij", G, M) + np.einsum("lm,ljmi->ij", G, M))
        X.append(np.array([S.ravel(), (b @ S + S @ b - 2 / 3 * np.trace(b @ S) * I).ravel(), (b @ W.T + W @ b.T).ravel()]).T / 2)     # k = q^2/2
        Y.append(p.ravel())
    g, *_ = np.linalg.lstsq(np.vstack(X), np.concatenate(Y), rcond=None)
    assert abs(np.vstack(X) @ g - np.concatenate(Y)).max() < 1e-9
    return g


ga, gb = g_of(c0), g_of(c0 + null[0])
line = lambda g5: ga + (gb - ga) * (g5 - ga[2]) / (gb[2] - ga[2])     # g as a function of g5 along the one free direction
print(f"   g3 = {ga[0]:.4f} and {gb[0]:.4f} (exact 0.8); g4 = {line(0)[1]:.4f} {line(1)[1] - line(0)[1]:+.4f} g5")
lrr = lambda c2: ((18 * c2 + 12) / 11, (20 - 14 * c2) / 11)
print(f"   the published one-number form (LRR) lies on this line: " + ", ".join(f"C2 {c}: g4 {lrr(c)[0]:.3f} g5 {lrr(c)[1]:.3f} (line {line(lrr(c)[1])[1]:.3f})" for c in (0.4, 0.52)))
print(f"   the published SSG and elliptic-blending pair g4 1.25, g5 0.40 does not: the line asks for g4 {line(0.4)[1]:.2f}")


def growth(R, g4, g5, g3=0.8):
    """Largest growth rate of the energy over S in the rapid limit: linear system for 11, 22, 33, 12."""
    G = np.zeros((3, 3))
    G[0, 1] = 1
    C = np.array([[0, R, 0], [-R, 0, 0], [0, 0, 0]])
    S, W = (G + G.T) / 2, (G - G.T) / 2 + C / 2
    P = []
    for i, j in ((0, 0), (1, 1), (2, 2), (0, 1)):
        Rs = np.zeros((3, 3))
        Rs[i, j] = Rs[j, i] = 1
        k = np.trace(Rs) / 2
        kb = Rs / 2 - k / 3 * I
        d = -(G + C) @ Rs - Rs @ (G + C).T + g3 * k * S + g4 * (kb @ S + S @ kb - 2 / 3 * np.trace(kb @ S) * I) + g5 * (kb @ W.T + W @ kb.T)
        P.append([d[0, 0], d[1, 1], d[2, 2], d[0, 1]])
    return np.linalg.eigvals(np.array(P).T).real.max()


def region(g4, g5):
    r = np.linspace(-3, 2, 5001)
    v = np.array([growth(x, g4, g5) for x in r])
    on = r[v > 1e-3]
    return r[v.argmax()], v.max(), on.min(), on.max()


print("\n2. Rapid limit of rotating shear. Exact, stream-invariant eddies: grow for -1 < R < 0, fastest at -0.50, energy at rate 1.00 S")
for name, g in [("elliptic blending, SSG pair", (1.25, 0.40)), ("LRR C2 0.40", lrr(0.4)), ("LRR C2 0.52", lrr(0.52))]:
    p = region(*g)
    print(f"   {name:<28} g4 {g[0]:.3f} g5 {g[1]:.3f}: grows for {p[2]:+.2f} < R < {p[3]:+.2f}, middle {(p[2] + p[3]) / 2:+.2f}, fastest at {p[0]:+.2f}, rate {p[1]:.2f} S")
mid = lambda g5: sum(region(line(g5)[1], g5)[2:]) / 2 + 0.5
print("   along the exact line, middle of the growing range for g5 = " + ", ".join(f"{x:.1f}: {mid(x) - 0.5:+.2f}" for x in (0.2, 0.6, 1.0, 1.4, 1.8)))
xs = np.linspace(0.0, 2.6, 27)
f = [mid(x) for x in xs]
hits = [brentq(mid, a, b, xtol=1e-3) for a, b, u, v in zip(xs, xs[1:], f, f[1:]) if u * v < 0]
for h in hits:
    p = region(line(h)[1], h)
    print(f"   symmetric about -1/2 on the line at g5 {h:.2f}, g4 {line(h)[1]:.2f} (LRR C2 {(20 - 11 * h) / 14:.2f}): grows for {p[2]:+.2f} < R < {p[3]:+.2f}, rate {p[1]:.2f} S")
if not hits:
    print("   no point of the line is symmetric about -1/2 for g5 between 0 and 2.6")

print("\n   Omega part of the u_theta u_z source that the pressure cancels in the pipe is g5/4: SSG pair 0.10, LRR 0.33 and 0.29" + "".join(f", symmetric point {h / 4:.2f}" for h in hits) + "; long eddies need 1")

print("   the whole source, azimuthal shear A in it, at N = 1 where A is 0.31 of 2 Omega + A: g5/4 + 0.31 g4/4 = "
      + ", ".join(f"{n} {g[1] / 4 + 0.31 * g[0] / 4:.2f}" for n, g in (("SSG pair", (1.25, 0.4)), ("LRR C2 0.40", lrr(0.4)), ("LRR C2 0.52", lrr(0.52)))) + "; measured about 0.95 to 1.05")
print("\n   With the slow term: rotations at which homogeneous shear keeps a turbulent equilibrium, P/eps = (Ce2 - 1)/(Ce1 - 1) = 1.886 (Ce1 1.44, Ce2 1.83)")


def equilibrium(R, g1, g4, g5, pe=0.83 / 0.44, g3=0.8, g1s=0.0, g3s=0.0):
    """Largest eps/(k S) at which the stresses grow at the rate the dissipation equation asks for; 0 if none. With g1s, g3s the state is iterated."""
    G = np.zeros((3, 3))
    G[0, 1] = 1
    C = np.array([[0, R, 0], [-R, 0, 0], [0, 0, 0]])
    S, W = (G + G.T) / 2, (G - G.T) / 2 + C / 2

    def matrix(size, x):
        P = []
        for i, j in ((0, 0), (1, 1), (2, 2), (0, 1)):
            Rs = np.zeros((3, 3))
            Rs[i, j] = Rs[j, i] = 1
            k = np.trace(Rs) / 2
            kb = Rs / 2 - k / 3 * I
            d = (-(G + C) @ Rs - Rs @ (G + C).T + (g3 - g3s * size) * k * S + g4 * (kb @ S + S @ kb - 2 / 3 * np.trace(kb @ S) * I)
                 + g5 * (kb @ W.T + W @ kb.T) - (g1 + g1s * pe) * x * kb - 2 / 3 * x * k * I)
            P.append([d[0, 0], d[1, 1], d[2, 2], d[0, 1]])
        return np.array(P).T
    size, x, xs = 0.3, 0.0, np.linspace(1e-3, 1, 200)
    for _ in range(100 if g3s else 1):
        m0 = matrix(size, 0.0)
        m1 = matrix(size, 1.0) - m0                                    # the system is linear in x
        w = np.linalg.eigvals(m0 + xs[:, None, None] * m1)
        n = w.real.argmax(1)
        top = w[np.arange(len(xs)), n]
        f = np.where(abs(top.imag) < 1e-9, top.real, -1.0) - (pe - 1) * xs
        on = np.flatnonzero((f[:-1] > 0) & (f[1:] <= 0))
        if not len(on):
            return 0.0
        a = on[-1]
        x = xs[a] + (xs[a + 1] - xs[a]) * f[a] / (f[a] - f[a + 1])
        ew, ev = np.linalg.eig(m0 + x * m1)
        u = ev[:, ew.real.argmax()].real
        t = u[:3].sum() / 2
        new = np.sqrt(((u[:3] / (2 * t) - 1 / 3)**2).sum() + 2 * (u[3] / (2 * t))**2)
        if abs(new - size) < 1e-4:
            break
        size += 0.5 * (new - size)
    return x


def window(**kw):
    r = np.round(np.arange(-1.6, 0.8, 0.02), 2)
    on = r[[equilibrium(a, **kw) > 0.005 for a in r]]
    return (on.min(), on.max()) if len(on) else (np.nan, np.nan)


print("   sign: R > 0 is the stabilised side, R = -1 zero absolute vorticity. Exact linear instability: -1 < R < 0")
for name, kw in [("elliptic blending / SSG (record: -1.04 to +0.15)", dict(g1=3.4, g4=1.25, g5=0.4, g1s=1.8, g3s=1.3)),
                 ("LRR C1 1.5, C2 0.40", dict(g1=3.0, g4=lrr(0.4)[0], g5=lrr(0.4)[1])), ("LRR C1 1.8, C2 0.52", dict(g1=3.6, g4=lrr(0.52)[0], g5=lrr(0.52)[1]))]:
    a, b = window(**kw)
    print(f"   {name:<50}: {a:+.2f} to {b:+.2f}, width {b - a:.2f}")
print("   along the exact line, g1 3.4: " + "; ".join("g5 %.1f: %+.2f to %+.2f" % ((x,) + window(g1=3.4, g4=line(x)[1], g5=x)) for x in (0.0, 0.4, 0.8, 1.2, 1.6)))

print("\n3. Can the listed flows tell the constants apart? Columns g1, g1*, g3*, g4, g5 in the 11, 22, 12 balances (g3 = 0.8 held), measured states")


def columns(b11, b22, b12, SkE, PE):
    b = np.array([[b11, b12, 0], [b12, b22, 0], [0, 0, -b11 - b22]])
    S, W = np.zeros((3, 3)), np.zeros((3, 3))
    S[0, 1] = S[1, 0] = SkE / 2
    W[0, 1], W[1, 0] = SkE / 2, -SkE / 2
    t = [-b, -PE * b, -np.sqrt((b * b).sum()) * S, b @ S + S @ b - 2 / 3 * np.trace(b @ S) * I, b @ W.T + W @ b.T]
    return np.array([[x[0, 0], x[1, 1], x[0, 1]] for x in t]).T


shear = columns(0.19, -0.14, -0.155, 5.5, 1.7)                        # homogeneous shear, rounded from the requirement list R4, R5
log = columns(0.22, -0.15, -0.145, 3.5, 1.0)                          # log layer of the plane channel, rounded
for name, M in (("shear alone", shear), ("shear and log layer", np.vstack([shear, log]))):
    N = M / np.linalg.norm(M, axis=0)
    s = np.linalg.svd(N, compute_uv=False)
    print(f"   {name:<20}: {M.shape[0]} equations, 5 constants, rank {np.linalg.matrix_rank(N, tol=1e-6)}, smallest over largest singular value {s[-1] / s[0] if len(s) == 5 else 0:.4f}")
J = np.vstack([shear, log])
two = np.column_stack([J[:, 0], J[:, 4] + (line(1)[1] - line(0)[1]) * J[:, 3]])
s = np.linalg.svd(two / np.linalg.norm(two, axis=0), compute_uv=False)
print(f"   on the exact line with one return constant (g1, g5): 6 equations, 2 constants, smallest over largest {s[-1] / s[0]:.2f}")
