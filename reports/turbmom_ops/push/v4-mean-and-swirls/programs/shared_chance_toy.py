"""Toy for shared_chance.md: a chaotic patch that makes its own chance (12 numbers of Lorenz 1996: exchange keeps energy; NOT a flow).
1. Twins started alike, one under +a, one under -a, left alone. 2. Twins as a scheme would restart them: the second is a copy of one settled under +a.
rho = agreement of the chance parts of the two pushes. answer = half their mean difference; common = half their mean sum. python shared_chance_toy.py"""
import numpy as np
K = 12; pat = np.cos(2*np.pi*np.arange(K)/K); rng = np.random.default_rng(5); n = 5000
rhs = lambda u, a: (np.roll(u, -1, 1) - np.roll(u, 2, 1))*np.roll(u, 1, 1) - u + 8. + a*pat
def step(u, a, h=.01): k1 = rhs(u, a); k2 = rhs(u + h/2*k1, a); k3 = rhs(u + h/2*k2, a); k4 = rhs(u + h*k3, a); return u + h/6*(k1 + 2*k2 + 2*k3 + k4)
push = lambda u: 2*(u*np.roll(u, 1, 1)*pat).mean(1)             # a product of small ones on the same pattern
base = 8 + rng.normal(size=(n, K))
for _ in range(1000): base = step(base, 0.)
for a in (.2, .8):
    p, m = base.copy(), base.copy(); S = []
    for i in range(1800):
        p = step(p, a); m = step(m, -a)
        if i >= 800 and i % 50 == 0: x, y = push(p), push(m); S.append((np.corrcoef(x, y)[0, 1], (x-y).mean()/2))
    S = np.array(S); print("a = %.1f, left alone: rho %.3f, answer %.3f +- %.3f" % (a, S[:, 0].mean(), S[:, 1].mean(), S[:, 1].std()/len(S)**.5)); m = p.copy(); print("   restarted:   time   rho    answer   common  (each +- %.3f at most)" % (push(p).std()/n**.5))
    for i in range(301):
        if i in (0, 25, 50, 100, 150, 200, 300): x, y = push(p), push(m); print("              %6.2f  %.3f  %+.3f   %+.3f" % (i/100, np.corrcoef(x, y)[0, 1], (x-y).mean()/2, (x+y).mean()/2))
        p = step(p, a); m = step(m, -a)
