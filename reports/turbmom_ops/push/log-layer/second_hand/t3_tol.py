# cap solver tolerance: 2e-7 (used) against 1e-9
import numpy as np, t3_g
from t3_g import *
z = np.load('hd_a_1.0.npz'); S = State(Basis(16))
d = t3_g.Cap.solve.__defaults__
for tol in (2e-8,):
    t3_g.Cap.solve.__defaults__ = (tol, 20000)
    rows, info = march(S, z['sig'], z['h'][2], 1.5, 1.0, 0.0125, True)
    v = rows[1.0]['GRG']; print(tol, info['viol'], info['its'], np.array(v).real, rows[1.0]['share'])
