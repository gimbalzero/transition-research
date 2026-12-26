"""Which motions of R turn negative in one renewal, and through which term?  A renewal from T3's state with a positive push (10 times T1's), rough net.  Variants: cut on or off, memory of the loss's own equation.
usage: negative.py [cap]"""
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path[:0] = [__file__.rsplit("/reports/", 1)[0] + "/src", __file__.rsplit("/", 1)[0]]
from k7 import state  # noqa: E402
from turbmom.loglayer import Ages, Exchange, Heights, Memory, Pairs, herm  # noqa: E402
from turbmom.loglayer_rounds import Rounds  # noqa: E402

np.set_printoptions(precision=3, suppress=True, linewidth=180)
h = Heights(0.03, 20, 0.24, 1.2)
P = Pairs(h, 3, dp=0.14, far=0.2, plow=h.yr[0])
y = h.yf
amp = y * np.exp(-y)
T = np.exp(-(y[:, None] - y) ** 2 / 2) * amp[:, None] * amp
T = sum(herm(h.u[c]) @ ((h.w[:, None] * T * h.w) @ h.u[c]) for c in range(3))
r = state(h, P.tin, 1.0)
keep = None
CAP = "cap" in sys.argv
for cut in (0.09,) if CAP else (0.09, None):
    X = Exchange(P, Ages(0.03, 0.35, 8), Ages(0.05, 0.35, 8 / 0.03), cut, 3, workers=1)
    M = Memory(X, 0.05, CAP, 1e-6, 2)
    if keep is not None:
        M.h = keep
    go = Rounds(X, M, htol=2e-2, hmost=6)
    go.Q = np.broadcast_to(10 * (T + herm(T)) / 2, r.shape)
    ev = go.evaluate(r)
    keep = M.h
    print(f"cap {CAP}, taken {M.share[-1].max():.3f}, cut {cut}, h off {go.gap:.1e}", flush=True)
    for dt in (0.01, 0.1, 1.0, 1e6):
        n = go.renew(r, ev, dt)
        for t in range(len(r)):
            e, v = np.linalg.eigh(n[t])
            v = v[:, 0]
            f = lambda Z: (v.conj() @ (Z + herm(Z)) @ v).real
            u = np.einsum("cyn,n->cy", h.u, v)
            d = (abs(u) ** 2 * h.w).sum(0)
            gain = f(ev[0][t])
            loss = f(go.loss(ev[1], ev[2], n[t], t))
            lin = f(M.L[t] @ n[t])
            print(f"dt {dt:7g} direction {P.tin[t]:.2f}: lowest/largest {e[0]/e[-1]:+.1e}; that motion: height {np.exp((d*np.log(y)).sum()):.3f}, parts along, up, across {(abs(u)**2*h.w).sum(1)}; "
                  f"gain {gain:+.3f} loss {loss:+.3f} of which on itself {f(go.loss(ev[1], ev[2], e[0]*np.outer(v, v.conj()), t)):+.3f} linear {lin:+.3f} push {f(go.Q[t]/2):+.3f} ; negative eigenvalues below -1e-3: {(e < -1e-3*e[-1]).sum()}", flush=True)
