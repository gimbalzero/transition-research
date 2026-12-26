"""The theory's own settled state in the same box under the same stirring (power 1, white in time, on |k| <= 2.5).  python own_state.py N nu T out.npz [U-start.npy]"""
import sys, time
import numpy as np
from theory import Theory, P
N, nu, T, out = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
th = Theory(N, nu); K2 = th.K2; K = int(th.k[-1]); r = np.arange(-K, K + 1); q = (r[:, None, None]**2 + r[None, :, None]**2 + r[None, None]**2).ravel()
cnt = np.bincount(q[q <= K2], minlength=K2 + 1).astype(float); cnt[0] = 0; has = cnt > 0; k2 = np.arange(K2 + 1); F = np.where((k2 <= 6) & has, 1 / cnt[1:7].sum(), 0)
U = np.load(sys.argv[5]) if len(sys.argv) > 5 else np.where(has, .15 * np.maximum(k2, 2.)**(-11 / 6) * np.exp(-5 * np.sqrt(k2) * nu**.75), 0)
t = np.linspace(0, T, 97)
for it in range(60):
    G = th.memory(U, t); g = np.ascontiguousarray(G[:, ::4], np.float32); w = np.full(25, t[4], np.float32); w[0] = w[-1] = t[4] / 2
    a, b = np.zeros(K2 + 1), np.zeros(K2 + 1); th.lib.transfer(K2, 25, 2, P(U), P(g), P(w), P(a), P(b))
    new = np.where(has, (a + F) / np.maximum(2 * nu * k2 + b, 1e-9), 0); off = np.abs(np.log(new[has] / U[has])).max(); U = np.where(has, np.sqrt(np.maximum(new, 1e-300) * np.maximum(U, 1e-300)), 0)
    if off < 3e-3: break
np.savez(out, U=U, G=G[:, ::4], t=t[::4]); print("rounds %d, last change %.1e, dissipation/stirring %.4f" % (it + 1, off, (2 * nu * k2 * cnt * U).sum()))
