"""ASBM readings check (reports/turbmom_ops/b1d/baseline_asbm.md section 3).  Algebra only: no flow is solved.

Compares three places where TF-85 cannot be taken literally, or is inconsistent, with the report's own numbers:
the parameter r (eq. 3.23), the argument of phi_1 along eta_m = 1 (eqs. 3.58-3.61), and the transport coefficient.
Numbers of TF-85 used: log-layer state eq. 4.69 and 3.68-3.69, eq. 4.74-4.75, figure 5.4(d) (beta = 1).
"""
import numpy as np

A0, P0, B0 = 1.6, 1.3, 1.0


def a_strained(Gt):
    """eq. 3.15 for simple shear, solved by damped iteration on the full tensor."""
    S = np.zeros((3, 3))
    S[0, 1] = S[1, 0] = Gt / 2
    a = np.eye(3) / 3
    for _ in range(100000):
        new = np.eye(3) / 3 + (S @ a + a @ S - 2 / 3 * np.trace(S @ a) * np.eye(3)) / (A0 + 2 * np.sqrt(np.trace(S @ S @ a)))
        if np.abs(new - a).max() < 1e-14:
            return new
        a = 0.5 * (a + new)
    raise RuntimeError("no convergence")


def state(Gt, r_reading, phi_reading):
    a_s = a_strained(Gt)
    m, d = (a_s[0, 0] + a_s[1, 1]) / 2, a_s[0, 1]
    S = np.zeros((3, 3))
    S[0, 1] = S[1, 0] = 0.5
    W = np.zeros((3, 3))
    W[0, 1], W[1, 0] = 0.5, -0.5
    # sin(2 theta) of the rotation H(r) of eq. 3.17-3.22, r <= 1
    if r_reading == "final":
        s2 = d / m
    else:  # "strained": r computed with a^s
        r = np.trace(a_s @ W @ S) / np.trace(S @ S @ a_s)
        s2 = np.sqrt(max(r, 0.0)) if abs(r) > 1e-12 else 0.0
    a = a_s.copy()
    a[0, 0], a[1, 1] = m + d * s2, m - d * s2
    a[0, 1] = a[1, 0] = d * np.sqrt(1 - s2 ** 2)
    a2 = np.sum(a * a)
    q = np.sqrt(1.5 * (a2 - 1 / 3))
    if phi_reading == "mapped":  # phi_1 at eta_f = (eta* + 1)/2 = 0
        ph, beta, chi1 = 1.0, 1.0, 0.5
    else:  # "literal": phi_1, beta_1 taken at eta_f = eta* = -1
        ph = 0.5
        beta = 1 / (1 + B0 / (1 - a2) * (1 + np.sqrt(a2 - 1 / 3)))
        chi1 = beta / 2
    phi = ph / (1 + (1 - a2) ** 2) * q / (q + P0 * (1 - a2))
    chi = chi1 * q ** 2
    gam = beta * np.sqrt(2 * phi * (1 - phi) / (1 + chi))
    I = np.eye(3)
    b = np.diag([0.0, 0.0, 1.0])
    ab = np.sum(a * b)
    rij = (1 - phi) / 2 * (I - a) + phi * a + (1 - phi) * chi * ((1 - ab) / 2 * I - (1 + ab) / 2 * a - b + a @ b + b @ a)
    eps = np.zeros((3, 3, 3))
    for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        eps[i, j, k], eps[j, i, k] = 1, -1
    M = (1 - chi * (1 - ab)) / 2 * I + chi * b - chi * a @ b
    T = np.einsum("ipr,pj->ijr", eps, a) + np.einsum("jpr,pi->ijr", eps, a)
    rij = rij + gam * np.einsum("ijr,r->ij", T, M[2])  # -gamma * Omega_3/|Omega|, Omega_3 = -shear
    dij = (1 - chi * (1 - ab)) / 2 * I - (1 - chi * (1 + ab)) / 2 * a + chi * b - chi * (a @ b + b @ a)
    return a, rij, dij, phi, chi, beta


def main():
    print("1. log layer, Gamma*tau = 1/0.3 (TF-85: r12 = -0.15 with P/eps = -2 r12 Gamma tau = 1)")
    print("   Kim values eq. 4.69: r11 .53 r22 .19 r33 .28 r12 -.15 ; d11 .19 d22 .35 d33 .46 d12 -.07")
    Gt = 1 / 0.3
    for rr in ("final", "strained"):
        for pr in ("mapped", "literal"):
            a, r, d, phi, chi, beta = state(Gt, rr, pr)
            print(f"   r from {rr:8s} a, phi_1 {pr:7s}: a11 {a[0,0]:.3f} a22 {a[1,1]:.3f} a12 {a[0,1]:.3f} phi {phi:.3f} "
                  f"chi {chi:.3f} beta {beta:.3f} | r11 {r[0,0]:.3f} r22 {r[1,1]:.3f} r33 {r[2,2]:.3f} r12 {r[0,1]:.4f} "
                  f"P/eps {-2 * r[0,1] * Gt:.3f} | d11 {d[0,0]:.3f} d22 {d[1,1]:.3f} d33 {d[2,2]:.3f} d12 {d[0,1]:.3f}")
    print("2. weak shear: r12 against eq. 4.57, r12 = -Gamma*tau/(6 a0)")
    for Gt in (1e-2, 1e-4):
        r = state(Gt, "final", "mapped")[1]
        print(f"   Gamma*tau {Gt:.0e}: r12/(-Gamma*tau/(6 a0)) = {r[0,1] / (-Gt / (6 * A0)):.5f}")
    print("3. eq. 4.74 with eq. 4.69-4.70, kappa = 0.38, F_eps = 0.3 (3 fd)^(1/6), 3 fd = 0.90")
    r12, r22, f12, rdf9, kappa, Ce = 0.15, 0.19, 0.22, 0.65, 0.38, 0.3
    F = Ce * 0.90 ** (1 / 6)
    C0 = Ce * (2.56 - rdf9 * 1.73)
    for alpha in (0.25, 0.5):
        inv = 2 * r12 ** 2 / (kappa ** 2 * alpha * r22) * (C0 / F * 2 * r12 - f12)
        k2 = 2 * r12 ** 2 / (alpha * r22) * (C0 / F * 2 * r12 - f12) * 1.45
        print(f"   alpha_k/sigma_k = {alpha:.2f}: sigma_omega = {1 / inv:.3f} (TF-85: 1.45); kappa at sigma_omega 1.45 = {np.sqrt(k2):.3f}")


if __name__ == "__main__":
    main()
