"""Extract the 1-D coordinate lines of a NASA TMR flat-plate PLOT3D grid (tensor product).

Run on the downloaded (untrusted) grid file with an isolated interpreter:
    python -I data/tmr_flatplate/extract_grid.py <grid.p2dfmt> <out_prefix>
Writes <out_prefix>_x.txt and <out_prefix>_y.txt (one coordinate per line).
"""
import sys

import numpy as np

t = open(sys.argv[1]).read().split()
ni, nj = int(t[1]), int(t[2])
a = np.array(t[3:3 + 2 * ni * nj], float)
x, y = a[:ni * nj].reshape(nj, ni), a[ni * nj:].reshape(nj, ni)
assert np.ptp(x, axis=0).max() < 1e-12 and np.ptp(y, axis=1).max() < 1e-10, "not a tensor-product grid"
np.savetxt(sys.argv[2] + "_x.txt", x[0], fmt="%.15g")
np.savetxt(sys.argv[2] + "_y.txt", y[:, 0], fmt="%.15g")
