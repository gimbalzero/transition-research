"""Exploration, screen-grade, paper only: the no-slip part (E3) of turbmom_v2_exact_motion_one_wave.py again, with the SAME made-up fields at both height resolutions.
In the first run the phases of the random fields hung on the basis, so the two resolutions held different states.  Page: reports/turbmom_ops/pieces/exact_motion/walls.md."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import scipy.linalg as sl

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_exact_motion_one_wave as O  # noqa: E402

H = O.H


def run(job):
    p, (kx, kz), Nv, eps = job
    b = O.Plane(4, 4, 2 * np.pi / kx, 2 * np.pi / kz, Nv, 1 / O.RE, workers=1)
    m = int(np.where((b.ix == 1) & (b.iz == 1))[0][0])
    F = b.F.reshape(b.nw, 3, len(b.y), b.M)[m]
    ref = np.exp(0.7 * b.y) * (1 - b.y ** 2) * np.array([[1], [0.6j], [0.3 - 0.8j]])
    look = np.einsum("cy,y,cya->a", ref.conj(), b.w, F)                   # a fixed field, against which every phase is set
    L = b.linear((b.phi.T * b.w) @ (O.A0 * (1 - np.cosh(O.BETA * b.y) / np.cosh(O.BETA))))[m]
    lam, V = np.linalg.eigh(b.stokes[m])
    t = look @ V
    V = V * (t.conj() / abs(t))
    g = np.random.default_rng(12)
    Z = (g.normal(size=(200, 400)) + 1j * g.normal(size=(200, 400)))[:len(lam)]
    w = (1 + lam / lam[9]) ** (-p / 2)
    R = sl.solve_continuous_lyapunov(L - O.DRAIN * np.eye(len(lam)), -(V * w @ (Z @ H(Z) / 400) @ H(V * w)))
    R = (R + H(R)) / 2
    total = np.trace(R).real / np.linalg.norm(R, 2)
    R, probe = R / np.linalg.norm(R, 2), (V * w)[:, :6].sum(1)
    probe = probe / np.linalg.norm(probe)
    e, X = np.linalg.eigh(R)
    X, r = X[:, e > eps], np.diag(e[e > eps]) + 0j
    dt, G, bare = 1 / O.DRAIN / 10, np.eye(len(R)) + 0j, np.eye(len(R)) + 0j
    for i in range(10):
        E = sl.expm(dt * L) * np.exp(-O.DRAIN ** 2 * (i + .5) * dt * dt)
        bare, W = E @ bare, H(X) @ E @ G
        S = W @ R @ H(W)
        G = X @ O.least(r, (S + H(S)) / 2, 1e-4 * eps) @ W
    out = [total]
    for Y in (G, bare):
        f = np.polynomial.legendre.legfit(b.y, np.stack([F[c] @ (Y @ probe) for c in (0, 1)], 1), len(b.y) - 1)
        at = lambda yp: abs(np.polynomial.legendre.legval(-1 + yp / O.RE, f))
        out += [*(np.log(at(1.) / at(.3)) / np.log(1 / .3)), at(.01)[0] / .01]
    return out


if __name__ == "__main__":
    states = [(p, w) for p in (2, 4) for w in ((2.4, 14.5), (1., 4.))]
    jobs = [(*s, Nv, eps) for eps in (1e-6, 1e-4) for s in states for Nv in (64, 48)]
    with ProcessPoolExecutor(4) as ex:
        out = dict(zip(jobs, ex.map(run, jobs)))
    for eps in (1e-4, 1e-6):
        ok = True
        print("border %.0e" % eps)
        for s in states:
            a, f = (out[(*s, Nv, eps)] for Nv in (48, 64))
            d = [abs(f[i] / a[i] - 1) for i in (0, 3, 6)]
            ok &= max(abs(a[1] - 1), abs(a[2] - 2), abs(f[1] - 1), abs(f[2] - 2)) < .1 and d[1] < .05
            print("  state C, p = %d, wave %s: total energy at 48 and 64 differs by %.1f%%; capped: powers %.2f %.2f and %.2f %.2f, wall slope differs by %.1f%%; never capped: by %.1f%%"
                  % (*s, 100 * d[0], *a[1:3], *f[1:3], 100 * d[1], 100 * d[2]))
        print("  E3: powers within 0.1 of 1 and 2, wall slope within 5%:", "holds" if ok else "FAILS")
