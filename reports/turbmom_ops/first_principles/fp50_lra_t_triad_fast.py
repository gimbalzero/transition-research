"""fp50: the vectorised triad (lra_t.transfer.triad_fast) equals the loop reference (triad) to rounding, on random
complex tables at n = 12 and n = 20, and its cost. Module 3 bookkeeping test; no physics claim."""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lra_t.grid import HalfLine
from lra_t.transfer import triad, triad_fast, triad_ops, dmats

rng = np.random.default_rng(50)
def rc(*s):
    return rng.standard_normal(s) + 1j * rng.standard_normal(s)
for n in (12, 20):
    g = HalfLine(n); L = 3; N = 3 * n
    k, p = (1.0, 0.3), (0.4, -0.7); q = (k[0] - p[0], k[1] - p[1])
    args = (n, dmats(g.D, k), rc(N, N), rc(L, N, N), rc(L, N, N), dmats(g.D, p), rc(L, N, N),
            dmats(g.D, q), rc(N, N), rc(L, N, N), rc(L, N, N), np.array([0.3, 0.5, 0.2]))
    t0 = time.time(); a = triad(*args); t1 = time.time(); b = triad_fast(*args); t2 = time.time()
    en = np.abs(a[0] - b[0]).max() / np.abs(a[0]).max(); ed = np.abs(a[1] - b[1]).max() / np.abs(a[1]).max()
    print(f"n={n}: rel diff noise {en:.1e}  damp {ed:.1e}")
    assert en < 1e-12 and ed < 1e-12
    # operator form: damp = sum_t Gam_t Q_k(t)^dagger (the Q_k argument is not passed to triad_ops)
    nz, Gam = triad_ops(*(args[:4] + args[5:]))
    eo = max(np.abs(nz - a[0]).max() / np.abs(a[0]).max(),
             np.abs(sum(Gam[t] @ args[4][t].conj().T for t in range(L)) - a[1]).max() / np.abs(a[1]).max())
    print(f"n={n}: operator form (triad_ops) rel diff {eo:.1e}")
    assert eo < 1e-12
print("PASS: triad_fast == triad, triad_ops consistent")
