# t = 0.1: what differs between levels a and b (basis of the march, or h), and the cap solver's tolerance
import numpy as np, t3_g
from t3_g import *
za, zb = np.load('hd_a_1.0.npz'), np.load('hd_b_1.0.npz')
ix = np.r_[np.arange(16), 20+np.arange(16)]
Sa, Sb = State(Basis(16)), State(Basis(20))
hb16 = zb['h'][0][np.ix_(range(len(zb['sig'])), ix, ix)]
def run(S, z, h, tol=5e-8):
    t3_g.Cap.solve.__defaults__ = (tol, 20000)
    r = march(S, z['sig'], h, 0.1, 1.0, 0.025, True)[0]
    return {tau: np.array(r[tau]['GRG']) for tau in r}, r[2.0]['share']
A, sa = run(Sa, za, za['h'][0]); M, sm = run(Sa, zb, hb16); B, sb = run(Sb, zb, zb['h'][0]); T, st = run(Sa, za, za['h'][0], 2e-8)
print('share: N16 h_a', sa, ' N16 h_b', sm, ' N20 h_b', sb, ' N16 h_a tol 2e-8', st)
for tau in (0.5, 1.0, 2.0):
    f = lambda x, y: ' '.join('%.1e' % v for v in abs(x[tau]-y[tau])/abs(y[tau]))
    print(tau, '| h alone', f(A, M), '| basis alone', f(M, B), '| tolerance', f(A, T))
