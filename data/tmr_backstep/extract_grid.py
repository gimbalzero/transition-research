"""Extract tensor-product coordinate lines from a NASA TMR backward-step PLOT3D grid (4 zones).

    python -I data/tmr_backstep/extract_grid.py <backstep5_Nlevdn.p2dfmt> <out_prefix>

x: the streamwise lines of zones 1+2 (upstream, -130 < x < 0) and zones 3+4 (downstream, 0 < x < 50), joined.
y: the wall-normal line of zone 3 at x = 0 (0 < y < 9); its part above y = 1 coincides with zones 1-2.
Zones 3-4 are not exactly tensor-product in y (their lines relax downstream); the Cartesian solver uses the
x = 0 distribution everywhere. Writes <out_prefix>_x.txt, <out_prefix>_y.txt and prints checks.
"""
import sys

import numpy as np

t = open(sys.argv[1]).read().split()
nb = int(t[0])
dims = [(int(t[1 + 2 * i]), int(t[2 + 2 * i])) for i in range(nb)]
a = np.array(t[1 + 2 * nb:], float)
o, Z = 0, []
for ni, nj in dims:
    x = a[o:o + ni * nj].reshape(nj, ni); o += ni * nj
    y = a[o:o + ni * nj].reshape(nj, ni); o += ni * nj
    Z.append((x, y))
xs = np.concatenate([Z[0][0][0], Z[1][0][0][1:], Z[2][0][0][1:], Z[3][0][0][1:]])
ys = Z[2][1][:, 0]
up = Z[0][1][:, 0]
assert np.all(np.diff(xs) > 0) and np.all(np.diff(ys) > 0)
print("x points", len(xs), "y points", len(ys), "max |y(zone3, y>1) - y(zone1)|", np.abs(ys[-len(up):] - up).max())
np.savetxt(sys.argv[2] + "_x.txt", xs, fmt="%.15g")
np.savetxt(sys.argv[2] + "_y.txt", ys, fmt="%.15g")
