"""fp5: hand-over as N with the exact operator in uniform shear, exactly as frozen in LOOP2_FREEZE.md (4165b57).

Owner sandbox, 2026-12-13. Screen-grade. Exits non-zero if the frozen criterion FAILS.
"""
import os
import sys
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "data")


def rdt(ntheta, nphi, dbeta, beta_max):
    """G_ij(beta): single-point stresses of initially isotropic turbulence (q^2 = 1) under total shear beta."""
    mu, wmu = np.polynomial.legendre.leggauss(ntheta)
    phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    MU, PH = np.meshgrid(mu, phi, indexing="ij")
    wt = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()             # sums to 1
    st = np.sqrt(1 - MU**2)
    k0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)  # unit vectors
    n = k0.shape[0]
    P0 = 0.5 * (np.eye(3)[None] - k0[:, :, None] * k0[:, None, :])

    def rhs(beta, M):
        k = k0.copy()
        k[:, 1] = k0[:, 1] - beta * k0[:, 0]
        col = 2 * k * (k[:, 0] / np.sum(k * k, 1))[:, None]                  # 2 k_i k_1 / k^2
        col[:, 0] -= 1.0
        return col[:, :, None] * M[:, 1:2, :]                                # A_ij = col_i delta_j2

    M = np.repeat(np.eye(3)[None], n, 0)
    steps = int(round(beta_max / dbeta))
    G = np.empty((steps + 1, 3, 3))
    for i in range(steps + 1):
        G[i] = np.einsum("n,nij->ij", wt, M @ P0 @ M.transpose(0, 2, 1))
        b = i * dbeta
        k1 = rhs(b, M); k2 = rhs(b + dbeta / 2, M + dbeta / 2 * k1)
        k3 = rhs(b + dbeta / 2, M + dbeta / 2 * k2); k4 = rhs(b + dbeta, M + dbeta * k3)
        M = M + dbeta / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return np.arange(steps + 1) * dbeta, G


def trap(f, x):
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x)))


def state(s, beta, G):
    tr = G[:, 0, 0] + G[:, 1, 1] + G[:, 2, 2]
    lam = brentq(lambda l: s * trap(tr * np.exp(-(s + l) * beta), beta) - 1.0, 1e-9 - 0.0, 5.0)
    w = s * np.exp(-(s + lam) * beta)
    R = np.array([trap(G[:, 0, 0] * w, beta), trap(G[:, 1, 1] * w, beta), trap(G[:, 2, 2] * w, beta), -trap(G[:, 0, 1] * w, beta)])
    tail = s * tr[-1] * np.exp(-(s + lam) * beta[-1]) / (s + lam)
    return lam, R, tail


def solve(ntheta, nphi, dbeta, beta_max=150.0):
    beta, G = rdt(ntheta, nphi, dbeta, beta_max)
    ss = np.round(np.concatenate([np.arange(0.1, 1.0, 0.02), np.arange(1.0, 6.01, 0.25)]), 4)
    rows = [(s,) + state(s, beta, G) for s in ss]
    best = max(rows, key=lambda r: r[1])
    return beta, G, rows, best


ok = True
beta, G, rows, best = solve(48, 96, 0.02)
i1 = int(round(0.1 / 0.02))
c12 = -G[i1, 0, 1] / beta[i1] / (2 / 15)
ctr = (np.trace(G[i1]) - 1) / beta[i1]**2 / (2 / 15)
chk = abs(c12 - 1) < 0.01 and abs(ctr - 1) < 0.01
ok &= chk
print(f"self-check at beta = 0.1: -G12/(2 beta/15) = {c12:.4f}, (G-1)/(2 beta^2/15) = {ctr:.4f}: {'PASS' if chk else 'FAIL'}")
print("rapid distortion alone (no hand-over): beta, uu, vv, ww, -uv (q^2(0) = 1)")
for b in (2, 4, 8, 16):
    g = G[int(round(b / 0.02))]
    print(f"   {b:5.1f}  {g[0,0]:.3f}  {g[1,1]:.3f}  {g[2,2]:.3f}  {-g[0,1]:.3f}")

s, lam, R, tail = best
_, _, _, best2 = solve(96, 192, 0.01)
dR = np.max(np.abs(best2[2] / R - 1))
conv = dR < 0.01 and abs(best2[0] - s) < 0.03
ok &= conv
print(f"s* = {s:.2f} (refined grid: {best2[0]:.2f}), growth rate lambda = {lam:.4f}, truncation tail {tail:.1e}; "
      f"largest change of a ratio on refinement {dR:.1e}: {'PASS' if conv else 'FAIL'}")
edge = s <= rows[0][0] or s >= rows[-1][0]
if edge:
    ok = False
    print("s* is at the edge of the scanned range: FAIL (no interior maximum)")

meas = []
for run in "uwx":
    d = np.loadtxt(os.path.join(DATA, "homogeneous_shear_rogers_moin1987", f"hom23{run}U.dat"), skiprows=4)
    d = d[d[:, 0] >= 8]
    q2 = d[:, 1] + d[:, 2] + d[:, 3]
    meas.append(np.c_[d[:, 1] / q2, d[:, 2] / q2, d[:, 3] / q2, -d[:, 4] / q2])
meas = np.vstack(meas)
m = np.median(meas, 0)
names = ["uu/q2", "vv/q2", "ww/q2", "-uv/q2"]
print(f"measured (Rogers & Moin, {len(meas)} rows with St >= 8): " + ", ".join(f"{n} {v:.3f} [{lo:.3f}, {hi:.3f}]" for n, v, lo, hi in zip(names, m, meas.min(0), meas.max(0))))
f = np.array([[float(t) for t in ln.split()] for ln in open(os.path.join(DATA, "wall_budget_dns", "channel_lee_moser", "LM_Channel_5200_vel_fluc_prof.dat")) if ln.strip() and not ln.lstrip().startswith("%")])
sel = (f[:, 1] > 3 * np.sqrt(5200)) & (f[:, 1] < 0.15 * 5200)
q2 = f[sel, 2] + f[sel, 3] + f[sel, 4]
ch = [np.median(f[sel, 2] / q2), np.median(f[sel, 3] / q2), np.median(f[sel, 4] / q2), np.median(-f[sel, 5] / q2)]
print("channel 5200 log layer (reported, not scored): " + ", ".join(f"{n} {v:.3f}" for n, v in zip(names, ch)))
err = R / m - 1
print("prediction at s*: " + ", ".join(f"{n} {v:.3f} ({e:+.0%})" for n, v, e in zip(names, R, err)))
passed = bool(np.all(np.abs(err) <= 0.25))
ok &= passed
print("diagnostic (not a test): ratios against s")
print("      s   lambda   uu/q2   vv/q2   ww/q2  -uv/q2   worst error against the homogeneous-shear medians")
bestfit = min(rows, key=lambda r: np.max(np.abs(r[2] / m - 1)))
for r in rows:
    if abs(r[0] * 10 - round(r[0] * 10)) < 1e-9 and (r[0] <= 1.0 or abs(r[0] - round(r[0])) < 1e-9) or r[0] in (s, bestfit[0]):
        print(f"   {r[0]:4.2f}  {r[1]:.4f}  " + "  ".join(f"{v:.3f}" for v in r[2]) + f"   {np.max(np.abs(r[2]/m-1)):.0%}"
              + ("   <- s*" if r[0] == s else "") + ("   <- smallest worst error" if r[0] == bestfit[0] else ""))
print("VERDICT: " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
