# usage: t2run.py what(gl|h) nr nth ny_n ny_fac [rfac]
import sys, time, numpy as np
from t2 import *
what, nr, nth, n, fac = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
rfac = float(sys.argv[6]) if len(sys.argv) > 6 else 1.0
g = YGrid(n, fac)
tag = ('s' if SMOOTH else '') + f'{what}_{nr}_{nth}_{n}_{fac}_{rfac}'
for tk in (0.3, 0.9, 1.4):
    t0 = time.time()
    T = Target(g, tk, [0.5, 2.0])
    acc, nn = partner_sum(T, nr, nth, rfac, batch=24, what=what)
    np.savez(f'res_{tag}_t{tk}.npz', *acc)
    print(tag, tk, 'partners', nn, 'Ny', g.y.size, 'sec', time.time()-t0, flush=True)
