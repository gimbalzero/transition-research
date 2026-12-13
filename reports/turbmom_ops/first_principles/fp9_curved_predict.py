"""fp9: predicted stress ratios of the uniform hand-over model on curved shear flow, as frozen in LOOP6_FREEZE.md
(0986d87). Reads no data. Writes fp9_curved_table.json. Owner sandbox, 2026-12-13. Screen-grade.
"""
import json
import os
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
SS = np.round(np.concatenate([np.arange(0.1, 1.001, 0.02), np.arange(1.25, 6.001, 0.25)]), 4)
BETA_MAX, DBETA = 150.0, 0.03
E = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 0.0]])        # z x u


def operator(k, kx, omega):
    """B(k): du/dbeta = B u for unit shear with frame rotation omega (exact, with pressure)."""
    k2 = np.sum(k * k, 1)
    col = 2 * k * (kx / k2)[:, None]
    col[:, 0] -= 1.0
    B = np.zeros((k.shape[0], 3, 3))
    B[:, :, 1] = col
    P = np.eye(3)[None] - k[:, :, None] * k[:, None, :] / k2[:, None, None]
    return B - 2 * omega * (P @ E)


def rdt(omega, d, ntheta=48, nphi=96):
    mu, wmu = np.polynomial.legendre.leggauss(ntheta)
    phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
    MU, PH = np.meshgrid(mu, phi, indexing="ij")
    wt = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
    st = np.sqrt(1 - MU**2)
    k0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)
    P0 = 0.5 * (np.eye(3)[None] - k0[:, :, None] * k0[:, None, :])
    kx, ky0 = k0[:, 0], k0[:, 1]

    def rhs(beta, M):
        k = k0.copy()
        k[:, 1] = ky0 - beta * kx
        return operator(k, kx, omega) @ M

    M = np.repeat(np.eye(3)[None], k0.shape[0], 0)
    steps = int(round(BETA_MAX / DBETA))
    G = np.empty((steps + 1, 4))
    for i in range(steps + 1):
        b = i * DBETA
        R = M @ P0 @ M.transpose(0, 2, 1)
        visc = np.exp(-2 * d * (b - ky0 * kx * b**2 + kx**2 * b**3 / 3)) * wt
        G[i] = visc @ np.stack([R[:, 0, 0], R[:, 1, 1], R[:, 2, 2], -R[:, 0, 1]], 1)
        k1 = rhs(b, M); k2 = rhs(b + DBETA / 2, M + DBETA / 2 * k1)
        k3 = rhs(b + DBETA / 2, M + DBETA / 2 * k2); k4 = rhs(b + DBETA, M + DBETA * k3)
        M = M + DBETA / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return np.arange(steps + 1) * DBETA, G


def trap(f, x):
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x)))


def point(args):
    sc, d = args
    omega = -sc / (1 - sc)
    beta, G = rdt(omega, d)
    tr = G[:, 0] + G[:, 1] + G[:, 2]
    best = None
    for s in SS:
        F = lambda l: s * trap(tr * np.exp(-(s + l) * beta), beta) - 1.0
        if F(-s + 0.02) <= 0:
            continue
        lam = brentq(F, -s + 0.02, 8.0)
        if best is None or lam > best[1]:
            w = s * np.exp(-(s + lam) * beta)
            best = (float(s), lam, [trap(G[:, c] * w, beta) for c in range(4)])
    if best is None:
        return dict(Sc=sc, d=d, omega=omega, state=False)
    return dict(Sc=sc, d=d, omega=omega, state=True, s=best[0], lam=best[1], ratios=best[2],
                edge=bool(best[0] in (SS[0], SS[-1])))


if __name__ == "__main__":
    ok = True
    # self-check (ii): one mode along the span at omega = 0.25 grows at rate 0.5
    k = np.array([[0.0, 0.0, 1.0]])
    ev = np.max(np.linalg.eigvals(operator(k, k[:, 0], 0.25)[0]).real)
    c2 = abs(ev - 0.5) < 1e-3
    ok &= c2
    print(f"self-check (ii): growth rate of a spanwise mode at omega = 0.25: {ev:.4f} (exact 0.5): {'PASS' if c2 else 'FAIL'}")
    scs = np.round(np.arange(-0.30, 0.3001, 0.02), 2)
    jobs = [(float(sc), d) for d in (0.0, 0.0293) for sc in scs]
    with ProcessPoolExecutor(2) as ex:
        out = list(ex.map(point, jobs))
    z = next(o for o in out if o["Sc"] == 0.0 and o["d"] == 0.0)
    c1 = z["s"] == 0.32 and np.max(np.abs(np.array(z["ratios"]) - [0.520, 0.156, 0.324, 0.114])) < 1e-3
    ok &= c1
    print(f"self-check (i): Sc = 0 reproduces LOOP2 (s* {z['s']:.2f}, ratios " + ", ".join(f"{v:.3f}" for v in z["ratios"]) + f"): {'PASS' if c1 else 'FAIL'}")
    for d in (0.0, 0.0293):
        print(f"predicted long-time state, d = {d}:  Sc   omega    s*   lambda   uu/q2   vv/q2   ww/q2  |uv|/q2")
        for o in out:
            if o["d"] != d:
                continue
            if not o["state"]:
                print(f"   {o['Sc']:+.2f}  {o['omega']:+.3f}  no exponential state")
                continue
            print(f"   {o['Sc']:+.2f}  {o['omega']:+.3f}  {o['s']:4.2f}  {o['lam']:+.4f}  " + "  ".join(f"{v:.3f}" for v in o["ratios"])
                  + ("   (s* at an end of the grid)" if o["edge"] else ""))
    json.dump(out, open(os.path.join(HERE, "fp9_curved_table.json"), "w"), indent=1)
    print("ALL SELF-CHECKS PASS" if ok else "SELF-CHECK FAILED")
    sys.exit(0 if ok else 1)
