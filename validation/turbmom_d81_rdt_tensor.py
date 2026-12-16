"""D81 section 2 (judge fix 1): the full second-order tensor form of the rapid-distortion anisotropy.

    python validation/turbmom_d81_rdt_tensor.py     # -> turbmom_d81_rdt_tensor.log

For initially isotropic turbulence under a uniform gradient A (U_i = A_ij x_j), exact linear RDT gives, for small t,
    b = t * b1(A) + t^2 * b2(A) + O(t^3),   b = R/tr R - I/3  (the b-series truncation, as run in K1).
Isotropy makes b1 linear in A and b2 quadratic. With S = (A + A^T)/2 and W = (A - A^T)/2, the only symmetric
traceless tensors are S (first order) and S.S - tr/3, S.W - W.S, W.W - tr/3 (second order). So
    b1 = c0 S,   b2 = a1 (S.S - I tr(S.S)/3) + a2 (S.W - W.S) + a3 (W.W - I tr(W.W)/3).
c0, a1, a2, a3 are found by least squares over random gradients A, from the per-direction Taylor coefficients of the
K1 script. The fit residual shows the basis is complete. A third quadrature size and an RK4 check at small t show
the coefficients are converged.
"""
import importlib.util
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
spec = importlib.util.spec_from_file_location("k1", HERE.with_name("turbmom_d81_rdt_k1.py"))
K1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(K1)


def coeffs(n, A):
    R0, R1, R2 = K1.taylor(n, A)
    tr0, tr1, tr2 = np.trace(R0), np.trace(R1), np.trace(R2)
    c1 = R1 / tr0 - R0 * tr1 / tr0**2
    c2 = 0.5 * R2 / tr0 - R1 * tr1 / tr0**2 - R0 * (0.5 * tr2 / tr0**2 - tr1**2 / tr0**3)
    return c1, c2


def basis(A):
    S = 0.5 * (A + A.T); W = 0.5 * (A - A.T); I = np.eye(3)
    SS = S @ S; WW = W @ W
    return S, [SS - I * np.trace(SS) / 3, S @ W - W @ S, WW - I * np.trace(WW) / 3]


def fit(n, As):
    X1, y1, X2, y2 = [], [], [], []
    for A in As:
        c1, c2 = coeffs(n, A)
        S, B = basis(A)
        X1.append(S.ravel()); y1.append(c1.ravel())
        X2.append(np.stack([b.ravel() for b in B], axis=1)); y2.append(c2.ravel())
    X1 = np.concatenate(X1)[:, None]; y1 = np.concatenate(y1)
    X2 = np.concatenate(X2); y2 = np.concatenate(y2)
    c0, *_ = np.linalg.lstsq(X1, y1, rcond=None)
    a, *_ = np.linalg.lstsq(X2, y2, rcond=None)
    r1 = np.max(np.abs(X1 @ c0 - y1)); r2 = np.max(np.abs(X2 @ a - y2))
    return c0[0], a, r1, r2


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    rng = np.random.default_rng(81)
    As = []
    for _ in range(12):
        A = rng.normal(size=(3, 3)); A -= np.eye(3) * np.trace(A) / 3      # incompressible
        As.append(A / np.linalg.norm(A))
    P("D81 section 2: full second-order tensor form of exact RDT (b-series), least squares over 12 random traceless A")
    for n in (20000, 80000, 200000):
        c0, a, r1, r2 = fit(n, As)
        P(f"n {n:6d}: c0 {c0:+.6f}  a1 {a[0]:+.6f}  a2 {a[1]:+.6f}  a3 {a[2]:+.6f}   max residual first {r1:.1e}, second {r2:.1e}")
    P(f"rational reading (not a claim): c0 vs -4/15 = {-4/15:+.6f};  a1 vs -4/21 = {-4/21:+.6f};  a2 vs -2/15 = {-2/15:+.6f};  a3 vs 0")
    # simple-shear consistency with K1 (S = 1, U1 = x2): must give 16/315, -26/315, 10/315
    A = np.zeros((3, 3)); A[0, 1] = 1.0
    S, B = basis(A)
    b2 = sum(ai * Bi for ai, Bi in zip(a, B))
    P(f"simple shear from the fitted form: b2_11 {b2[0, 0]:+.6f}  b2_22 {b2[1, 1]:+.6f}  b2_33 {b2[2, 2]:+.6f}  "
      f"(K1 log: +0.050794 -0.082540 +0.031746)")
    # RK4 check at small t on one random gradient, two step counts
    A = As[0]; S, B = basis(A)
    for t in (0.02, 0.04):
        for steps in (40, 80):
            be = K1.bof(K1.exact(80000, A, t, steps=steps))
            bs = c0 * S * t + sum(ai * Bi for ai, Bi in zip(a, B)) * t**2
            P(f"RK4 check t {t}: steps {steps}: max|b_exact - b_series| = {np.max(np.abs(be - bs)):.2e}  (O(t^3) expected)")
    P("realizability of the truncation in simple shear: b22 = -(26/315)(St)^2 >= -1/3 requires St <= "
      f"{np.sqrt((1/3) / (26/315)):.3f}")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
