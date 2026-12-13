"""fp7: hand-over at the rate 3 s S (n.R.n)/q^2 set by the surrounding eddies, as frozen in LOOP4_FREEZE.md (3e9826b).

Owner sandbox, 2026-12-13. Screen-grade. Exits non-zero if the frozen criterion FAILS.
"""
import os
import sys
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "data")
SS = np.round(np.concatenate([np.arange(0.1, 1.001, 0.05), np.arange(1.25, 4.001, 0.25)]), 4)
BETA_MAX = 80.0


def trajectories(ntheta, nphi, steps):
    """Per mode and per step: stresses r = (uu, vv, ww, -uv) and the basis of n.R.n, for isotropic births."""
    dbeta = BETA_MAX / steps
    mu, wmu = np.polynomial.legendre.leggauss(ntheta)
    phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    MU, PH = np.meshgrid(mu, phi, indexing="ij")
    wt = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
    st = np.sqrt(1 - MU**2)
    k0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)
    n = k0.shape[0]
    P0 = 0.5 * (np.eye(3)[None] - k0[:, :, None] * k0[:, None, :])
    kx, ky0, kz = k0[:, 0], k0[:, 1], k0[:, 2]

    def rhs(beta, M):
        k = k0.copy()
        k[:, 1] = ky0 - beta * kx
        col = 2 * k * (kx / np.sum(k * k, 1))[:, None]
        col[:, 0] -= 1.0
        return col[:, :, None] * M[:, 1:2, :]

    M = np.repeat(np.eye(3)[None], n, 0)
    r = np.empty((steps + 1, n, 4), np.float32)
    basis = np.empty((steps + 1, n, 4), np.float32)
    for i in range(steps + 1):
        b = i * dbeta
        R = M @ P0 @ M.transpose(0, 2, 1)
        r[i] = np.stack([R[:, 0, 0], R[:, 1, 1], R[:, 2, 2], -R[:, 0, 1]], 1)
        ky = ky0 - b * kx
        k2 = kx**2 + ky**2 + kz**2
        basis[i] = np.stack([kx**2 / k2, ky**2 / k2, kz**2 / k2, -2 * kx * ky / k2], 1)
        k1 = rhs(b, M); k2_ = rhs(b + dbeta / 2, M + dbeta / 2 * k1)
        k3 = rhs(b + dbeta / 2, M + dbeta / 2 * k2_); k4 = rhs(b + dbeta, M + dbeta * k3)
        M = M + dbeta / 6 * (k1 + 2 * k2_ + 2 * k3 + k4)
    return np.arange(steps + 1) * dbeta, wt, r, basis


def trap(f, x):
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x)))


def renewal(s, Rhat, beta, wt, r, basis):
    dbeta = beta[1] - beta[0]
    q = 3 * s * (basis @ Rhat.astype(np.float32)).astype(np.float64)                  # hazard, steps x modes
    Lam = np.zeros_like(q)
    Lam[1:] = np.cumsum(0.5 * (q[1:] + q[:-1]), 0) * dbeta
    surv = np.exp(-Lam) * wt[None, :]
    e = (r[:, :, 0] + r[:, :, 1] + r[:, :, 2]).astype(np.float64)
    H = np.sum(q * surv * e, 1)
    F = lambda l: trap(H * np.exp(-l * beta), beta) - 1.0
    if F(1e-3) <= 0:
        return None
    lam = brentq(F, 1e-3, 20.0)
    w = np.exp(-lam * beta)
    R = np.array([trap(np.sum(surv * r[:, :, c], 1) * w, beta) for c in range(4)])
    return lam, R / R[:3].sum(), H[-1] * w[-1] / lam


def solve_all(ntheta, nphi, steps):
    traj = trajectories(ntheta, nphi, steps)
    Rhat = np.array([1 / 3, 1 / 3, 1 / 3, 0.0])
    rows = []
    for s in SS:
        conv, out = False, None
        for it in range(300):
            out = renewal(s, Rhat, *traj)
            if out is None:
                break
            new = 0.5 * Rhat + 0.5 * out[1]
            done = np.max(np.abs(out[1] - Rhat)) < 1e-6
            Rhat = new
            if done:
                conv = True
                break
        rows.append((s, out[0] if out else np.nan, Rhat.copy() if out else np.full(4, np.nan), conv, it + 1, out[2] if out else np.nan))
        if out is None:
            Rhat = np.array([1 / 3, 1 / 3, 1 / 3, 0.0])
    return rows


ok = True
from concurrent.futures import ProcessPoolExecutor
with ProcessPoolExecutor(2) as ex:                       # the two grids are independent; run them side by side
    fa, fb = ex.submit(solve_all, 40, 80, 2000), ex.submit(solve_all, 60, 120, 3000)
    rows, rows2 = fa.result(), fb.result()
valid = [r for r in rows if r[3]]
best = max(valid, key=lambda r: r[1])
s, lam, R = best[0], best[1], best[2]
j = list(SS).index(s)
valid2 = [r for r in rows2 if r[3]]
best2 = max(valid2, key=lambda r: r[1])
dR = np.max(np.abs(rows2[j][2] / R - 1))
conv = dR < 0.01 and best2[0] == s
ok &= conv
print(f"s* = {s:.2f} (refined grid: {best2[0]:.2f}), growth rate lambda = {lam:.4f} (refined {rows2[j][1]:.4f}), fixed point in "
      f"{best[4]} iterations, truncation tail {best[5]:.1e}; largest change of a ratio on refinement {dR:.1e}: {'PASS' if conv else 'FAIL'}")
print(f"fixed point converged at {len(valid)} of {len(rows)} values of s (refined grid: {len(valid2)})")
if s in (SS[0], SS[-1]):
    ok = False
    print("s* is at an end of the grid: FAIL (no interior maximum)")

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
f = np.array([[float(t) for t in ln.split()] for ln in open(os.path.join(
    DATA, "wall_budget_dns", "channel_lee_moser", "LM_Channel_5200_vel_fluc_prof.dat")) if ln.strip() and not ln.lstrip().startswith("%")])
sel = (f[:, 1] > 3 * np.sqrt(5200)) & (f[:, 1] < 0.15 * 5200)
q2 = f[sel, 2] + f[sel, 3] + f[sel, 4]
ch = [np.median(f[sel, 2] / q2), np.median(f[sel, 3] / q2), np.median(f[sel, 4] / q2), np.median(-f[sel, 5] / q2)]
print("channel 5200 log layer (reported, not scored): " + ", ".join(f"{n} {v:.3f}" for n, v in zip(names, ch)))
err = R / m - 1
print("prediction at s*: " + ", ".join(f"{n} {v:.3f} ({e:+.0%})" for n, v, e in zip(names, R, err)))
ok &= bool(np.all(np.abs(err) <= 0.25))
print("diagnostic (not a test): ratios against s")
print("       s   lambda   uu/q2   vv/q2   ww/q2  -uv/q2   worst error against the homogeneous-shear medians")
bestfit = min(valid, key=lambda r: np.max(np.abs(r[2] / m - 1)))
for r in rows:
    if not r[3]:
        print(f"   {r[0]:5.2f}  fixed point not converged or no growing state")
        continue
    print(f"   {r[0]:5.2f}  {r[1]:.4f}  " + "  ".join(f"{v:.3f}" for v in r[2]) + f"   {np.max(np.abs(r[2]/m-1)):.0%}"
          + ("   <- s*" if r[0] == s else "") + ("   <- smallest worst error" if r[0] == bestfit[0] else ""))
print("VERDICT: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
