"""Paper check on random matrices, no flow: is the cap (M least of tr(S M) + tr(R M^-1), 0 < M <= 1) the same as "M B is the point A K, |K| <= 1, nearest to B"?  R = A A^H, S = B B^H.
Two programs that share nothing: cap_newton.cap for M; here an accelerated projected gradient on K (projection: singular values clipped at 1)."""
import os; os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "src"))
from turbmom.cap_newton import cap
h = lambda a: a.conj().T; rng = np.random.default_rng(11); rand = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)


def clip(K): u, s, v = np.linalg.svd(K, full_matrices=False); return (u * np.minimum(s, 1)) @ v


def nearest(A, B, most=200000, tol=1e-15):
    """K and a proof: |A K - A K*|² <= gap, from the slope alone"""
    G, T = h(A) @ A, h(A) @ B; L = np.linalg.eigvalsh(G)[-1]; K = X = clip(np.linalg.lstsq(A, B, rcond=1e-14)[0]); t = 1.0; scale = np.linalg.norm(B)**2
    for i in range(most):
        K1 = clip(X - (G @ X - T) / L)
        if np.vdot(X - K1, K1 - K).real > 0: t = 1.0
        t1 = (1 + np.sqrt(1 + 4 * t * t)) / 2; X = K1 + (t - 1) / t1 * (K1 - K); K, t = K1, t1
        if i % 200 == 0:
            g = G @ K - T; gap = np.linalg.svd(g, compute_uv=False).sum() + np.vdot(g, K).real
            if gap < tol * scale: break
    return K, gap / scale, i


print("   n, weakest r | cut | gap of K | |M B - A K| / |B| | same, column by column of the motions, worst over sqrt(r) | sizes: |1 - M| | M from K: |M - A Z^-1 A^H|")
for n, low in ((4, 1e-1), (6, 1e-2), (8, 1e-3), (8, 1e-4), (12, 1e-3), (12, 1e-5)):
    for size in (1.05, 1.5):
        r = np.geomspace(1, low, n); A = np.sqrt(r)[:, None] * np.linalg.qr(rand(n, n))[0]; W = rand(n, n); W = W / np.linalg.svd(W, compute_uv=False)[0]; B = size * np.sqrt(r)[:, None] * (0.6 * W + 0.4 * np.linalg.qr(rand(n, n))[0]) + 0.02 * W
        M, ok, V, _ = cap(r, B @ h(B), 1e-6 * low); K, gap, it = nearest(A, B); d = M @ B - A @ K; cut = int((np.linalg.eigvalsh(M) < 1 - 1e-6).sum())
        Lam = np.eye(n) - K @ h(K); Z = h(A) @ np.linalg.inv(M) @ A                                    # Z = A^H M^-1 A: conditions Z >= A^H A, (Z - A^H A)(1 - K K^H) = 0, K = Z^-1 A^H B
        print(f"{n:4d}, {low:.0e} | {cut:2d} of {n} | {gap:.0e} | {np.linalg.norm(d) / np.linalg.norm(B):.1e} | {(np.linalg.norm(d, axis=1) / np.sqrt(r)).max():.1e} | {np.linalg.norm(np.eye(n) - M):.2f} | price {np.linalg.norm((Z - h(A) @ A) @ Lam):.0e}, K against Z^-1 A^H B {np.linalg.norm(K - np.linalg.solve(Z, h(A) @ B)):.0e}{'' if ok else '  cap NOT certified'}", flush=True)
print("\nM on the cut subspace Q (range of 1 - M) is the all-cut formula for the squeezed factors Q^H A, Q^H B:")
n = 8; r = np.geomspace(1, 1e-3, n); W = rand(n, n); B = 1.1 * np.sqrt(r)[:, None] * W / np.linalg.svd(W, compute_uv=False)[0] * 1.6; M, ok, *_ = cap(r, B @ h(B), 1e-10); e, Q = np.linalg.eigh(M); q = Q[:, e < 1 - 1e-6]
root = lambda X: (lambda w, U: (U * np.sqrt(np.maximum(w, 0))) @ h(U))(*np.linalg.eigh((X + h(X)) / 2)); a, s = h(q) @ np.diag(r) @ q, h(q) @ B @ h(B) @ q; k = root(s); m = np.linalg.solve(k, root(k @ a @ k)) @ np.linalg.inv(k); print(f"   {q.shape[1]} of {n} cut: off by {np.linalg.norm(h(q) @ M @ q - m):.1e}; coupling P^H (R Q - S Q m) {np.linalg.norm((np.eye(n) - q @ h(q)) @ (np.diag(r) @ q - B @ h(B) @ q @ m)):.1e}")
print("\nThrough r = 0: one motion's energy goes to zero, the rest and B fixed; survivors' factor against its value at r = 0 (where R has no inverse):")
n = 5; A0 = rand(n, n); A0 /= np.linalg.norm(A0, 2); u = np.eye(n)[:, 0]; fix = A0 - np.outer(u, u @ A0); B = 1.3 * A0 @ np.linalg.qr(rand(n, n))[0] + 0.1 * rand(n, n); T0 = fix @ nearest(fix, B)[0]
for a in (1e-1, 1e-2, 1e-3, 1e-4): A = fix + a * np.outer(u, u @ A0); print(f"   amplitude {a:.0e}: |T - T(0)| / |B| = {np.linalg.norm(A @ nearest(A, B)[0] - T0) / np.linalg.norm(B):.1e}")
print("\nThe same with B's own part in that motion of the same size (nobody feeds it): M there and |T - T(0)|")
for g in (0.5, 2.0):
    for a in (1e-1, 1e-2, 1e-3):
        A = fix + a * np.outer(u, u @ A0); C = 0.5 * fix + g * a * np.outer(u, u @ A0); K, *_ = nearest(A, C); T = A @ K; print(f"   growth {g}, amplitude {a:.0e}: what is left of the motion {np.linalg.norm(u @ T) / np.linalg.norm(u @ C):.3f}; its size in T {np.linalg.norm(u @ T):.1e}")
