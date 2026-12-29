"""Mean over copies: U and M spread motions c_m in a periodic cube, force sin(y) along x.
dU = F(U) - sum_m div c_m c_m ;  dc_m = -(U.grad c_m + c_m.grad U) + nu lap c_m.   M = 0 is the full equations."""
import argparse, time, os
import numpy as np
PAIRS = [(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]; IDX = {(0,0):0,(1,1):1,(2,2):2,(0,1):3,(1,0):3,(0,2):4,(2,0):4,(1,2):5,(2,1):5}

class Box:
    def __init__(s, N, nu, force=1.0, xmean=False, cfl=1.4):
        s.N, s.nu, s.xmean, s.cfl = N, nu, xmean, cfl
        K = (N - 1)//3; k = np.r_[0.:K+1, -K:0.]; kz = np.arange(K + 1.)                  # only waves with |k_i| < N/3 are stored
        s.k = np.array(np.meshgrid(k, k, kz, indexing="ij")); s.k2 = (s.k**2).sum(0); s.ik2 = 1/np.where(s.k2 == 0, 1, s.k2)
        s.mask = s.k2 > 0; x = 2*np.pi*np.arange(N)/N
        s.E = np.exp(1j*np.outer(k, x)); s.Gy = s.E.conj()/N                               # wave -> place, place -> wave, along x and y
        c, q = np.cos(np.outer(kz, x)), np.sin(np.outer(kz, x)); w = np.where(kz == 0, 1., 2.)[:, None]
        s.Ez = np.stack([w*c, -w*q], 1).reshape(-1, N); s.Gz = np.stack([c, -q], 1).reshape(-1, N).T/N   # along z, real and imaginary parts beside each other
        s.w = np.where(kz == 0, 1., 2.)                      # weight of a half-stored wave
        s.F = np.zeros((3,) + s.k2.shape, complex)
        s.F[0,0,1,0] = -0.5j*force; s.F[0,0,-1,0] = 0.5j*force   # sin(y), coefficients (not scaled by N^3)
    def phys(s, a):                                          # transforms as matrix products, one direction at a time
        h, n, m = a.shape[:-3], len(s.E), s.N
        a = (s.E.T @ a.reshape(-1, n, n*a.shape[-1])).reshape(-1, n, a.shape[-1])
        a = np.ascontiguousarray(s.E.T @ a)
        return (a.view(float).reshape(-1, len(s.Ez)) @ s.Ez).reshape(h + (m, m, m))
    def spec(s, a):
        h, n, m = a.shape[:-3], len(s.E), s.N
        a = np.ascontiguousarray(a.reshape(-1, m) @ s.Gz).view(complex).reshape(-1, m, len(s.Ez)//2)
        a = (s.Gy @ a).reshape(-1, m, n*(len(s.Ez)//2))
        return (s.Gy @ a).reshape(h + (n, n, len(s.Ez)//2))
    def proj(s, a):
        d = (s.k*a).sum(-4)*s.ik2
        return (a - s.k*d[..., None, :, :, :])*s.mask
    def div(s, T):                                           # T: (...,6,N,N,N) in space -> -P div T
        t = s.spec(T)
        out = np.stack([sum(1j*s.k[j]*t[..., IDX[i,j], :, :, :] for j in range(3)) for i in range(3)], -4)
        return -s.proj(out)
    def rhs(s, X):                                           # X[0] = U, X[1:] = c_m
        v = s.phys(X); U, c = v[0], v[1:]
        T = np.empty((len(X), 6) + (s.N,)*3)
        for n, (i, j) in enumerate(PAIRS):
            T[0, n] = U[i]*U[j] + (c[:, i]*c[:, j]).sum(0)
            T[1:, n] = U[i]*c[:, j] + c[:, i]*U[j]
        if s.xmean:                                          # baseline: swirls on swirls dropped around the mean over x (M = 0)
            p = U - U.mean(1, keepdims=True)
            for n, (i, j) in enumerate(PAIRS): q = p[i]*p[j]; T[0, n] -= q - q.mean(0, keepdims=True)
        R = s.div(T); R[0] += s.F
        return R
    def step(s, X, dt):                                      # RK4, viscosity exact
        e = np.exp(-s.nu*s.k2*dt/2); e2 = e*e
        a = s.rhs(X); b = s.rhs(e*(X + dt/2*a)); c = s.rhs(e*X + dt/2*b); d = s.rhs(e2*X + dt*e*c)
        return e2*X + dt/6*(e2*a + 2*e*(b + c) + d)
    def advance(s, X, dt):                                   # dt cut into n equal steps: kmax*speed*step <= cfl (RK4's limit is 2.8)
        v = s.phys(X); speed = np.sqrt((v**2).sum(0)).sum(0).max()    # sum over components of sqrt(U_i^2 + sum c_i^2)
        n = max(1, int(np.ceil(dt*abs(s.k[0]*s.mask).max()*speed/s.cfl)))
        for _ in range(n): X = s.step(X, dt/n)
        return X
    def dot(s, a, b): return float((s.w*(a*b.conj()).real).sum())
    def gram(s, c):
        f = (c*np.sqrt(s.w)).reshape(len(c), -1); return (f @ f.conj().T).real
    def random(s, rng, n, energy):
        r = s.proj(s.spec(rng.standard_normal((n, 3) + (s.N,)*3)))*np.exp(-s.k2/8)
        for q in r: q *= np.sqrt(2*energy/s.dot(q, q))
        return r

def rotate(s, c):                                            # C is unchanged by a turn among the c_m; keeps them separate
    g, V = np.linalg.eigh(s.gram(c)); return np.tensordot(V[:, ::-1].T, c, 1), g[::-1]

def main():
    p = argparse.ArgumentParser(); a = p.add_argument
    a("--N", type=int, default=24); a("--nu", type=float, default=.08); a("--M", type=int, default=0); a("--seed", type=int, default=1)
    a("--T", type=float, default=300); a("--dt", type=float, default=.04); a("--spread", type=float, default=.5); a("--cfl", type=float, default=1.4); a("--xmean", action="store_true"); a("--out", required=True)
    o = p.parse_args(); s = Box(o.N, o.nu, xmean=o.xmean, cfl=o.cfl); rng = np.random.default_rng(o.seed)
    X = s.random(rng, 1 + o.M, 1.); X[0] *= 1.0; X[0] += s.F*2/abs(s.F).max()*.5
    if o.M: X[1:] *= np.sqrt(o.spread/o.M)
    t, n0, rows = 0., 0, []; ck = o.out + ".npz"
    if os.path.exists(ck): z = np.load(ck); X, t, n0, rows = z["X"], float(z["t"]), int(z["n"]), z["rows"].tolist()
    nstep = int(round(o.T/o.dt)); every = int(round(1/o.dt)); t0 = time.time(); log = open(o.out + ".log.txt", "a")
    print(vars(o), file=log, flush=True)
    for n in range(n0, nstep):
        X = s.advance(X, o.dt); t += o.dt
        if (n+1) % every == 0:
            mean = -2*X[0][0,0,1,0].imag; EU = s.dot(X[0], X[0])/2; live = 0; g = np.zeros(1)
            m = np.sqrt(2)*abs(X[0][:,0,1:(o.N-1)//3+1,0])          # plane average part of U, all modes in y
            Em = float((m**2).sum())                          # = sum over +-ky of |.|^2 /2 ... twice half
            if o.M: X[1:], g = rotate(s, X[1:]); live = int((g > 1e-6*g[0]).sum())
            rows.append([t, mean, EU, g.sum()/2, live, Em, 1 - g[0]/max(g.sum(), 1e-300), g.sum()**2/max((g**2).sum(), 1e-300)])   # share outside the largest motion; effective number
            if (n+1) % (every*10) == 0:
                q = " ".join("%.1e" % x for x in g[:10]/max(g.sum(), 1e-300)) if o.M else ""
                print("t %6.1f A %.4f EU %.4f EC %.3e live %d | %s | %.0f s" % (t, mean, EU, g.sum()/2, live, q, time.time()-t0), file=log, flush=True)
            if (n+1) % (every*50) == 0: np.savez(ck, X=X, t=t, n=n+1, rows=rows)
            if not np.isfinite(EU): raise SystemExit("BLEW UP")
    np.savez(ck, X=X, t=t, n=nstep, rows=rows); print("done", file=log)
if __name__ == "__main__": main()
