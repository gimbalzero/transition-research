# checks of the basis: projection misses, R, and T1's J(0.1) (known from T1) computed in this basis
import numpy as np, scipy.linalg as sl, time
from t3_base import *
for N in (16, 24, 32):
    t0 = time.time(); B = Basis(N); S = State(B); g = B.g
    E = S.E
    G = sum((E[k].conj()*g.w)@E[k].T for k in range(3))
    print('N', N, 'orthonormality', abs(G-np.eye(B.nb)).max())
    print(' miss of test fields', S.test(0.8)[1], ' trR', np.trace(S.R(0.8, False)).real, np.trace(S.R(0.8, True)).real,
          ' min eig R', np.linalg.eigvalsh(S.R(0.8, False))[0])
    # T1: nu = e y, Q Gaussian
    y = g.y; e = 0.1
    w = y*np.exp(-y); m = (y > 1e-6) & (y < 45)
    F = np.stack([(E[k].conj()*g.w)[:, m] for k in range(3)])
    K = np.outer(w[m], w[m])*np.exp(-(y[m][:, None]-y[m][None, :])**2/2)
    Q = sum(F[k]@K@F[k].conj().T for k in range(3))
    x, ww = np.polynomial.legendre.leggauss(20); I = 0
    for t, wt in zip((x+1)*np.pi/4, ww*np.pi/4):
        L = -1j*np.cos(t)*S.adv - (np.cos(t)*S.lx - np.sin(t)*S.lz) - S.Nv*(e/NU)
        R = sl.solve_continuous_lyapunov(L, -Q)
        xc = y
        Ruv = np.einsum('ay,ab,by->y', E[0]*np.cos(t)-E[2]*np.sin(t), R, E[1].conj(), optimize=True)
        I -= 4*wt*np.sum(g.w/y*Ruv.real)
    print(' T1 J(0.1) in this basis', I, 'vs 0.656650', time.time()-t0)
