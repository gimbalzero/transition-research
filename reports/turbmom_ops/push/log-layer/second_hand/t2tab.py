# usage: t2tab.py tagA_gl tagB_gl tagA_h tagB_h : prints values at the finer level and the change from the coarser
import sys, numpy as np
ix = {1: 0, 3: 1, 2: 2}
pairs = [(1, 1), (2, 2), (3, 3), (1, 3), (2, 3)]
def load(tag, t): return [v for _, v in sorted(np.load(f'res_{tag}_t{t}.npz').items())]
def get(gl, h, t):
    G1, G2, G2B = load(gl, t); H, Hc = load(h, t)
    out = {}
    for it, tau in enumerate((0.5, 2.0)):
        for a, b in pairs:
            i, j = ix[a], ix[b]
            g1, g2 = G1[it, i, j], G2[it, i, j]
            X = g1+g2+np.conj(G1[it, j, i]+G2[it, j, i])
            XB = g1+G2B[it, i, j]+np.conj(G1[it, j, i]+G2B[it, j, i])
            out[tau, a, b] = dict(G1=g1, G2=g2, X=X, XB=XB, h=H[it, i, j], hc=Hc[it, i, j])
    return out
def fm(z):
    z = complex(z)
    return f'{z.real:+.5e}' if abs(z.imag) <= 1e-7*abs(z) else f'{z.real:+.5e}{z.imag:+.5e}i'
if __name__ == '__main__':
    a_gl, b_gl, a_h, b_h = sys.argv[1:5]
    worst = {}
    for t in (0.3, 0.9, 1.4):
        A, B = get(a_gl, a_h, t), get(b_gl, b_h, t)
        for k, v in B.items():
            d = {n: abs(v[n]-A[k][n])/abs(v[n]) for n in ('G1', 'G2', 'X', 'h')}
            for n in d:
                if d[n] > worst.get(n, (0,))[0]: worst[n] = (d[n], t, k)
            print(t, k[0], f'({k[1]},{k[2]})', ' | '.join(f'{n} {fm(v[n])}' for n in ('G1', 'G2', 'X', 'h')),
                  '| chg %.0e %.0e %.0e %.0e' % (d['G1'], d['G2'], d['X'], d['h']),
                  '| XB-X %.1e hc-h %.1e' % (abs(v['XB']-v['X'])/abs(v['X']), abs(v['hc']-v['h'])/abs(v['h'])))
    print('worst rel change', {n: (float('%.1e' % w[0]), w[1], w[2]) for n, w in worst.items()})
