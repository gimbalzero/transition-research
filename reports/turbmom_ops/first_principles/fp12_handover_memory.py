"""fp12: scrambling with memory (births inherit P R P, weighted by n.R.n), as frozen in LOOP8_FREEZE.md (1d36e73).

Owner sandbox, 2026-12-13. Screen-grade. Exits non-zero if the frozen criterion FAILS.
"""
import os
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "data")
SS = np.round(np.concatenate([np.arange(0.1, 1.001, 0.1), np.arange(1.25, 3.001, 0.25)]), 4)
BETA_MAX = 60.0


def trajectories(ntheta, nphi, steps):
    dbeta = BETA_MAX / steps
    mu, wmu = np.polynomial.legendre.leggauss(ntheta)
    phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    MU, PH = np.meshgrid(mu, phi, indexing="ij")
    wt = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
    st = np.sqrt(1 - MU**2)
    k0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)
    n = k0.shape[0]
    kx, ky0, kz = k0[:, 0], k0[:, 1], k0[:, 2]

    def rhs(beta, M):
        k = k0.copy()
        k[:, 1] = ky0 - beta * kx
        col = 2 * k * (kx / np.sum(k * k, 1))[:, None]
        col[:, 0] -= 1.0
        return col[:, :, None] * M[:, 1:2, :]

    M = np.repeat(np.eye(3)[None], n, 0)
    Ms = np.empty((steps + 1, n, 3, 3), np.float32)
    basis = np.empty((steps + 1, n, 4), np.float32)
    for i in range(steps + 1):
        b = i * dbeta
        Ms[i] = M
        ky = ky0 - b * kx
        k2 = kx**2 + ky**2 + kz**2
        basis[i] = np.stack([kx**2 / k2, ky**2 / k2, kz**2 / k2, -2 * kx * ky / k2], 1)
        k1 = rhs(b, M); k2_ = rhs(b + dbeta / 2, M + dbeta / 2 * k1)
        k3 = rhs(b + dbeta / 2, M + dbeta / 2 * k2_); k4 = rhs(b + dbeta, M + dbeta * k3)
        M = M + dbeta / 6 * (k1 + 2 * k2_ + 2 * k3 + k4)
    return np.arange(steps + 1) * dbeta, wt, k0, Ms, basis


def trap(f, x):
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x)))


def renewal(s, Rhat, beta, wt, k0, Ms, basis):
    dbeta = beta[1] - beta[0]
    R = np.array([[Rhat[0], -Rhat[3], 0.0], [-Rhat[3], Rhat[1], 0.0], [0.0, 0.0, Rhat[2]]])
    P0 = np.eye(3)[None] - k0[:, :, None] * k0[:, None, :]
    C0 = P0 @ R @ P0
    t0 = np.trace(C0, axis1=1, axis2=2)
    bd = wt * np.einsum("ni,ij,nj->n", k0, R, k0) * t0                    # birth density over directions
    bd /= bd.sum()
    C0n = (C0 / t0[:, None, None]).astype(np.float32)
    T = Ms @ C0n[None]
    r = np.stack([np.sum(T[..., 0, :] * Ms[..., 0, :], -1), np.sum(T[..., 1, :] * Ms[..., 1, :], -1),
                  np.sum(T[..., 2, :] * Ms[..., 2, :], -1), -np.sum(T[..., 0, :] * Ms[..., 1, :], -1)], -1).astype(np.float64)
    q = 3 * s * (basis @ Rhat.astype(np.float32)).astype(np.float64)
    Lam = np.zeros_like(q)
    Lam[1:] = np.cumsum(0.5 * (q[1:] + q[:-1]), 0) * dbeta
    surv = np.exp(-Lam) * bd[None, :]
    e = r[..., 0] + r[..., 1] + r[..., 2]
    H = np.sum(q * surv * e, 1)
    F = lambda l: trap(H * np.exp(-l * beta), beta) - 1.0
    if F(1e-3) <= 0:
        return None
    lam = brentq(F, 1e-3, 20.0)
    w = np.exp(-lam * beta)
    Rn = np.array([trap(np.sum(surv * r[..., c], 1) * w, beta) for c in range(4)])
    return lam, Rn / Rn[:3].sum(), H[-1] * w[-1] / lam


def solve_all(ntheta, nphi, steps):
    traj = trajectories(ntheta, nphi, steps)
    Rhat = np.array([0.5, 0.2, 0.3, 0.1])
    rows = []
    for s in SS:
        conv, out, it = False, None, 0
        for it in range(400):
            out = renewal(s, Rhat, *traj)
            if out is None:
                break
            done = np.max(np.abs(out[1] - Rhat)) < 1e-6
            Rhat = 0.5 * Rhat + 0.5 * out[1]
            if done:
                conv = True
                break
        rows.append((s, out[0] if out else np.nan, Rhat.copy() if out else np.full(4, np.nan), conv, it + 1, out[2] if out else np.nan))
        if out is None:
            Rhat = np.array([0.5, 0.2, 0.3, 0.1])
    return rows


if __name__ == "__main__":
    with ProcessPoolExecutor(2) as ex:
        fa, fb = ex.submit(solve_all, 32, 64, 1500), ex.submit(solve_all, 48, 96, 2250)
        rows, rows2 = fa.result(), fb.result()
    meas = []
    for run in "uwx":
        d = np.loadtxt(os.path.join(DATA, "homogeneous_shear_rogers_moin1987", f"hom23{run}U.dat"), skiprows=4)
        d = d[d[:, 0] >= 8]
        q2 = d[:, 1] + d[:, 2] + d[:, 3]
        meas.append(np.c_[d[:, 1] / q2, d[:, 2] / q2, d[:, 3] / q2, -d[:, 4] / q2])
    meas = np.vstack(meas)
    m = np.median(meas, 0)
    names = ["uu/q2", "vv/q2", "ww/q2", "-uv/q2"]
    print(f"measured (Rogers & Moin, {len(meas)} rows with St >= 8): " + ", ".join(
        f"{n} {v:.3f} [{lo:.3f}, {hi:.3f}]" for n, v, lo, hi in zip(names, m, meas.min(0), meas.max(0))))
    valid = [r for r in rows if r[3]]
    print(f"fixed point converged at {len(valid)} of {len(rows)} values of s (refined grid: {len([r for r in rows2 if r[3]])})")
    print("diagnostic (not a test): ratios against s")
    print("       s   lambda   uu/q2   vv/q2   ww/q2  -uv/q2   worst error   iterations")
    for r in rows:
        if not r[3]:
            print(f"   {r[0]:5.2f}  fixed point not converged or no growing state (after {r[4]} iterations)")
            continue
        print(f"   {r[0]:5.2f}  {r[1]:.4f}  " + "  ".join(f"{v:.3f}" for v in r[2]) + f"   {np.max(np.abs(r[2]/m-1)):.0%}   {r[4]}")
    if not valid:
        print("VERDICT: FAIL (no converged state)")
        sys.exit(1)
    best = max(valid, key=lambda r: r[1])
    s, lam, R = best[0], best[1], best[2]
    j = list(SS).index(s)
    valid2 = [r for r in rows2 if r[3]]
    best2 = max(valid2, key=lambda r: r[1]) if valid2 else None
    dR = np.max(np.abs(rows2[j][2] / R - 1)) if rows2[j][3] else np.inf
    conv = dR < 0.01 and best2 is not None and best2[0] == s
    edge = s in (SS[0], SS[-1])
    err = R / m - 1
    print(f"s* = {s:.2f}{' (END OF GRID: FAIL)' if edge else ''} (refined grid: {best2[0] if best2 else float('nan'):.2f}), growth rate {lam:.4f}, "
          f"energy balance lambda - 2(-uv/q2) = {lam - 2*R[3]:+.1e}; largest change of a ratio on refinement {dR:.1e}: {'PASS' if conv else 'FAIL'}")
    print("prediction at s*: " + ", ".join(f"{n} {v:.3f} ({e:+.0%})" for n, v, e in zip(names, R, err)))
    closer = abs(R[3] - 0.156) < abs(0.127 - 0.156)
    print(f"stated purpose: -uv/q2 closer to 0.156 than LOOP4's 0.127? {'YES' if closer else 'NO'}")
    ok = conv and not edge and bool(np.all(np.abs(err) <= 0.25))
    print("VERDICT: " + ("PASS" if ok else "FAIL"))
    sys.exit(0 if ok else 1)
