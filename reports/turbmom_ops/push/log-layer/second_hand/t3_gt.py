# quick test of the cap solver on the current (unconverged) h
import time, numpy as np
from t3_g import *
from t3_h import full_circle, trig_weights
z = np.load('h_a_1.0.npz'); B = Basis(16); S = State(B)
h = np.einsum('km,msab->ksab', trig_weights([0.8]), full_circle(list(z['h']), 16))[0]
import t3_g
t3_g.TAUS = [0.05]
for dt in (0.01, 0.005):
    t0 = time.time(); rows, info = t3_g.march(S, z['sig'], h, 0.8, 1.0, dt, True)
    r = rows[0.05]
    print(dt, info['steps'], info['its'], info['viol'], r['share'], r['left'], [complex(v).real for v in r['GRG'][:4]], time.time()-t0, flush=True)
