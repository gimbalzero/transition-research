"""fp47 (seconds): LRA-T module 3 test. The fast local triad transfer (lra_t/transfer.py) against the dense-vertex
form of fp40 on fp40's own two-wall Chebyshev grid and random two-time fields: noise and damping must agree to
round-off for every ordered triad (n = 17), and the summed energy rate must vanish spectrally in n (as fp40)."""
import numpy as np
from lra_t.transfer import triad, dmats

import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fp40_transfer_energy.py")).read()
pre, post = src.split("rng = np.random.default_rng(7)")
defs = pre + post.split("def run(")[0]
ns = {}
exec(compile(defs, "fp40_defs", "exec"), ns)
setup, basis_fields, projector, vertex = ns["setup"], ns["basis_fields"], ns["projector"], ns["vertex"]
modes, kv, NB = ns["modes"], ns["kv"], ns["NB"]


def check(n1, dense):
    rng = np.random.default_rng(3)
    D, y, w = setup(n1)
    n = n1 + 1
    W3 = np.tile(w, 3)
    F = {m: basis_fields(D, y, *kv[m]) for m in modes}
    P = {m: projector(D, *kv[m]) for m in modes}
    ntau = 3
    wt = rng.uniform(0.2, 1.0, ntau)
    Q, G = {}, {}
    for m in modes:
        if m in Q:
            continue
        mm = (-m[0], -m[1])
        r = lambda: rng.normal(size=(2 * NB, 2 * NB)) + 1j * rng.normal(size=(2 * NB, 2 * NB))
        Q[m] = np.array([F[m] @ r() @ F[m].conj().T for _ in range(ntau)])
        G[m] = np.array([F[m] @ r() @ F[m].conj().T * W3[None, :] for _ in range(ntau)])
        Q[mm], G[mm] = Q[m].conj(), G[m].conj()
    maxd, scale, total, mag = 0.0, 0.0, 0.0, 0.0
    for k in modes:
        Tk = np.zeros((3 * n, 3 * n), complex)
        for p in modes:
            q = (k[0] - p[0], k[1] - p[1])
            if q not in modes:
                continue
            nf, df = triad(n, dmats(D, kv[k]), P[k], G[k], Q[k], dmats(D, kv[p]), Q[p],
                           dmats(D, kv[q]), P[q], G[q], Q[q], wt)
            if dense:
                mp = (-p[0], -p[1])
                Vk = vertex(D, P[k], kv[p], kv[q]); Vq = vertex(D, P[q], kv[mp], kv[k])
                nd = sum(2 * wt[t] * np.einsum("iab,ac,bd,jcd,lj->il", Vk, Q[p][t], Q[q][t], Vk.conj(),
                                                G[k][t].conj(), optimize=True) for t in range(ntau))
                dd = sum(4 * wt[t] * np.einsum("iab,ax,bj,jxy,ly->il", Vk, Q[p][t], G[q][t], Vq,
                                                Q[k][t].conj(), optimize=True) for t in range(ntau))
                maxd = max(maxd, np.abs(nf - nd).max(), np.abs(df - dd).max())
                scale = max(scale, np.abs(nd).max(), np.abs(dd).max())
            Tk += nf + df
        total += np.real(np.sum(W3 * np.diag(Tk + Tk.conj().T)))
        mag += np.sum(W3 * np.abs(np.diag(Tk)))
    return (maxd / scale if dense else None), total / mag


print("fp47: fast local triad transfer vs dense fp40 vertex, 8 modes, two walls")
r, e = check(16, True)
print(f"   n = 17: max |fast - dense| / scale over all ordered triads = {r:.1e};  energy rate / scale = {e:.1e}")
for n1 in (24, 32):
    _, e = check(n1, False)
    print(f"   n = {n1 + 1}: energy rate / scale (fast form) = {e:.1e}")
