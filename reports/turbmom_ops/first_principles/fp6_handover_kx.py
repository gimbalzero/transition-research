"""fp6: hand-over with the pressure-derived rate 3 s S kx^2/k^2, exactly as frozen in LOOP3_FREEZE.md (8b2ec02).

Owner sandbox, 2026-12-13. Screen-grade. Exits non-zero if the frozen criterion FAILS.
"""
import os
import sys
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "data")
SS = np.round(np.concatenate([np.arange(0.1, 1.001, 0.05), np.arange(1.25, 3.001, 0.25), [4, 5, 6, 8, 10, 15, 20]]), 4)


def series(ntheta, nphi, dbeta, beta_max=200.0):
    """For every s: H(beta) = <sigma survival e> and W(beta) = <survival (uu, vv, ww, -uv)> over isotropic births."""
    mu, wmu = np.polynomial.legendre.leggauss(ntheta)
    phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    MU, PH = np.meshgrid(mu, phi, indexing="ij")
    wt = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
    st = np.sqrt(1 - MU**2)
    k0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)
    n = k0.shape[0]
    P0 = 0.5 * (np.eye(3)[None] - k0[:, :, None] * k0[:, None, :])
    kx, ky0 = k0[:, 0], k0[:, 1]
    K = np.sqrt(k0[:, 0]**2 + k0[:, 2]**2)

    def rhs(beta, M):
        k = k0.copy()
        k[:, 1] = ky0 - beta * kx
        col = 2 * k * (kx / np.sum(k * k, 1))[:, None]
        col[:, 0] -= 1.0
        return col[:, :, None] * M[:, 1:2, :]

    M = np.repeat(np.eye(3)[None], n, 0)
    steps = int(round(beta_max / dbeta))
    H = np.empty((len(SS), steps + 1))
    W = np.empty((len(SS), steps + 1, 4))
    for i in range(steps + 1):
        b = i * dbeta
        R = M @ P0 @ M.transpose(0, 2, 1)
        r = np.stack([R[:, 0, 0], R[:, 1, 1], R[:, 2, 2], -R[:, 0, 1]], 1)
        e = r[:, 0] + r[:, 1] + r[:, 2]
        lam_int = (kx / K) * (np.arctan((b * kx - ky0) / K) + np.arctan(ky0 / K))
        haz = 3 * kx**2 / (K**2 + (ky0 - b * kx)**2)
        surv = np.exp(-3 * SS[:, None] * lam_int[None, :]) * wt[None, :]
        H[:, i] = SS * (surv @ (haz * e))
        W[:, i] = surv @ r
        k1 = rhs(b, M); k2 = rhs(b + dbeta / 2, M + dbeta / 2 * k1)
        k3 = rhs(b + dbeta / 2, M + dbeta / 2 * k2); k4 = rhs(b + dbeta, M + dbeta * k3)
        M = M + dbeta / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return np.arange(steps + 1) * dbeta, H, W


def trap(f, x):
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x)))


def states(beta, H, W):
    rows = []
    for j, s in enumerate(SS):
        F = lambda l: trap(H[j] * np.exp(-l * beta), beta) - 1.0
        if F(0.02) <= 0:
            rows.append((s, float("nan"), np.full(4, np.nan), np.nan))
            continue
        lam = brentq(F, 0.02, 20.0)
        w = np.exp(-lam * beta)
        R = np.array([trap(W[j][:, c] * w, beta) for c in range(4)])
        tail = H[j][-1] * w[-1] / lam
        rows.append((s, lam, R / R[:3].sum(), tail))
    return rows


ok = True
rows = states(*series(40, 80, 0.04))
rows2 = states(*series(80, 160, 0.02))
valid = [r for r in rows if np.isfinite(r[1])]
best = max(valid, key=lambda r: r[1])
s, lam, R, tail = best
j = list(SS).index(s)
best2 = max([r for r in rows2 if np.isfinite(r[1])], key=lambda r: r[1])
dR = np.max(np.abs(rows2[j][2] / R - 1))
conv = dR < 0.01 and best2[0] == s
ok &= conv
print(f"s* = {s:.2f} (refined grid: {best2[0]:.2f}), growth rate lambda = {lam:.4f} (refined {rows2[j][1]:.4f}), "
      f"truncation tail {tail:.1e}; largest change of a ratio on refinement {dR:.1e}: {'PASS' if conv else 'FAIL'}")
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
    if not np.isfinite(r[1]):
        print(f"   {r[0]:5.2f}  no growing state")
        continue
    print(f"   {r[0]:5.2f}  {r[1]:.4f}  " + "  ".join(f"{v:.3f}" for v in r[2]) + f"   {np.max(np.abs(r[2]/m-1)):.0%}"
          + ("   <- s*" if r[0] == s else "") + ("   <- smallest worst error" if r[0] == bestfit[0] else ""))
print("VERDICT: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
