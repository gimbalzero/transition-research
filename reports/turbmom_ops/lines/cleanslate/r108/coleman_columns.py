"""R108 Coleman loader: read_crs columns -> the torque_score column schema (x, y, U, V, uu, vv, uv), ordered by x, plus
Omega_z (committed) for the R2 check, nu, and the surface lines (x, Cf, d995) for the region rule. Structure only."""
import os
import sys
import numpy as np
from common import DATA

sys.path.insert(0, os.path.join(DATA, "separation_bubble_coleman2018"))
import read_crs  # noqa: E402


def load(case):
    cols = read_crs.columns(case)
    out = []
    for k in sorted(cols, key=lambda q: float(np.atleast_1d(cols[q]["x"])[0])):
        c = cols[k]
        x = float(np.atleast_1d(c["x"])[0])
        y = np.asarray(c["y"], float)
        out.append(dict(x=np.full_like(y, x), y=y, U=np.asarray(c["U"], float), V=np.asarray(c["V"], float),
                        uu=np.asarray(c["uu"], float), vv=np.asarray(c["vv"], float), uv=np.asarray(c["uv"], float),
                        Omega_z=np.asarray(c["Omega_z"], float)))
    sf = read_crs.surface(case)
    return out, read_crs.nu(case), (np.asarray(sf["x"]), np.asarray(sf["Cf"]), np.asarray(sf["d995"]))
