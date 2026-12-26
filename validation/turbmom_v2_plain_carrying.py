"""Exploration, screen-grade, paper only, no data: the size-change rate with the true carrying term.   Page: reports/turbmom_ops/ideas/v2_equation_4.md.
Third form: C = [ln Lam, M_a] with M_a u = P(curl u x a).  The judge found that streaks then set each other's fading rate, which is exactly impossible.  Here  M_a u = P (a.grad) u,  the term of the
Navier-Stokes equations itself.  Without walls:  C u = i (ln q - ln k)(k.a) P_q u,  q = k + p.
Demands written before the run:
 (1) nothing varies along the flow (k1 = p1 = 0): the streamwise part of the surroundings gives no fading at all (exact 0);
 (2) then H doesn't mix u with v, w, WITHOUT a block rule, also when the surroundings carry a shear stress;
 (3) rigid turning by a much larger swirl (p -> 0) gives no fading: |C|^2 for a turning a over that for a straining a of equal gradient falls as p^2 or faster;
 (4) finite for large and small stirrers, two grids within 1%.  Ko printed whatever it is, not adjusted (measured about 1.5 to 1.7 known);
 (5) between walls: |C u|^2 from 80 to 160 modes within 2% for u-modes 1, 5, 10 (the older form missed this), and growth with the stirrer's mode number below l^(4/3)."""
import contextlib
import io
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
FLUX = 0.3433 / 1.3428 ** 2


def ko(n):
    """sum over directions of (k.a)^2 |P_q u|^2 = s^2 (1 + cq^2)"""
    g, w = np.polynomial.legendre.leggauss(n)
    x, wx = (g + 1) / 2, w / 2
    tot = 0
    for inv in (False, True):
        t, dt = x ** 3, 3 * x ** 2 * wx
        p, dp = (1 / t, dt / t ** 2) if inv else (t, dt)
        c, dc = -1 + 2 * x ** 3, 6 * x ** 2 * wx
        P, C = np.meshgrid(p, c, indexing="ij")
        q = np.sqrt(1 + P * P + 2 * P * C)
        m = (1 - C * C) * (1 + ((1 + P * C) / q) ** 2)
        tot += (np.outer(dp, dc) / 2 * P ** (-5 / 3) * m / 2 * np.log(q) ** 2 / (1 + P ** (2 / 3) + q ** (2 / 3))).sum()
    return (tot / FLUX ** 2) ** (1 / 3)


def Cmat(k, p, a):
    q = k + p
    return np.log(np.linalg.norm(q) / np.linalg.norm(k)) * (k @ a) * (np.eye(3) - np.outer(q, q) / (q @ q)) @ (np.eye(3) - np.outer(k, k) / (k @ k))


rng = np.random.default_rng(7)
k = np.array([0, 1.0, 2.0])
H, Hs = np.zeros((3, 3)), 0
R = np.array([[4, -0.8, 0], [-0.8, 1, 0], [0, 0, 2.0]])
G = np.linalg.cholesky(R)
for _ in range(2000):
    p = np.r_[0, rng.normal(size=2) * 2]
    a = (np.eye(3) - np.outer(p, p) / (p @ p)) @ G @ rng.normal(size=3)
    C = Cmat(k, p, a)
    H += C.T @ C
    Hs = max(Hs, np.abs(Cmat(k, p, a * np.array([1, 0, 0]))).max())
print("(1) streaks don't fade each other:", "holds" if Hs == 0 else "FAILS %.2e" % Hs)
print("(2) no mixing of u with v, w, no extra rule:", "holds" if np.abs(H[0, 1:]).max() < 1e-12 * H.max() else "FAILS")
rat = []
for e in (1e-1, 1e-2, 1e-3):
    k3 = np.array([0.3, 1.0, -0.5])
    # a field of waves +-e along the axes adds up to a uniform gradient G_ij: a_i = G_ij x_j; the size changes by k.(G)k / k^2 to first order; sum the pairs with their phases
    def total(Gm):
        # first order amplitude for a linear a: C u = -(d ln k / dt) ..., computed by differences of size e
        return sum((np.log(np.linalg.norm(k3 + e * np.eye(3)[j]) / np.linalg.norm(k3 - e * np.eye(3)[j])) / (2 * e)) * (k3 @ Gm[:, j]) for j in range(3))
    turn, strain = np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 0.0]]), np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0.0]])
    rat.append(abs(total(turn) / total(strain)))
print("(3) turning over straining, stirrer 10, 100, 1000 times larger: %.1e %.1e %.1e:" % tuple(rat), "holds" if rat[2] < 1e-5 and rat[1] < rat[0] / 50 else "FAILS")
K = [ko(n) for n in (64, 128)]
print("(4) OUTPUT, nothing put in: Kolmogorov constant Ko = %.3f (coarse %.3f):" % (K[1], K[0]), "converged" if abs(K[0] / K[1] - 1) < 0.01 else "NOT converged")

with contextlib.redirect_stdout(io.StringIO()):
    import turbmom_v2_size_change as b
grad = [1j * b.k[0] * b.uk, b.dk, 1j * b.k[1] * b.uk]


def walls(a, n):
    M = np.einsum("imq,inq,q->mn", b.uq.conj(), sum(a[j][None, None] * grad[j][:, :n] for j in range(3)), b.w)
    return (np.log(b.lq)[:, None] - np.log(b.lk)[None, :n]) / 2 * M


def signed(m):
    # a computed mode's sign is free and changes with the processor; fixed here: streamwise part times -i is positive next to the lower wall.  The other relative sign gives 2.3% below, not 6.4%
    return m * np.sign(m[0, 0].imag)


c = walls(signed(b.ap[:, 3]) + 0.5 * signed(b.ap[:, 4]), 10)[:, [0, 4, 9]]
S = np.array([(np.abs(c[:n]) ** 2).sum(0) for n in (40, 80, 160, 320)])
for i, j in enumerate((1, 5, 10)):
    print("(5) between walls, u-mode %2d, 40, 80, 160, 320 result modes: " % j + " ".join("%8.4f" % v for v in S[:, i]))
ls = np.arange(10, 61)
g = [(np.abs(walls(b.ap[:, l], 1)[:160, 0]) ** 2).sum() for l in ls]
sl = np.polyfit(np.log(ls), np.log(g), 1)[0]
print("    settles within 2%%: %s;  growth with the stirrer's mode number l^%.2f: %s" % ("holds" if np.abs(S[2] / S[1] - 1).max() < 0.02 else "FAILS, worst %.1f%%" % (100 * np.abs(S[2] / S[1] - 1).max()), sl, "holds" if sl < 4 / 3 else "FAILS"))
