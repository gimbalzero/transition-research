"""Does r* of K2b (T3's state, kept up by its made-up push) repel, and is it the round or the equation?  Arnoldi on the round map about r* for a finite step dt, memory (h, G, cap) afresh for every state.
A factor f of the map with step dt belongs to a rate: for small dt f = 1 + dt * rate of  dR/dt = right side of E1 + Q  with the memory taken from the present R (NOT form 1c's motion in real time, whose memory is history).
So: |f| > 1 at a small dt: that equation itself repels.  |f| > 1 only at large dt: the round does.  Deviations are one-sided differences of size eps |r*|, shaped like r*, so that averages stay possible at the start.
usage: k2b_growth.py cap(0|1) dt steps eps"""
import os
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path[:0] = [__file__.rsplit("/reports/", 1)[0] + "/src", __file__.rsplit("/", 1)[0]]
from k7 import state  # noqa: E402
from turbmom.loglayer import Ages, Exchange, Heights, Memory, Pairs, herm  # noqa: E402
from turbmom.loglayer_rounds import Rounds  # noqa: E402

cap, dts, m, eps = sys.argv[1] == "1", [float(a) for a in sys.argv[2].split(",")], int(sys.argv[3]), float(sys.argv[4])
t0 = time.time()
h = Heights(0.03, 20, 0.24, 1.2)
P = Pairs(h, 3, dp=0.14, far=0.2, plow=h.yr[0])
X = Exchange(P, Ages(0.03, 0.35, 8), Ages(0.05, 0.35, 8 / 0.03), 0.09, 3, workers=1)
M = Memory(X, 0.05, cap, 1e-6, 2)
r = state(h, P.tin, 1.0)
go = Rounds(X, M, htol=1e-5, hmost=20)
ev = go.evaluate(r)
go.Q = -go.change(r, ev)[0]
h0, size = M.h.copy(), np.linalg.norm(r)
print(f"cap {cap}, eps {eps}, h off {go.gap:.1e}  [{time.time()-t0:.0f} s]", flush=True)
go.htol, go.hmost = 1e-5, 4
s = np.array([np.linalg.cholesky(a + 1e-9 * np.trace(a).real * np.eye(len(a))) for a in r])
rng = np.random.default_rng(1)
z = rng.standard_normal(r.shape) + 1j * rng.standard_normal(r.shape)
v = s @ (z @ herm(z) / z.shape[-1]) @ herm(s)                            # a possible average itself
for dt in dts:
    V, H = [v / np.linalg.norm(v)], np.zeros((m + 1, m))
    for j in range(m):
        M.h = h0.copy()
        R = r + eps * size * V[j]
        w = (go.renew(R, go.evaluate(R), dt) - r) / (eps * size)
        first = np.linalg.norm(w)
        for _ in range(2):
            for i, u in enumerate(V):
                c = np.vdot(u, w).real
                H[i, j] += c
                w = w - c * u
        H[j + 1, j] = np.linalg.norm(w)
        V.append(w / H[j + 1, j])
        e, y = np.linalg.eig(H[:j + 1, :j + 1])
        o = np.argsort(-abs(e))[:4]
        print(f"dt {dt}: step {j+1}: factors " + " ".join(f"{a:.4f}" for a in e[o]) + "; not yet known by " + " ".join(f"{H[j+1,j]*abs(y[-1,q]):.1e}" for q in o)
              + "; rates (f-1)/dt " + " ".join(f"{(a.real-1)/dt:+.2f}" for a in e[o]) + f"; size of the image {first:.3f}  [{time.time()-t0:.0f} s]", flush=True)
