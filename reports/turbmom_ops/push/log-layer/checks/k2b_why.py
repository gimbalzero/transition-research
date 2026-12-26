"""Why do the plain rounds leave r* of K2b?  Largest growth rates of small deviations from r* under dR/dt = right side of E1 + Q, memory afresh each time (Arnoldi, finite differences), on the rough net.
Positive: r* itself is unstable with a push that doesn't answer to R; then any method that follows time must leave it.  usage: k2b_why.py nkrylov"""
import os
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path[:0] = [__file__.rsplit("/reports/", 1)[0] + "/src", __file__.rsplit("/", 1)[0]]
from k7 import state  # noqa: E402
from turbmom.loglayer import Ages, Exchange, Heights, Memory, Pairs, herm  # noqa: E402
from turbmom.loglayer_rounds import Lyapunov, Rounds  # noqa: E402

n = int(sys.argv[1])
h = Heights(0.03, 20, 0.24, 1.2)
P = Pairs(h, 3, dp=0.14, far=0.2, plow=h.yr[0])
X = Exchange(P, Ages(0.03, 0.35, 8), Ages(0.05, 0.35, 8 / 0.03), 0.09, 3, workers=2)
M = Memory(X, 0.05, False, 1e-6, 2)
r = state(h, P.tin, 1.0)
go = Rounds(X, M, htol=1e-5, hmost=25)
t0 = time.time()
ev = go.evaluate(r)
print(f"h off {go.gap:.1e}  [{time.time()-t0:.0f} s]", flush=True)
f0, h0 = go.change(r, ev)[0], M.h.copy()
rough = np.linalg.norm(r)
go.htol, go.hmost = 1e-5, 6


def renewed(v, frozen):
    """one plain round with endless dt, linearised: v -> d(new R).  frozen: memory, gain and loss held but for the change of R in the partners' averages"""
    eps = 2e-3 * rough
    M.h = h0.copy()
    e = go.evaluate(r + eps * v)
    d = (go.change(r + eps * v, e)[0] - f0) / eps                        # J v
    if frozen:
        return d
    keep, go.Q = go.Q, None
    gain, S, GH, G = ev
    x = go.renew(0 * r, (-herm(d) / 2, S, GH, G), 1e12)                  # solves  held(x) = d
    go.Q = keep
    return v - x


def arnoldi(f, m, name):
    rng = np.random.default_rng(1)
    z = rng.standard_normal(r.shape) + 1j * rng.standard_normal(r.shape)
    s = np.array([np.linalg.cholesky(a + 1e-9 * np.trace(a).real * np.eye(len(a))) for a in r])
    v = s @ (z + herm(z)) @ herm(s)                                      # shaped as r is
    V, H = [v / np.linalg.norm(v)], np.zeros((m + 1, m))
    for j in range(m):
        w = f(V[j])
        for _ in range(2):
            for i, u in enumerate(V):
                c = np.vdot(u, w).real
                H[i, j] += c
                w = w - c * u
        H[j + 1, j] = np.linalg.norm(w)
        V.append(w / H[j + 1, j])
        e = np.linalg.eigvals(H[:j + 1, :j + 1])
        e = e[np.argsort(-abs(e))][:4]
        print(f"{name} {j+1}: " + " ".join(f"{a:.3f}" for a in e) + f"  [{time.time()-t0:.0f} s]", flush=True)


arnoldi(lambda v: renewed(v, False), n, "factor of a deviation per plain round, dt endless:")
