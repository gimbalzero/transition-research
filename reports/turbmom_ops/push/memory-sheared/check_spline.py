"""The compiled spline against scipy's, and its time. python check_spline.py"""
import time
import numpy as np
from scipy.ndimage import map_coordinates
import srun
from sheory import P_
r = np.random.default_rng(0); N, n = 96, 48**3; g = r.standard_normal((15, N, N, N)).astype(np.float32); c = r.random((3, n)) * N; c[:, :3] = [[0, 95.9999, 48], [95.5, 0, 1], [0.0, 94.3, 95.99]]; o = np.empty((15, n))
a = time.time(); srun.LIB.spline5(15, N, P_(g), n, P_(c), P_(o)); t = time.time() - a; a = time.time(); s = np.stack([map_coordinates(q.astype(float), c, order=5, prefilter=False, mode="grid-wrap") for q in g]); e = np.abs(s - o).max()
print("15 fields at 48^3 points: %.2f s, scipy %.2f s; largest difference %.1e, limit 1e-5: %s" % (t, time.time() - a, e, "pass" if e < 1e-5 else "FAIL"))
