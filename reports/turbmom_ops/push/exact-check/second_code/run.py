import numpy as np, sys, time, argparse, pickle
from scipy.linalg import expm
from core import *

def run(N, reading, d0, Tend, Mon, out, amp=AMP, A_range=False, verbose=False):
    c = Case(N, reading, amp=amp)
    n = c.n
    grid = [0.0]; 
    while grid[-1] < Tend-1e-9:
        t = grid[-1]
        d = d0 if t < 0.6-1e-9 else (2*d0 if t < 1.5-1e-9 else 4*d0)
        grid.append(round(t+d, 10))
    X = [np.eye(n, 8, dtype=complex) for k in WAVES]
    Q = [np.zeros((n, n), complex) for k in WAVES]
    G = [np.eye(8, dtype=complex) for k in WAVES]
    L8 = [c.L[i][:8, :8] for i in range(8)]
    yg, wg = np.polynomial.legendre.leggauss(48)
    ys = np.concatenate([[-0.9, -0.7, -0.5, -0.3, -0.1], yg])
    ev = [free_fields(k, ys, N) @ c.fT[i] for i, k in enumerate(WAVES)]
    er = [fields(k, ys, N, N)[0] @ c.T[i][:, :8] for i, k in enumerate(WAVES)]
    nf = c.fv[0].shape[-1]
    P8 = [np.einsum('iya,y,iyl->al', c.val[i][..., :8].conj(), c.w, c.fv[i]) for i in range(8)]
    Yo = [np.zeros((nf, 8), complex) for k in WAVES]
    Y = [np.zeros((n, 8), complex) for k in WAVES]
    res = dict(grid=grid, snap={}, hist=[], M={}, h11={}, cert=[0, 0, 0, -1])
    def summar(Y, Yo):
        T = np.array([2*np.trace(y[:8]).real for y in Y])
        T2 = np.array([2*np.trace(P8[i]@Yo[i]).real for i in range(8)])
        res['consist'] = max(res.get('consist', 0), np.abs(T-T2).max())
        B = 0
        for i in range(8):
            e = ev[i]; f = er[i]
            B = B + np.einsum('lc,yl,yc->y', Yo[i], e[0], f[1].conj()) + np.einsum('lc,yl,yc->y', Yo[i], e[1], f[0].conj()).conj()
        return T, B
    Iold = c.exchange(G)
    Ioo = c.exchange(G, free=True)
    marks = [0.1, 0.3, 1.0]
    nextsnap = [1, 1.5, 2, 3, 4, 5, 6, 8, 10, 12, 16]
    t0 = time.time()
    for it in range(1, len(grid)):
        t = grid[it]; d = t-grid[it-1]
        Zn = [X[i]@c.W[i]@X[i].conj().T for i in range(8)]
        Hm = c.h([Q[i]+d/2*Zn[i] for i in range(8)])
        for i in range(8):
            V = c.V[i]; A = V+Hm[i]
            if A_range:
                A = np.zeros_like(A); A[:8, :8] = (c.V[i]+Hm[i])[:8, :8]
            e, v = np.linalg.eigh(herm(A))
            E = (v*np.exp(-d/4*e))@v.conj().T
            Xm = E@X[i]; X1 = E@Xm
            Zm = Xm@c.W[i]@Xm.conj().T; Z1 = X1@c.W[i]@X1.conj().T
            Q[i] = herm(Q[i]+d/6*(Zn[i]+4*Zm+Z1))
            X[i] = X1
        mcur = []
        for i in range(8):
            G1 = expm(d*(L8[i]-Hm[i][:8, :8]))@G[i]
            if Mon:
                S = herm(G1@c.W[i]@G1.conj().T)
                M, Lam = solveM(S, c.W[i])
                a, b, lo, hi = certificate(M, S, c.W[i])
                r = res['cert']; res['cert'] = [min(r[0], a), max(r[1], abs(b)), lo if r[2] == 0 else min(r[2], lo), max(r[3], hi)]
                G1 = M@G1
                mcur.append((np.linalg.eigvalsh(herm(M)), np.linalg.eigvalsh(herm(Lam)), d))
            G[i] = G1
        Inew = c.exchange(G)
        Y = [Y[i]+d/2*(Iold[i]+Inew[i]) for i in range(8)]
        Iold = Inew
        Ion = c.exchange(G, free=True)
        Yo = [Yo[i]+d/2*(Ioo[i]+Ion[i]) for i in range(8)]
        Ioo = Ion
        for m in marks:
            if abs(t-m) < 1e-9:
                res['M'][m] = mcur
                H = c.h(Q)
                res['h11'][m] = [np.trace(H[W8[w]][:8, :8]).real for w in [(1, 1)]][0]
        gn = max(np.linalg.norm(g, 2) for g in G); In = max(np.linalg.norm(x) for x in Inew)
        res['hist'].append((t, gn, In, max(np.trace(q[:8, :8]).real for q in Q), sum(2*np.trace(y[:8]).real for y in Inew)))
        if any(abs(t-s) < 1e-9 for s in nextsnap) or it == len(grid)-1:
            T, Ba = summar(Y, Yo)
            B = Ba[:5]; Bg = Ba[5:]
            ww = (1-yg**2)**2
            mom = np.array([np.sum(wg*f*Bg) for f in (yg*ww, yg**3*ww, yg, yg**3)]).real  # weighted m1,m3; plain m1,m3
            res['snap'][t] = (T, B)
            res['mom'] = mom
            res.setdefault('momt', {})[t] = mom
            res['odd'] = max(np.abs(Bg+Bg[::-1]).max(), 0); res['Bmax'] = np.abs(Bg).max(); res['Bfine'] = (yg, Bg.real)
            if verbose:
                print('t=%g G=%.2e I=%.2e T10,01,11=%s sum=%.1e B=%s [%.0fs]' % (t, gn, In,
                      np.round([T[W8[w]] for w in [(1, 0), (0, 1), (1, 1)]], 5), T.sum(), np.round(B.real, 5), time.time()-t0), flush=True)
        if it % 25 == 0:
            pickle.dump(res, open(out, 'wb'))
            if verbose: print('  .. t=%g G=%.2e I=%.2e [%.0fs]' % (t, gn, In, time.time()-t0), flush=True)
    res['time'] = time.time()-t0
    pickle.dump(res, open(out, 'wb'))
    return res

if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('N', type=int); a.add_argument('reading'); a.add_argument('d0', type=float); a.add_argument('Tend', type=float); a.add_argument('M', type=int)
    a.add_argument('--arange', action='store_true')
    o = a.parse_args()
    tag = 'N%d_%s_d%g_T%g_M%d%s' % (o.N, o.reading, o.d0, o.Tend, o.M, '_arange' if o.arange else '')
    r = run(o.N, o.reading, o.d0, o.Tend, o.M, tag+'.pkl', A_range=o.arange, verbose=True)
    print('h11', r['h11'], 'cert', r['cert'], 'time', r['time'])
    for m, v in r['M'].items():
        if v:
            print('M at', m, 'n(1-lam>1e-4):', [int((e < 1-1e-4).sum()) for e, _, _ in v])
            print('   1-lam/d', [list(np.round(((1-e)/d)[:], 4)) for e, _, d in v][:3])
            print('   Lambda eig', [list(np.round(l, 6)) for _, l, _ in v][:3])
