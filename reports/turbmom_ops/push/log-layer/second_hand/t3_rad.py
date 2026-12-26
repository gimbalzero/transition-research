# which radial piece is unresolved: h(t=0.1) summed over one angle set, per patch and per radial interval
import numpy as np, t3_h
from t3_h import *
LEVELS['x'] = dict(LEVELS['a'], sig=[0.01, 0.5, 2.0]); init('x')
S = State(Basis(16)); b = S.test(0.1)[0]
xg, wg = np.polynomial.legendre.leggauss(6)
th = np.r_[xg*np.pi/2, np.pi+xg*np.pi/2]; wth = np.r_[wg, wg]*np.pi/2
def piece(patch, lo, hi, nr):
    xr, wr = np.polynomial.legendre.leggauss(nr)
    P, W_ = [], []
    for t, wt in zip(th, wth):
        c = np.cos(t); rmax = 0.5/c if c > 1e-12 else np.inf
        a, bb = min(lo, rmax), min(hi, rmax)
        if bb-a <= 1e-9: continue
        if a >= 1.5:
            va, vb = 1/bb, 1/a; v = (va+vb)/2+(vb-va)/2*xr; r = 1/v; rw = (vb-va)/2*wr/v**2
        else:
            r = (a+bb)/2+(bb-a)/2*xr; rw = (bb-a)/2*wr
        for ri, wi in zip(r, rw):
            p = np.array([ri*np.cos(t), ri*np.sin(t)])
            P.append(p if patch == 0 else np.array([1., 0.])-p); W_.append(wt*wi*ri)
    h = chunk((0.1, np.array(P), np.array(W_), 'h_a_1.0_M.npy'))
    return np.array([[(b[:, i].conj()@h[s]@b[:, i]).real for i in range(4)] for s in range(3)])
tot = np.array([[2.0, 2.0, 1.0, 1.7]]*3)*0+np.load('sens_ref.npy')[[0, 2, 3]]
for patch in (0, 1):
    for lo, hi in ((0, .05), (.05, .25), (.25, .7), (.7, 1.5), (1.5, 6), (6, np.inf)):
        x, y = piece(patch, lo, hi, 4), piece(patch, lo, hi, 9)
        print(patch, lo, hi, 'share of total', ['%.3f' % v for v in (y/tot).max(1)], 'error of 4 points', ['%.1e' % v for v in (abs(x-y)/tot).max(1)], flush=True)
