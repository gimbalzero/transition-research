# start values on new sigma nodes from an earlier level-a solution
import numpy as np
from scipy.interpolate import CubicSpline
from t3_h import LEVELS
z = np.load('h_a_1.0_coarsenodes.npz')
sp = CubicSpline(np.log1p(z['sig']/0.1), z['h'], axis=1, bc_type='natural')
new = np.array(LEVELS['a']['sig'])
np.savez('h_a_1.0.npz', h=sp(np.log1p(new/0.1)), sweep=0, sig=new, change=1.0)
