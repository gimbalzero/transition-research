# start values of level b: the level-a h in the first modes (the bases are nested), zero elsewhere
import numpy as np
from scipy.interpolate import CubicSpline
from t3_h import LEVELS, u_of
z = np.load('h_a_1.0.npz'); Na, Nb = LEVELS['a']['N'], LEVELS['b']['N']
new = np.array(LEVELS['b']['sig'])
h = CubicSpline(u_of(z['sig']), z['h'], axis=1, bc_type='natural')(u_of(new))
ix = np.r_[np.arange(Na), Nb+np.arange(Na)]
out = np.zeros((5, len(new), 2*Nb, 2*Nb), complex)
out[np.ix_(range(5), range(len(new)), ix, ix)] = h
np.savez('h_b_1.0.npz', h=out, sweep=0, sig=new, change=1.0)
