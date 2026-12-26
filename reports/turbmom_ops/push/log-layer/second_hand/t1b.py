import time, numpy as np
from t1 import *
for h, nt in [(0.15,20),(0.15,32),(0.1,32)]:
    g = Grid(h)
    for e in (0.05,0.1,0.2,0.4):
        o = {}; t0 = time.time()
        v = J(g, e, nt, o)
        print(h, nt, e, '%.8f' % v, 'res', o['res'], 'maxRe(eig)', o['lam'], 'integrand', o['integrand_sign'], time.time()-t0, flush=True)
