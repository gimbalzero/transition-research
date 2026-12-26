# what moves between the levels: G basis with level-a h, or h itself (level-b h cut to the level-a basis)
import numpy as np
from scipy.interpolate import CubicSpline
from t3_g import *
za, zb = np.load('hd_a_1.0.npz'), np.load('hd_b_1.0.npz')
ix = np.r_[np.arange(16), 22+np.arange(16)]
S = State(Basis(16))
hb = zb['h'][0][np.ix_(range(len(zb['sig'])), ix, ix)]
rows, info = march(S, zb['sig'], hb, 0.1, 1.0, 0.025, True)
ref = march(S, za['sig'], za['h'][0], 0.1, 1.0, 0.025, True)[0]
for tau in (0.5, 1.0, 2.0):
    print(tau, 'N=16, h_b block: GRG', np.real(rows[tau]['GRG'][:4]), 'share', rows[tau]['share'], '\n     N=16, h_a:       GRG', np.real(ref[tau]['GRG'][:4]), 'share', ref[tau]['share'])
for tau in (0.5,):
    Ha = CubicSpline(u_of(za['sig']), za['h'][0], axis=0, bc_type='natural'); Hb = CubicSpline(u_of(zb['sig']), hb, axis=0, bc_type='natural')
    for s in (0.01, 0.05, 0.2, 0.5, 2.0):
        a, b = Ha(u_of(s)), Hb(u_of(s))
        print('sigma', s, 'h diag test fields a', [round(float((S.test(0.1)[0][:, i].conj()@a@S.test(0.1)[0][:, i]).real), 4) for i in range(4)],
              'b', [round(float((S.test(0.1)[0][:, i].conj()@b@S.test(0.1)[0][:, i]).real), 4) for i in range(4)], 'tr', np.trace(a).real, np.trace(b).real)
