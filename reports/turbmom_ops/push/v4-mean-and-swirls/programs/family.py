"""Exchange between waves with each trio (k,p,q) along x weighted by g = 1 + (c-1) 2 min/max of |kx|,|px|,|qx|.  Periodic box, random field.
Sums are divided by the sum of magnitudes over kx.  c = 1 is the flow."""
import numpy as np
from copies import Box
N = 24; s = Box(N, 0., 0.); K = (N-1)//3; rng = np.random.default_rng(3); kx = s.k[0]
def comps(u): return {n: s.phys(np.where(kx == n, u, 0) + 0) for n in range(-K, K+1)}
def full(u):                                                     # both halves, so that single kx parts are complex fields in space
    x = 2*np.pi*np.arange(N)/N; v = s.phys(u); vh = np.fft.fft(v, axis=-3)/N
    return {n: vh[:, n] for n in range(-K, K+1)}                 # u_n(y,z), n along x
def g(k, p, q, c): m = sorted(map(abs, (k, p, q))); return 1 + (c-1)*2*m[0]/m[2]
def N_of(u, c, exclude_mean=True):
    h = full(u); T = np.zeros((6, N, N, N), complex); from copies import PAIRS
    e = np.exp(1j*np.outer(np.arange(-K, K+1), 2*np.pi*np.arange(N)/N))
    for k in range(-K, K+1):
        if k == 0: continue
        for p in range(-K, K+1):
            q = k - p
            if p == 0 or q == 0 or abs(q) > K: continue
            for n, (i, j) in enumerate(PAIRS): T[n] += g(k, p, q, c)*(h[p][i]*h[q][j])[None]*e[k+K][:, None, None]
    return s.div(T.real)
curl = lambda u: 1j*np.stack([s.k[1]*u[2]-s.k[2]*u[1], s.k[2]*u[0]-s.k[0]*u[2], s.k[0]*u[1]-s.k[1]*u[0]])
def per(a, b): return np.array([(s.w*(a*b.conj()).real)[:, abs(kx) == n].sum() if False else ((s.w*(a*b.conj()).real)*(abs(kx) == n)).sum() for n in range(1, K+1)])
u = s.random(rng, 1, 1.)[0]; u = u*(kx != 0)
p = s.phys(u); TT = np.stack([p[0]*p[0], p[1]*p[1], p[2]*p[2], p[0]*p[1], p[0]*p[2], p[1]*p[2]]); direct = s.div(TT)*(kx != 0)
print("c = 1 equals the flow's own exchange: %.1e" % (abs(N_of(u, 1.) - direct).max()/abs(direct).max()))
for c in (0., .5, 1., 2.):
    M = N_of(u, c); e, h = per(u, M), per(curl(u), M)
    print("c %.1f  energy %.1e  helicity %.1e  part even along x %.1e  size of the change from c = 1: %.2f  payments by |kx|: %s" % (c, e.sum()/abs(e).sum(), h.sum()/abs(h).sum(), abs(M*(kx == 0)).max(), np.linalg.norm(M-direct)/np.linalg.norm(direct), np.round(e, 4)))
one = u*(abs(kx) == 2); M = N_of(one, 2.); print("one length alone: drives itself %.1e, twice itself %.1e" % (abs(M*(abs(kx) == 2)).max(), abs(M*(abs(kx) == 4)).max()))
