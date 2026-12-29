"""Two checks for shared_streaks.md, made-up numbers. python shared_checks.py
1. Undriven, no viscosity: energy settles evenly. What does a shared swirl X hold against a wave of a copy, for M copies?
   dX/dt = X with X (exact) + (1/M) sum_g X with w^g pushes;  dw^g/dt = L[X] w^g + (1/M) sum s w^a w^b.
2. Does a ride along x by D(y,z), different at each place, stay harmless when waves on waves carry signs?"""
import os; os.environ['OMP_NUM_THREADS'] = '1'
from multiprocessing import Pool
import numpy as np
def ride(D, X, w, C1, C2, C3, M, dt, n, skip):
    """C1: X X X trios; C2: X w w trios; C3: (i,a,j,b,l,g, c1,c2,c3) signed w w w trios on flat labels; coefficients of each trio add to zero"""
    nx, nw = X.size, w.size
    def f(y):
        x, v = y[:nx], y[nx:]; d = np.zeros_like(y)
        for (i, j, l, c), sh in ((C1, (0, 0, 0)), (C2, (0, 1, 1)), (C3, (1, 1, 1))):
            z = [(v if s else x)[q] for s, q in zip(sh, (i, j, l))]
            for r in range(3):
                p = z[(r+1) % 3]*z[(r+2) % 3]*c[r]
                if sh[r]: d[nx:] += np.bincount((i, j, l)[r], p, nw)
                else: d[:nx] += np.bincount((i, j, l)[r], p/M, nx)                # the average push; for C1 the coefficients below carry a factor M
        return d
    y = np.r_[X, w]; acc = np.zeros_like(y); e0 = (X**2).sum() + (w**2).sum()/M
    for k in range(n):
        a = f(y); b = f(y + dt/2*a); c = f(y + dt/2*b); d = f(y + dt*c); y = y + dt/6*(a + 2*b + 2*c + d)
        if k >= skip: acc += y**2
    return acc/(n - skip), e0, (y[:nx]**2).sum() + (y[nx:]**2).sum()/M
def trio(rng, m): c = rng.normal(size=(3, m)); return c - c.mean(0)
def settle(M, seed, nX=4, nW=8, T=4000, dt=.02):
    rng = np.random.default_rng(seed); pick = lambda n, m: np.array([rng.choice(n, 3, replace=False) for _ in range(m)]).T
    c1 = pick(nX, 4); C1 = (*c1, trio(rng, 4)*M)
    m = 30; a, b = np.array([rng.choice(nW, 2, replace=False) for _ in range(m)]).T; xi = rng.integers(0, nX, m); c = trio(rng, m)
    C2 = (np.tile(xi, M), np.concatenate([a + g*nW for g in range(M)]), np.concatenate([b + g*nW for g in range(M)]), np.tile(c, M))
    t = pick(nW, 12); c3 = trio(rng, 12); G = np.array(np.meshgrid(*[range(M)]*3)).reshape(3, -1); s = rng.choice([-1, 1], size=(12, G.shape[1]))
    C3 = (*[(t[r][:, None] + nW*G[r][None]).ravel() for r in range(3)], np.stack([(c3[r][:, None]*s/M).ravel() for r in range(3)]))
    X = rng.normal(size=nX); w = rng.normal(size=nW*M); X *= np.sqrt(nX/(X**2).sum()); w *= np.sqrt(nW*M/(w**2).sum())
    n = int(T/dt); v, e0, e1 = ride(None, X, w, C1, C2, C3, M, dt, n, n//10)
    x, y = v[:nX].mean(), v[nX:].mean(); return ("  M %d, draw %d: energy of a shared swirl %.3f, of a wave %.3f, ratio %.3f (1/M = %.3f); energy kept to %.0e" % (M, seed, x, y, x/y, 1/M, abs(e1/e0 - 1)))
def line(a): return settle(*a)
def rides():
    rng = np.random.default_rng(1); K = 3; n = 24; z = 2*np.pi*np.arange(n)/n; q = np.fft.fftfreq(n, 1/n).astype(int)
    kx = [k for k in range(-K, K+1) if k]; w = {k: rng.normal(size=n) + 1j*rng.normal(size=n) for k in kx if k > 0}; w.update({-k: w[k].conj() for k in list(w)})
    D = .7*np.sin(z) + .4*np.cos(2*z)
    tie = {}; tz = {}
    def sg(T, *l): key = min(tuple(sorted(l)), tuple(sorted(tuple(-x for x in t) if isinstance(t, tuple) else -t for t in l))); return T.setdefault(key, rng.choice([-1, 1]))
    def N(w, tied):
        o = {}
        for k in kx:
            o[k] = np.zeros(n, complex)
            for p in kx:
                r = k - p
                if r not in w: continue
                if tied: o[k] += sg(tie, -k, p, r)*w[p]*w[r]
                else:
                    P, R = np.fft.fft(w[p])/n, np.fft.fft(w[r])/n; F = np.zeros(n, complex)
                    for i in range(n):
                        for j in range(n): l = (q[i] + q[j] + n//2) % n - n//2; F[l % n] += sg(tz, (-k, -int(l)), (p, int(q[i])), (r, int(q[j])))*P[i]*R[j]
                    o[k] += np.fft.ifft(F)*n
        return o
    mv = lambda w: {k: v*np.exp(-1j*k*D) for k, v in w.items()}; nr = lambda a: np.sqrt(sum((abs(v)**2).sum() for v in a.values()))
    for name, t in (("sign by streamwise waves only", True), ("a sign for each trio of waves (kx, kz)", False)):
        a, b = N(mv(w), t), mv(N(w, t)); print("  %-40s |N(moved w) - moved N(w)| / |N| = %.1e" % (name, nr({k: a[k] - b[k] for k in kx})/nr(a)))
if __name__ != "__main__": raise SystemExit
print("1. settled energies, undriven"); print("\n".join(Pool(4).map(line, [(M, s) for M in (1, 2, 4) for s in (1, 2)], 1)), flush=True)
print("2. ride along x that differs across z"); rides()
