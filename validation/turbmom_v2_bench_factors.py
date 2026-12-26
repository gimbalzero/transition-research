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

# 3. one motion's energy r goes to zero while others feed it (S_ee fixed): its M fades as the square root of r
A0, B = noise(n) + np.eye(n), 0.8 * noise(n) + 0.7 * np.eye(n)
Q = np.linalg.qr(noise(n))[0]
out = []
for r in (1e-4, 1e-6, 1e-8):
    d = np.ones(n)
    d[-1] = r ** 0.5
    A = Q @ np.diag(d)
    out.append(np.linalg.norm(solve(A, B, 1e-15) @ Q[:, -1]))
print("3 fed motion: |M e| at r = 1e-4, 1e-6, 1e-8, over the square root of r: %.3f %.3f %.3f" % tuple(x / r ** 0.5 for x, r in zip(out, (1e-4, 1e-6, 1e-8))))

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
