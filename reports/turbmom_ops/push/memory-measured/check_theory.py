"""Does the theory's sum give the exact answer at lag 0 for Gaussian fields put through the simulation's own operators? And the published damping?"""
import sys, time
import numpy as np
from box import Box
from theory import Theory, direct, OUT, SHELLS
N, nd = 96, int(sys.argv[1]) if len(sys.argv) > 1 else 12
b = Box(N, 0.02); th = Theory(N, 0.02); r = np.random.default_rng(3)
E = lambda k: k**-1.0 * np.exp(-0.05 * k)
U = np.where(th.k > 0, E(np.maximum(th.k, 1)) / np.maximum(th.k, 1)**2, 0)
U = U / N**3                       # exact expectation: white noise has variance 1/N^3 per wave and component, two components, half for energy
us = [b.random(r, E) for _ in range(nd)]
a = time.time(); g, l = th.tables(U, np.ones((th.K2 + 1, 2))); print("tables, 2 lags: %.0f s" % (time.time() - a))
tot = sum((g[K] + 2 * l[K]).sum() for K in range(7)); print("energy over all shells: %.1e of the turnover (limit 1e-6)" % (abs(tot) / np.abs(g).sum()))
for cl in "LMES":
    zs = [b.signs(r) for _ in us]; x = np.array([b.reading(cl, z * u, z * b.signed(cl, u, z)) for u, z in zip(us, zs)]); t = direct(cl, g, l)[OUT[cl], 0]
    print("class %s: simulation operators / theory at lag 0 = %.3f +- %.3f" % (cl, x.mean() / t, x.std(ddof=1) / nd**.5 / t))
# damping: lattice sum over the waves of |p| in p-1..p+1 against the published integral k p J(p/k), taken at the same lengths p
# (a first version integrated over a smooth shell of p instead and missed its 3% by lattice grain: -3.8% at p = 6)
m, w = np.polynomial.legendre.leggauss(200); q = np.arange(-32, 33); q = (q[:, None, None]**2 + q[None, :, None]**2 + q[None, None]**2).ravel(); cnt = np.bincount(q[q <= th.K2], minlength=th.K2 + 1)
J = lambda x: x / 2 * (w * (1 - m * m)**2 / (1 + x * x - 2 * x * m)).sum(); e = []
for p in (6, 12, 20, 28):
    s = [x for x in range((p - 1)**2, (p + 1)**2) if x <= th.K2 and cnt[x]]; e.append(th.M[400, s].sum() / sum(cnt[x] * 20 * x**.5 * J(x**.5 / 20) for x in s) - 1)
print("damping, lattice / published integral - 1 at k = 20:", " ".join("%+.1e" % v for v in e), "(limit 1e-3)", "pass" if max(map(abs, e)) < 1e-3 else "FAIL")
