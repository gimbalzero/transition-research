"""Toy for shared_chance.md: a chaotic patch that makes its own chance (12 numbers of Lorenz 1996: exchange keeps energy; NOT a flow).
Two copies start alike, one under +a, one under -a (a steady push on one pattern). How long do their pushes agree? python shared_chance_toy.py"""
import numpy as np
K = 12; pat = np.cos(2*np.pi*np.arange(K)/K); rng = np.random.default_rng(5)
rhs = lambda u, a: (np.roll(u, -1, 1) - np.roll(u, 2, 1))*np.roll(u, 1, 1) - u + 8. + a*pat
def step(u, a, h=.01): k1 = rhs(u, a); k2 = rhs(u + h/2*k1, a); k3 = rhs(u + h/2*k2, a); k4 = rhs(u + h*k3, a); return u + h/6*(k1 + 2*k2 + 2*k3 + k4)
push = lambda u: 2*(u*np.roll(u, 1, 1)*pat).mean(1)             # a product of small ones on the same pattern
u0 = 8 + rng.normal(size=(6000, K))
for _ in range(1500): u0 = step(u0, 0.)
print("time in units of the toy's own decay; rho = agreement of the chance parts; answer = half the mean difference of the two pushes, over its settled value")
for a in (.05, .2, .8):
    p, m = u0.copy(), u0.copy(); out = []
    for i in range(3001):
        if i in (0, 25, 50, 100, 200, 300, 500, 1000): x, y = push(p), push(m); out.append((i/100, np.corrcoef(x, y)[0, 1], (x - y).mean()/2, (x-y).std()/2/len(x)**.5))
        if i > 1000 and i % 100 == 0: x, y = push(p), push(m); out.append((99, np.corrcoef(x, y)[0, 1], (x - y).mean()/2, 0))
        p = step(p, a); m = step(m, -a)
    late = [o for o in out if o[0] == 99]; q = np.mean([o[2] for o in late]); print("a = %.2f: settled rho %.3f, settled answer %.4f +- %.4f" % (a, np.mean([o[1] for o in late]), q, np.std([o[2] for o in late])/len(late)**.5))
    print("   " + "  ".join("t=%.2f rho %.4f ans %.2f(%.2f)" % (o[0], o[1], o[2]/q, abs(o[3]/q)) for o in out if o[0] < 99))
