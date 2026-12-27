"""small.py: energy kept trio by trio; the theory's sum at lag 0 against the simulation's own operators on Gaussian fields (as check_theory.py). Lines, fixed before: 1e-6 (theory) and 1e-10 (double-precision operators) of the turnover; ratio 1 within 10% or 2 standard errors."""
import numpy as np
import small
from small import Small, direct, UP, LO, A
from theory import Theory
N, nd = 96, 24; b = Small(N, 0.02); th = Theory(N, 0.02); r = np.random.default_rng(7); E = lambda k: k**-1.0 * np.exp(-0.05 * k); U = np.where(th.k > 0, E(np.maximum(th.k, 1)) / np.maximum(th.k, 1)**2, 0) / N**3; us = [b.random(r, E) for _ in range(nd)]; g, l = th.tables(U, np.ones((th.K2 + 1, 2)))
d = Small(N, .02, np.float64); u = us[0].astype(complex); q = []
for c in "sT": n = d.nudge(c, u); q.append(abs(d.ip(u, n)) / np.sqrt(d.ip(u, u) * d.ip(n, n)))
print("energy handed out in sum by a nudge: %.1e %.1e" % tuple(q), "pass" if max(q) < 1e-10 else "FAIL")
for c in "sT":
    F = direct(c, g, l)[:, 0]; e = abs(F.sum()) / np.abs(F).sum(); z = [b.signs(r) for _ in us]; x = np.array([b.reading(c, s * v, s * b.signed(c, v, s)) for v, s in zip(us, z)]) / F[UP]; m, se = x.mean(), x.std(ddof=1) / nd**.5
    print("class %s: theory, sum over shells %.1e; simulation operators / theory at lag 0 = %.3f +- %.3f" % (c, e, m, se), "pass" if e < 1e-6 and abs(m - 1) <= max(.1, 2 * se) else "FAIL")
