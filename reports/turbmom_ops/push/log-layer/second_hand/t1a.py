import time, numpy as np
from t1 import *
for h, z0 in [(0.2,-11),(0.15,-11),(0.1,-11),(0.15,-9),(0.15,-13)]:
    g = Grid(h, z0)
    for e in (0.1,):
        for t in (0.0, 0.7, 1.45):
            t0=time.time(); v, r, l, _ = solve_t(g, e, t, check=True)
            print(h, z0, g.N, e, t, repr(v), r, l, time.time()-t0, flush=True)
