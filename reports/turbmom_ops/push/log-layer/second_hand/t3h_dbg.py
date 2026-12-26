import numpy as np
from t3_base import *
from t2 import YGrid
base = None
for N in (32, 48, 64):
    B = Basis(N); S = State(B); g = B.g
    G = sum((S.E[k].conj()*g.w)@S.E[k].T for k in range(3))
    # the same basis functions on a much finer grid
    f = YGrid(16, 0.5, u0=-18.0, u1=9.0); E, _ = B.vec(f.y)
    G2 = sum((E[k].conj()*f.w)@E[k].T for k in range(3))
    lam = np.linalg.eigvalsh(S.R5c); lamu = np.linalg.eigvalsh(S.R5)
    print(N, 'orth on own grid %.1e, on fine grid %.1e' % (abs(G-np.eye(2*N)).max(), abs(G2-np.eye(2*N)).max()),
          'R5c eig min %.1e max %.3g trace %.6f' % (lam[0], lam[-1], lam.sum()), 'R5 trace', lamu.sum())
    if base is not None:
        M, n0 = S.R5c, base.shape[0]//2
        ix = np.r_[np.arange(n0), N+np.arange(n0)]
        print('   nested block moves by %.1e' % (abs(abs(M[np.ix_(ix, ix)])-abs(base)).max()/abs(base).max()))
    base = S.R5c
