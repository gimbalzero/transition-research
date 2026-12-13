"""fp8: uniform hand-over with viscosity in uniform shear, exactly as frozen in LOOP5_FREEZE.md (33b8831).

Owner sandbox, 2026-12-13. Screen-grade. Exits non-zero if the frozen criterion FAILS.
"""
import os
import sys
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "data")
SS = np.round(np.concatenate([np.arange(0.1, 1.001, 0.02), np.arange(1.25, 6.001, 0.25)]), 4)
BETA_MAX = 150.0


def rdt(d, ntheta, nphi, dbeta):
    """Viscous rapid distortion of isotropic births: G(beta) = <uu, vv, ww, -uv>, D(beta) = <k^2 e>."""
    mu, wmu = np.polynomial.legendre.leggauss(ntheta)
    phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    MU, PH = np.meshgrid(mu, phi, indexing="ij")
    wt = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
    st = np.sqrt(1 - MU**2)
    k0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)
    n = k0.shape[0]
    P0 = 0.5 * (np.eye(3)[None] - k0[:, :, None] * k0[:, None, :])
    kx, ky0 = k0[:, 0], k0[:, 1]

    def rhs(beta, M):
        k = k0.copy()
        k[:, 1] = ky0 - beta * kx
        col = 2 * k * (kx / np.sum(k * k, 1))[:, None]
        col[:, 0] -= 1.0
        return col[:, :, None] * M[:, 1:2, :]

    M = np.repeat(np.eye(3)[None], n, 0)
    steps = int(round(BETA_MAX / dbeta))
    G = np.empty((steps + 1, 4))
    D = np.empty(steps + 1)
    for i in range(steps + 1):
        b = i * dbeta
        R = M @ P0 @ M.transpose(0, 2, 1)
        visc = np.exp(-2 * d * (b - ky0 * kx * b**2 + kx**2 * b**3 / 3)) * wt
        r = np.stack([R[:, 0, 0], R[:, 1, 1], R[:, 2, 2], -R[:, 0, 1]], 1)
        G[i] = visc @ r
        k2 = 1 - 2 * ky0 * kx * b + kx**2 * b**2
        D[i] = visc @ (k2 * (r[:, 0] + r[:, 1] + r[:, 2]))
        k1 = rhs(b, M); k2_ = rhs(b + dbeta / 2, M + dbeta / 2 * k1)
        k3 = rhs(b + dbeta / 2, M + dbeta / 2 * k2_); k4 = rhs(b + dbeta, M + dbeta * k3)
        M = M + dbeta / 6 * (k1 + 2 * k2_ + 2 * k3 + k4)
    return np.arange(steps + 1) * dbeta, G, D


def trap(f, x):
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x)))


def state(s, d, beta, G, D):
    tr = G[:, 0] + G[:, 1] + G[:, 2]
    F = lambda l: s * trap(tr * np.exp(-(s + l) * beta), beta) - 1.0
    if F(-s + 0.02) <= 0:                      # no exponential state at this s (viscosity wins outright)
        return None
    lam = brentq(F, -s + 0.02, 5.0)
    w = s * np.exp(-(s + lam) * beta)
    R = np.array([trap(G[:, c] * w, beta) for c in range(4)])
    eps = 2 * d * trap(D * w, beta)
    return lam, R, eps


def at_d(d, ntheta=48, nphi=96, dbeta=0.03, s_fixed=None):
    beta, G, D = rdt(d, ntheta, nphi, dbeta)
    if s_fixed is not None:
        return (s_fixed,) + state(s_fixed, d, beta, G, D)
    rows = [(s,) + st for s in SS for st in [state(s, d, beta, G, D)] if st is not None]
    return max(rows, key=lambda r: r[1]) if rows else None


meas, grow, epsm = [], [], []
for run in "uwx":
    raw = np.loadtxt(os.path.join(DATA, "homogeneous_shear_rogers_moin1987", f"hom23{run}U.dat"), skiprows=4)
    S = float(open(os.path.join(DATA, "homogeneous_shear_rogers_moin1987", f"hom23{run}U.dat")).readlines()[1].split()[2])
    d_ = raw[raw[:, 0] >= 8]
    q2 = d_[:, 1] + d_[:, 2] + d_[:, 3]
    meas.append(np.c_[d_[:, 1] / q2, d_[:, 2] / q2, d_[:, 3] / q2, -d_[:, 4] / q2])
    epsm.append(d_[:, 5] / (S * q2))
    grow.append(np.diff(np.log(q2)) / np.diff(d_[:, 0]))
meas = np.vstack(meas); epsm = np.concatenate(epsm); grow = np.concatenate(grow)
m, eps_target = np.median(meas, 0), float(np.median(epsm))
names = ["uu/q2", "vv/q2", "ww/q2", "-uv/q2"]
print(f"measured (Rogers & Moin, {len(meas)} rows with St >= 8): " + ", ".join(
    f"{n} {v:.3f} [{lo:.3f}, {hi:.3f}]" for n, v, lo, hi in zip(names, m, meas.min(0), meas.max(0)))
    + f"; eps/(S q2) {eps_target:.4f} [{epsm.min():.4f}, {epsm.max():.4f}]; growth rate of q2 {np.median(grow):.4f}")

ok = True
print("diagnostic (not a test): state at s* against d")
print("        d     s*   lambda   uu/q2   vv/q2   ww/q2  -uv/q2  eps/(S q2)  energy balance 2(-uv/q2) - eps - lambda")
cache = {}
for d in (1e-5, 1e-4, 1e-3, 3e-3, 1e-2, 3e-2, 0.1, 0.3):
    cache[d] = at_d(d)
    if cache[d] is None:
        print(f"   {d:7.5f}  no exponential state at any s")
        continue
    s, lam, R, eps = cache[d]
    print(f"   {d:7.5f}  {s:4.2f}  {lam:+.4f}  " + "  ".join(f"{v:.3f}" for v in R) + f"   {eps:.4f}     {2*R[3]-eps-lam:+.1e}")
f = lambda d: (cache[d] if d in cache else cache.setdefault(d, at_d(d)))[3] - eps_target
# the frozen bracket is [1e-5, 0.3]; where no state exists the bracket ends at the largest d that has one
ds = [d for d in sorted(cache) if cache[d] is not None]
lo, hi = ds[0], ds[-1]
for a, b in zip(ds[:-1], ds[1:]):
    if f(a) * f(b) <= 0:
        lo, hi = a, b
        break
if f(lo) * f(hi) > 0:
    print(f"no value of d in [1e-5, 0.3] gives the measured dissipation {eps_target:.4f}: FAIL")
    print("VERDICT: FAIL")
    sys.exit(1)
dstar = brentq(f, lo, hi, xtol=1e-6, rtol=1e-4)
s, lam, R, eps = at_d(dstar)
s2, lam2, R2, eps2 = at_d(dstar, 96, 192, 0.015, s_fixed=s)
dR = np.max(np.abs(R2 / R - 1))
conv = dR < 0.01
edge = s in (SS[0], SS[-1])
bal = abs(2 * R[3] - eps - lam) < 1e-3
err = R / m - 1
print(f"d* = {dstar:.5f}, s* = {s:.2f}{' (END OF GRID: FAIL)' if edge else ''}, net growth rate {lam:+.4f} (measured {np.median(grow):.4f}, "
      f"not scored), eps/(S q2) {eps:.4f}")
print(f"energy balance 2(-uv/q2) - eps/(S q2) - lambda = {2*R[3]-eps-lam:+.1e}: {'PASS' if bal else 'FAIL'}")
print(f"largest change of a ratio on refinement {dR:.1e}: {'PASS' if conv else 'FAIL'}")
print("prediction: " + ", ".join(f"{n} {v:.3f} ({e:+.0%})" for n, v, e in zip(names, R, err)))
ok = conv and bal and not edge and bool(np.all(np.abs(err) <= 0.25))
print("VERDICT: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
