"""Does slow carrying cancel in Y + Y^H, Y = int (F + S R) G^H, height by height and for y != y'?  Made-up R and G (not a closure's), exact products.
Wave k = (0.6, 0.8), partner p -> 0 with a swirl u_p = a [1 + i p y ln(p y)] (scale-free wall) or a [1 + 0.3 ln(p y)] (wall with drag),
v_p from continuity.  Gain = B C_q B^H G_k^H, loss = B G_q B' R_k G_k^H, q = k - p.  The answer through p itself has no 1/p^2 and is left out."""
import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(1)
y, w = np.polynomial.legendre.leggauss(400)
s = (y + 1) / 2                                          # y = 30 s^3: fine near the wall
y, w = 30 * s**3, w / 2 * 90 * s**2
J = 5
rand = lambda: rng.normal(size=(2 * J, 2 * J)) + 1j * rng.normal(size=(2 * J, 2 * J))
P0, P1, H0, H1 = rand(), rand(), rand(), rand()


def basis(k):
    """energy-orthonormal solenoidal fields with v(0) = 0, functions of |k| y, and their y-derivatives"""
    K = np.hypot(*k); e = K * y
    m = lambda n: e**n * np.exp(-e)                      # and derivatives in y
    d = lambda n: K * ((n * e ** (n - 1) if n else 0) - e**n) * np.exp(-e)
    d2 = lambda n: K**2 * ((n * (n - 1) * e ** (n - 2) if n > 1 else 0) - (2 * n * e ** (n - 1) if n else 0) + e**n) * np.exp(-e)
    F, D = [], []
    for j in range(J):
        F.append([1j * k[0] * d(j + 1) / K**2, m(j + 1), 1j * k[1] * d(j + 1) / K**2])
        D.append([1j * k[0] * d2(j + 1) / K**2, d(j + 1), 1j * k[1] * d2(j + 1) / K**2])
    for j in range(J):
        F.append([-1j * k[1] * m(j) / K, 0 * y, 1j * k[0] * m(j) / K])
        D.append([-1j * k[1] * d(j) / K, 0 * y, 1j * k[0] * d(j) / K])
    F, D = np.array(F), np.array(D)
    T = np.linalg.inv(np.linalg.cholesky(np.einsum("acy,bcy,y->ab", F.conj(), F, w))).conj()
    return np.einsum("ab,bcy->acy", T, F), np.einsum("ab,bcy->acy", T, D)


def state(k):
    K = np.hypot(*k); c = k[0] / K
    P, H = P0 + c * P1, H0 + c * H1
    return P @ P.conj().T / K, -K * (H @ H.conj().T / 10 + np.eye(2 * J) + 0.3j * (H + H.conj().T))


def push(Fk, u, du, p, Fq, Dq, q):
    """<F_k, -(u.grad) F_q - (F_q.grad) u>"""
    f = -(1j * (q[0] * u[0] + q[1] * u[2]) * Fq + u[1] * Dq)
    f -= 1j * (p[0] * Fq[:, 0] + p[1] * Fq[:, 2])[:, None] * u + Fq[:, 1][:, None] * du
    return np.einsum("acy,bcy,y->ab", Fk.conj(), f, w)


def swirl(p, a, kind):
    P = np.hypot(*p); l = np.log(P * y); pa = p[0] * a[0] + p[1] * a[1]
    if kind == "free":
        g, dg, Ig = 1 + 1j * P * y * l, 1j * P * (l + 1), y + 1j * P * (y**2 * l / 2 - y**2 / 4)
    else:
        g, dg, Ig = 1 + 0.3 * l, 0.3 / y, y + 0.3 * (y * l - y)
    return np.array([a[0] * g, -1j * pa * Ig, a[1] * g]), np.array([a[0] * dg, -1j * pa * g, a[1] * dg])


k = np.array([0.6, 0.8]); Fk, Dk = basis(k); Rk, Lk = state(k)
ages, wa = np.polynomial.laguerre.laggauss(24); wa = wa * np.exp(ages)


def parts(p, A, kind, conj):
    q = k - p; Fq, Dq = basis(q); Rq, Lq = state(q); gain = loss = 0
    for a in A:
        u, du = swirl(p, a, kind) if not conj else [z.conj() for z in swirl(-p, a.conj(), kind)]
        B, Bb = push(Fk, u, du, p, Fq, Dq, q), push(Fq, u.conj(), du.conj(), -p, Fk, Dk, k)
        for t, wt in zip(ages, wa):
            Gq, Gk = expm(t * Lq), expm(t * Lk)
            m = wt * np.exp(-np.hypot(*p) * t)
            gain = gain + m * B @ Gq @ Rq @ B.conj().T @ Gk.conj().T
            loss = loss + m * B @ Gq @ Bb @ Rk @ Gk.conj().T
    return gain, loss


pt = [np.argmin(abs(y - 0.7)), np.argmin(abs(y - 2.0))]
at = lambda Y: np.array([np.einsum("a,ab,b->", Fk[:, 0, i], Y, Fk[:, 0, j].conj()) for i, j in ((pt[0], pt[0]), (pt[0], pt[1]))])
n = np.linalg.norm
H = lambda Z: Z + Z.conj().T
print("X = gain + loss, each with its hermitian conjugate.  'both': p and -p together.  A = sum of a a^H, the slip average; its imaginary part ties rolls to streaks")
for kind, name, A in (("free", "real A", np.array([[1.0, 0.4], [0.2, 0.7]])), ("free", "complex A", np.array([[1.0, 0.4j], [0.2, 0.7]])), ("drag", "real A", np.array([[1.0, 0.4], [0.2, 0.7]]))):
    print(f"wall: {kind}, {name}\n  p       |gain| both  |X|, one p   |X| both     local power   |X|/|gain| at y=y'=0.7   at 0.7 and 2     |Y| both, no conjugate")
    last = None
    for P in (0.1, 0.03, 0.01, 0.003, 0.001, 0.0003):
        p = P * np.array([np.cos(0.5), np.sin(0.5)])
        g1, l1 = parts(p, A, kind, False); g2, l2 = parts(-p, A.conj(), kind, True)
        Y1 = g1 + l1 + g2 + l2
        g1, l1, g2, l2 = map(H, (g1, l1, g2, l2))
        X = g1 + g2 + l1 + l2; r = abs(at(X)) / abs(at(g1 + g2))
        pw = "     " if last is None else f"{np.log(n(X) / last[1]) / np.log(P / last[0]):+.2f}"
        last = P, n(X)
        print(f"  {P:<6} {n(g1 + g2):.3e}   {n(g1 + l1):.3e}    {n(X):.3e}    {pw}         {r[0]:.2e}                 {r[1]:.2e}         {n(Y1):.3e}")
