import numpy as np, time
from core import *
rng = np.random.default_rng(3)
def rnd(): 
    A = rng.standard_normal((8,8))+1j*rng.standard_normal((8,8)); return herm(A@A.conj().T)
# commuting case: exact answer m=min(1,sqrt(r/s))
Qm = np.linalg.qr(rng.standard_normal((8,8))+1j*rng.standard_normal((8,8)))[0]
r = np.logspace(0,-4,8); s = r*np.array([4,.5,9,1.001,1.00001,0.3,2,16])
M, L = solveM((Qm*s)@Qm.conj().T, (Qm*r)@Qm.conj().T)
print('commuting err', np.abs(M-(Qm*np.minimum(1, np.sqrt(r/s)))@Qm.conj().T).max())
t = time.time()
for i in range(20):
    R = rnd()/8; S = R + 0.3*herm(rnd()/16 - rnd()/16) if i % 2 else rnd()/8
    if np.linalg.eigvalsh(S)[0] < 0: S = S - 1.01*np.linalg.eigvalsh(S)[0]*np.eye(8)
    M, L = solveM(S, R); print(['%.1e' % x for x in certificate(M, S, R)], end=';')
print('\n', (time.time()-t)/20)
