# <f,h f>: level a, level b direct, and level b before its last partner sum (size of what is left of the fixed point)
import numpy as np
from scipy.interpolate import CubicSpline
from t3_base import *
from t3_h import u_of, trig_weights, full_circle
a, b, b1 = np.load('hd_a_1.0.npz'), np.load('hd_b_1.0.npz'), np.load('h_b_1.0.npz')
Sa, Sb = State(Basis(16)), State(Basis(20))
hi = np.einsum('km,msab->ksab', trig_weights([0.1, 0.8, 1.5]), full_circle(list(b1['h']), 20))
for k, t in enumerate((0.1, 0.8, 1.5)):
    for tau in (0.5, 1.0, 2.0):
        out = []
        for z, h, S in ((a, a['h'][k], Sa), (b, b['h'][k], Sb), (b1, hi[k], Sb)):
            H = CubicSpline(u_of(z['sig']), h, axis=0, bc_type='natural')(u_of(tau)); v = S.test(t)[0]
            out.append(np.array([(v[:, i].conj()@H@v[:, i]).real for i in range(4)]))
        print(t, tau, 'b', np.round(out[1], 4), 'a-b', ' '.join('%.1e' % x for x in abs(out[0]-out[1])/out[1]), '| last-b', ' '.join('%.1e' % x for x in abs(out[2]-out[1])/out[1]))
