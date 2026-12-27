import numpy as np
from t3_base import *
from t2 import YGrid
for N in (48, 64):
    for gn, gf in ((16, 0.5), (20, 0.35)):
        B = Basis(N, gn, gf); S = State(B)
        f = YGrid(24, 0.3, u0=-18.0, u1=9.0); E, _ = B.vec(f.y)
        G2 = sum((E[k].conj()*f.w)@E[k].T for k in range(3))
        lam = np.linalg.eigvalsh(S.R5c)
        print(N, gn, gf, B.g.y.size, 'orth on finer grid %.1e' % abs(G2-np.eye(2*N)).max(), 'R5c min eig %.1e trace %.8f' % (lam[0], lam.sum()), flush=True)
