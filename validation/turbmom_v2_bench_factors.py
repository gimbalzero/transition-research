"""The cap in factors: algebra of reports/turbmom_ops/push/bench/no_border.md on random matrices.  No flow, no closure, nothing solved but the cap.
R = A A^H, S = B B^H (B: what is left of A before the cap).  Cap: the least change 0 < M <= 1 with M S M <= R."""
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "src")]
from turbmom.cap_newton import cap  # noqa: E402

rng = np.random.default_rng(3)
H = lambda a: a.conj().T
noise = lambda n: (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2 * n)


def solve(A, B, tol=1e-13):
    """the cap by the committed solver, in the frame where R is diagonal"""
    U, a, _ = np.linalg.svd(A)
    M, ok, _, _ = cap(a ** 2, H(U) @ B @ H(B) @ U, tol)
    assert ok
    return U @ M @ H(U)


def polar(X):
    u, _, v = np.linalg.svd(X)
    return u @ v


def show(name, got, line):
    print("%s: %s the line %.0e" % (name, "within" if got <= line else "MISSES %.1e," % got, line))


n = 6
# 1. everything cut: M B = A U with U the polar factor of A^H B
miss = 0
for _ in range(20):
    A, B = noise(n) + np.eye(n), 6 * (noise(n) + 1.5 * np.eye(n))
    M = solve(A, B)
    if np.linalg.eigvalsh(M)[-1] < 1 - 1e-6:                             # really everything
        miss = max(miss, np.abs(M @ B - A @ polar(H(A) @ B)).max())
show("1 all cut: survivors' factor is A times the polar factor of A^H B", miss, 1e-6)

# 2. always: M B = A K with |K| <= 1
miss = 0
for _ in range(20):
    A, B = noise(n) + 0.3 * np.eye(n), 1.2 * noise(n) + 0.5 * np.eye(n)
    K = np.linalg.solve(A, solve(A, B) @ B)
    miss = max(miss, np.linalg.norm(K, 2) - 1)
show("2 any cap: M B = A K with K no larger than 1", miss, 1e-5)

# 3. one motion's energy r goes to zero, S fixed and of FULL RANK: its M fades as the square root of r.  This S isn't the equation's own, which is E R E^H: see 8
A0, B = noise(n) + np.eye(n), 0.8 * noise(n) + 0.7 * np.eye(n)
Q = np.linalg.qr(noise(n))[0]
out = []
for r in (1e-4, 1e-6, 1e-8):
    d = np.ones(n)
    d[-1] = r ** 0.5
    A = Q @ np.diag(d)
    out.append(np.linalg.norm(solve(A, B, 1e-15) @ Q[:, -1]))
print("3 S of full rank (not the equation's own): |M e| at r = 1e-4, 1e-6, 1e-8, over the square root of r: %.3f %.3f %.3f" % tuple(x / r ** 0.5 for x, r in zip(out, (1e-4, 1e-6, 1e-8))))

# 4. the same motion with nothing fed into it, S_ee = g^2 r: its M doesn't depend on r at all, only on g
out = []
for g in (0.5, 2.0):
    for r in (1e-4, 1e-8):
        d, b = np.ones(n), 0.5 * np.ones(n)
        d[-1], b[-1] = r ** 0.5, g * r ** 0.5
        M = solve(Q @ np.diag(d), Q @ np.diag(b), 1e-16)
        out.append(np.real(np.vdot(Q[:, -1], M @ Q[:, -1])))
print("4 motion left to itself: M_ee at r = 1e-4, 1e-8 with g = 0.5: %.3f %.3f; with g = 2: %.3f %.3f" % tuple(out))

# 5. how strongly survivors and memory answer a change of R: as a change of R itself, and as a change of the factor
print("5 largest answer to a random change, fed motion, r = 1e-4, 1e-6, 1e-8")
for what in ("of M B to dR", "of M B to dA", "of M to dA"):
    row = []
    for r in (1e-4, 1e-6, 1e-8):
        d = np.ones(n)
        d[-1] = r ** 0.5
        A, worst = Q @ np.diag(d), 0
        rs = np.random.default_rng(5)
        for _ in range(10):
            z = rs.normal(size=(n, n)) + 1j * rs.normal(size=(n, n))
            z /= np.linalg.norm(z)
            if what.endswith("dR"):
                e = 1e-2 * r
                z = z @ H(z)
                z /= np.linalg.norm(z)
                A1 = np.linalg.cholesky(A @ H(A) + e * z)
            else:
                e = 1e-2 * r ** 0.5
                A1 = A + e * z
            dM = solve(A1, B, 1e-15) - solve(A, B, 1e-15)
            worst = max(worst, np.linalg.norm(dM if what.startswith("of M to") else dM @ B) / e)
        row.append(worst)
    print("  %-13s %s" % (what, " ".join("%.1e" % x for x in row)))


def nearest(A, B, steps=20000):
    """the point A K, |K| <= 1, nearest to B (Fitzwilliam's form of the cap): steps down the distance, K cut back to size 1 after each, with momentum"""
    K = Y = np.zeros((n, n), complex)
    t, lip = 1.0, np.linalg.norm(A, 2) ** 2
    for _ in range(steps):
        u, s, v = np.linalg.svd(Y - H(A) @ (A @ Y - B) / lip)
        new = u * np.minimum(s, 1) @ v
        t1 = (1 + (1 + 4 * t * t) ** 0.5) / 2
        Y = new + (t - 1) / t1 * (new - K)
        if np.abs(new - K).max() < 1e-14:
            break
        K, t = new, t1
    return K


# 6. Fitzwilliam's theorem (push/fast-sum/no_border/answer.md): for none, some or all cut, M B is that nearest point
miss, cuts = 0, []
for i in range(9):
    A = Q @ np.diag(np.r_[np.linspace(0.3, 1, n - 1), 10.0 ** -(1 + i % 3)]) @ np.linalg.qr(noise(n))[0]
    B = A @ noise(n) * (0.5 + 0.4 * i) + 0.02 * i * noise(n)
    M = solve(A, B)
    cuts.append(int((np.linalg.eigvalsh(M) < 1 - 1e-6).sum()))
    miss = max(miss, np.abs(M @ B - A @ nearest(A, B)).max() / np.abs(B).max())
print("6 motions cut in the nine cases:", *cuts)
show("6 M B is the point A K, |K| <= 1, nearest to B", miss, 1e-6)

# 7. |K| <= 1 says that the averages at the two times can belong together: with C = A K A'^H, A' the factor at birth, the joint matrix of both times has no negative average; with a K a little too large it has
A, A1, K = noise(n), noise(n), nearest(noise(n), 3 * noise(n))
joint = lambda K: np.block([[A @ H(A), A @ K @ H(A1)], [H(A @ K @ H(A1)), A1 @ H(A1)]])
low = lambda X: np.linalg.eigvalsh(X)[0] / np.linalg.eigvalsh(X)[-1]
print("7 lowest joint average, K of size 1: %s; K of size 1.01: %s" % ("none below zero" if low(joint(K / np.linalg.norm(K, 2))) > -1e-13 else "NEGATIVE", "negative" if low(joint(1.01 * K / np.linalg.norm(K, 2))) < -1e-9 else "NOT NEGATIVE"))

# 8. the judge's counterexample (Philiberta, judge/push_no_border_derivation.md, finding 1): S = E R E^H, as in the equation.  Motion e is fed as much in both cases, yet its memory fades in one only
print("8 S = E R E^H, R = diag(1, r), r = 1e-4, 1e-6, 1e-8: size of M e")
for E in ([[1.5, 0], [0.7, 0.9]], [[0.9, 0], [0.7, 0.9]]):
    row = []
    for r in (1e-4, 1e-6, 1e-8):
        A = np.diag([1, r ** 0.5]) + 0j
        row.append(np.linalg.norm(solve(A, np.array(E) @ A, 1e-15)[:, 1]))
    print("  feeding motion grows by %.1f: %s" % (E[0][0], " ".join("%.4f" % x for x in row)))

# 9. several ages, S from the capped survivors themselves: survivors' factor and bare memory of a weak motion at the end
print("9 two motions, 40 age steps of 0.05, cap after each; the strong one grows at 0.5 and feeds, the weak one loses at 1: at age 2, weak motion's survivors and bare memory")
from scipy.linalg import expm  # noqa: E402
E = expm(0.05 * np.array([[0.5, 0], [1.0, -1.0]]))
for r in (1e-4, 1e-6):
    A = np.diag([1, r ** 0.5]) + 0j
    T, G = A.copy(), np.eye(2) + 0j
    for _ in range(40):
        M = solve(A, E @ T, 1e-14)
        T, G = M @ E @ T, M @ E @ G
    print("  r = %.0e: survivors %.1e, bare memory of a push on it: in itself %.3f, in all %.3f" % (r, np.linalg.norm(T[1]), abs(G[1, 1]), np.linalg.norm(G[:, 1])))
