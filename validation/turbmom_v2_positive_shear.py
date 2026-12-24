"""Exploration, screen-grade, paper only, no data: can the candidate equation give negative energy under shear?   Page: reports/turbmom_ops/ideas/v2_equation.md, missing item 1.
As turbmom_v2_positive_energy.py, with uniform shear U = S y (and frame rotation W, R = -2W/S) in all three legs of step 3 in place of spin alone.  An empty wave k in round surroundings
(spectrum k^-5/3) receives
    N = int_0^inf dt exp(-M(t)) B(k)[ G_p R_p , G_q R_q ] B(k0)^T G_k^T  + transpose,
k0, p0, q0 the waves a time t earlier (tilted back by the shear), G the exact linear response from then to now, pressure included, M the fading collected on the way.
Demand written before the run: no negative eigenvalue of N in the plane normal to k, for any shear strength X = S/(e^(1/3)k^(2/3)), direction and R, beyond the scatter of two samples.
First run (not used): only today's waves were kept above 0.2 k; waves that were smaller in the past entered with a huge energy and spoiled the samples.  Now the earlier waves p0, q0 are held to the
same limit, steps are finer, and the solenoidal check is relative to the size of the response.  The demand is unchanged.
Limit, seen after the run: N takes the three-wave memory as settled at every instant; a miss kills that version, not the one followed in time (DERIV_LRA_T.md 9.21).
Checks: X = 0 gives equal eigenvalues; G keeps every wave solenoidal."""
import os
from multiprocessing import Pool

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

c = 0.4918 * np.sqrt(0.75 * 1.722)
low = 0.2
DIRS = {"flow": (1, 0, 0), "gradient": (0, 1, 0), "span": (0, 0, 1), "45 up": (1, 1, 0), "45 down": (1, -1, 0), "flow-span": (1, 0, 1), "all": (1, 1, 1)}


def proj(k):
    return np.eye(3) - k[:, :, None] * k[:, None, :] / (k ** 2).sum(1)[:, None, None]


def vertex(k):
    P = proj(k)
    return P[:, :, :, None] * k[:, None, None, :] + P[:, :, None, :] * k[:, None, :, None]


def lin(k, S, W):
    """L of du/dt = L u for a wave k: stretching, turning, pressure"""
    F = np.array([[0, 2 * W - S, 0], [-2 * W, 0, 0], [0, 0, 0]], float)
    kk = (k ** 2).sum(1)[:, None, None]
    L = F - k[:, :, None] * (k @ F)[:, None, :] / kk
    L[:, :, 1] += S * k * k[:, :1] / kk[:, 0]
    return L


def job(a):
    # memory after 3.5 units: exp(-3.5 m) < 0.01, m >= c (1 + 2 x 0.5^(2/3)) at the start
    name, X, R, seed, n, dt = a
    S, W = X, -R * X / 2
    rng = np.random.default_rng(seed)
    k = np.array(DIRS[name], float)
    k /= np.linalg.norm(k)
    r = np.exp(rng.uniform(np.log(low), np.log(8), n))
    d = rng.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    p = r[:, None] * d
    ok = np.linalg.norm(k - p, axis=1) > low
    p, r = p[ok], r[ok]
    legs = [np.tile(k, (len(p), 1)), p, k - p]
    G = [proj(v) for v in legs]
    now = vertex(legs[0])
    M, N = np.zeros(len(p)), np.zeros((3, 3))
    steps = int(round(3.5 / dt))
    back = lambda v, t: v + np.outer(S * t * v[:, 0], [0, 1.0, 0])
    size = lambda t: c * sum((back(v, t) ** 2).sum(1) ** (1 / 3) for v in legs)
    div = 0
    for i in range(steps + 1):
        t = i * dt
        old = [back(v, t) for v in legs]
        A = [g @ (proj(o) * (np.maximum((o ** 2).sum(1), low ** 2) ** (-11 / 6) * ((o ** 2).sum(1) > low ** 2))[:, None, None]) for g, o in zip(G[1:], old[1:])]
        w = r ** 3 * np.exp(-M) * dt * (0.5 if i == 0 else 1)
        T = np.einsum("nijm,njb->nibm", now, A[0])
        T = np.einsum("nibm,nmd->nibd", T, A[1])
        T = np.einsum("nibd,nlbd->nil", T, vertex(old[0]))
        N += np.einsum("n,nil,njl->ij", w, T, G[0])
        div = max(div, (np.abs(np.einsum("ni,nij->nj", legs[1], G[1])).max(1) / (r * (np.abs(G[1]).max((1, 2)) + 1))).max())
        # response from t + dt earlier to now: dG/dt = G L(wave at t)
        for j, v in enumerate(legs):
            K = lambda s, g: g @ lin(back(v, s), S, W)
            k1 = K(t, G[j])
            k2 = K(t + dt / 2, G[j] + dt / 2 * k1)
            k3 = K(t + dt / 2, G[j] + dt / 2 * k2)
            G[j] = G[j] + dt / 6 * (k1 + 2 * k2 + 2 * k3 + K(t + dt, G[j] + dt * k3))
        M = M + dt * (size(t) + 4 * size(t + dt / 2) + size(t + dt)) / 6
    N = N + N.T
    e = np.linalg.svd(np.eye(3) - np.outer(k, k))[0][:, :2]
    v = np.linalg.eigvalsh(e.T @ N @ e)
    return v[0] / v[1], v[1], div


if __name__ == "__main__":
    XS = (0, 1, 3, 6, 10)
    cases = [(X, R) for X in XS for R in ((0,) if X == 0 else (0, -0.5))]
    jobs = [(d, X, R, s, 1600, 0.05 if X < 3 else 0.1 / X) for X, R in cases for d in DIRS for s in (0, 1)]
    with Pool(4) as pool:
        r = np.array(pool.map(job, jobs, chunksize=1)).reshape(len(cases), len(DIRS), 2, 3)
    print("smallest over largest eigenvalue of what an empty wave receives, mean of two samples (half their difference)")
    print("                 " + " ".join("%15s" % d for d in DIRS))
    for (X, R), row in zip(cases, r[..., 0]):
        print("X %4g  R %5.1f   " % (X, R) + " ".join("%7.3f (%.3f)" % (v.mean(), abs(v[0] - v[1]) / 2) for v in row))
    print("waves stay solenoidal to 1e-3:", bool(r[..., 2].max() < 1e-3))
    m, h = r[..., 0].mean(2), np.abs(np.diff(r[..., 0], axis=2))[..., 0] / 2
    print("demand:", "holds in every case" if (m > -3 * h).all() else "FAILS in %d of %d cases, worst %.3f" % ((m <= -3 * h).sum(), m.size, m.min()))
