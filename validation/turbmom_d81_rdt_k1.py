"""D81 kill test K1 (frozen at D81 section 0 before this script ran): second-order rapid-distortion anisotropy in
simple shear at S t = 15/(4 pi), against channel DNS at y+ 100.

    python validation/turbmom_d81_rdt_k1.py     # -> turbmom_d81_rdt_k1.log

Exact linear RDT of initially isotropic homogeneous turbulence under a uniform gradient A (U_i = A_ij x_j):
    dkappa/dt = -A^T kappa,   du/dt = M u,   M = -A + 2 kappa kappa^T A / |kappa|^2.
R_ij = average over wave-vector directions of sum over the two initial polarisations of u_i u_j (k = 1 initially).
The Taylor coefficients R'(0), R''(0) are computed per direction from M and dM/dt, then averaged on a Fibonacci
sphere (two sizes, to show the quadrature converged).  The untruncated RDT at the same S t is integrated with RK4.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
ROOT = HERE.parents[1]
ST = 15.0 / (4.0 * np.pi)


def sphere(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], axis=1)


def pols(K):
    a = np.where(np.abs(K[:, [0]]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    e1 = np.cross(K, a); e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(K, e1)
    return e1, e2


def Mof(K, A):
    kk = K[:, :, None] * K[:, None, :] / np.sum(K * K, axis=1)[:, None, None]
    return -A[None] + 2 * kk @ A[None]


def taylor(n, A):
    K = sphere(n); e1, e2 = pols(K)
    M = Mof(K, A)
    Kd = -(K @ A)                                     # dkappa/dt = -A^T kappa  (row form: kappa A)
    k2 = np.sum(K * K, axis=1)
    kkd = (Kd[:, :, None] * K[:, None, :] + K[:, :, None] * Kd[:, None, :]) / k2[:, None, None] \
        - 2 * np.sum(K * Kd, axis=1)[:, None, None] * K[:, :, None] * K[:, None, :] / k2[:, None, None] ** 2
    Md = 2 * kkd @ A[None]
    R0 = R1 = R2 = 0.0
    for e in (e1, e2):
        u = e[:, :, None]; ud = M @ u; udd = (Md + M @ M) @ u
        R0 = R0 + np.mean(u @ u.transpose(0, 2, 1), axis=0)
        R1 = R1 + np.mean(ud @ u.transpose(0, 2, 1) + u @ ud.transpose(0, 2, 1), axis=0)
        R2 = R2 + np.mean(udd @ u.transpose(0, 2, 1) + 2 * ud @ ud.transpose(0, 2, 1) + u @ udd.transpose(0, 2, 1), axis=0)
    return R0, R1, R2


def exact(n, A, T, steps=400):
    K = sphere(n); e1, e2 = pols(K)
    R = 0.0
    for e in (e1, e2):
        k = K.copy(); u = e.copy(); h = T / steps

        def f(k, u):
            return -(k @ A), (Mof(k, A) @ u[:, :, None])[:, :, 0]
        for _ in range(steps):
            a1 = f(k, u); a2 = f(k + 0.5 * h * a1[0], u + 0.5 * h * a1[1])
            a3 = f(k + 0.5 * h * a2[0], u + 0.5 * h * a2[1]); a4 = f(k + h * a3[0], u + h * a3[1])
            k = k + h / 6 * (a1[0] + 2 * a2[0] + 2 * a3[0] + a4[0]); u = u + h / 6 * (a1[1] + 2 * a2[1] + 2 * a3[1] + a4[1])
        R = R + np.mean(u[:, :, None] * u[:, None, :], axis=0)
    return R


def bof(R):
    return R / np.trace(R) - np.eye(3) / 3.0


def dns_b(yplus=100.0):
    f = ROOT / "data/channel_dns/hoyas_jimenez_Re2000.prof"
    a = np.loadtxt([ln for ln in f.read_text().splitlines() if ln.strip() and not ln.lstrip().startswith("%")])
    y = a[:, 1]
    uu, vv, ww, uv = (np.interp(yplus, y, a[:, 3]) ** 2, np.interp(yplus, y, a[:, 4]) ** 2,
                      np.interp(yplus, y, a[:, 5]) ** 2, np.interp(yplus, y, a[:, 10]))
    R = np.array([[uu, uv, 0], [uv, vv, 0], [0, 0, ww]])
    return bof(R)


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    A = np.zeros((3, 3)); A[0, 1] = 1.0                  # simple shear, S = 1: U1 = x2
    P("D81 K1. Section 0 of D81 (reports/turbmom_derivations.md) was committed before this script ran.")
    P(f"S t = 15/(4 pi) = {ST:.4f} (time scale fixed by nu_t = k/omega in the pi-only closure's log layer)")
    for n in (20000, 80000):
        R0, R1, R2 = taylor(n, A)
        k0 = 0.5 * np.trace(R0)
        b1 = (R1 - np.trace(R1) / 3 * np.eye(3)) / (2 * k0)      # d b / d(St) at 0 (trace of R1 is 0 here)
        P(f"quadrature n {n}: trace R0/2 = {k0:.6f}; db12/d(St) = {b1[0, 1]:+.6f} (exact -2/15 = {-2 / 15:+.6f} with S = dU/dy, i.e. -4/15 per S_12); "
          f"tr R1 = {np.trace(R1):+.2e}")
    # second order: b(t) = [R0 + t R1 + t^2/2 R2] / tr[...] - I/3, expanded to t^2
    tr0, tr1, tr2 = np.trace(R0), np.trace(R1), np.trace(R2)
    c1 = R1 / tr0 - R0 * tr1 / tr0**2
    c2 = 0.5 * R2 / tr0 - R1 * tr1 / tr0**2 - R0 * (0.5 * tr2 / tr0**2 - tr1**2 / tr0**3)
    P("second-order coefficients (b = c1 St + c2 (St)^2), n 80000:")
    for (i, j), nm in (((0, 0), "b11"), ((1, 1), "b22"), ((2, 2), "b33"), ((0, 1), "b12")):
        P(f"  {nm}: c1 {c1[i, j]:+.6f}  c2 {c2[i, j]:+.6f}")
    bt = c1 * ST + c2 * ST**2
    be = bof(exact(80000, A, ST))
    bd = dns_b()
    P("")
    P("| component | truncated (2nd order) at St 1.194 | exact RDT at St 1.194 (reading) | channel DNS y+ 100, Re_tau 2000 |")
    P("|---|---|---|---|")
    for (i, j), nm in (((0, 0), "b11"), ((1, 1), "b22"), ((2, 2), "b33"), ((0, 1), "b12")):
        P(f"| {nm} | {bt[i, j]:+.4f} | {be[i, j]:+.4f} | {bd[i, j]:+.4f} |")
    d_t, d_d = bt[2, 2] - bt[1, 1], bd[2, 2] - bd[1, 1]
    P(f"| b33 - b22 | {d_t:+.4f} | {be[2, 2] - be[1, 1]:+.4f} | {d_d:+.4f} |")
    P("")
    k1 = np.sign(d_t) == np.sign(d_d)
    k2 = 0.5 <= abs(d_t) / abs(d_d) <= 2.0
    k3 = np.sign(bt[0, 0]) == np.sign(bd[0, 0])
    P(f"K1.1 sign of b33 - b22 as DNS: {k1};  K1.2 |b33 - b22| within a factor 2 of DNS: {k2} "
      f"(ratio {abs(d_t) / abs(d_d):.2f});  K1.3 sign of b11 as DNS: {k3}")
    P("")
    P("Reading (not part of K1): QCR-equivalent coefficient on the roll-driving difference. In simple shear the QCR term "
      "(Spalart 2000, O_12 = 1) on a Boussinesq base gives b33 - b22 = 2 c_cr1 |b12| (and b33 = 0); so c_eq = (b33 - b22)/(2|b12|):")
    P(f"  truncated RDT {d_t / (2 * abs(bt[0, 1])):.3f};  exact RDT {(be[2, 2] - be[1, 1]) / (2 * abs(be[0, 1])):.3f};  "
      f"channel DNS y+ 100 {d_d / (2 * abs(bd[0, 1])):.3f};  QCR as published (fitted) 0.3")
    P("K1 OUTCOME: " + ("SURVIVES (K2 is next, its own section first)." if (k1 and k2 and k3) else "KILLED."))
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
