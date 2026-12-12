"""Reader for the CFDVAL2004 Case 3 full 2-D PIV field, no flow control (verbatim NASA files in this directory).

Files PIV_noflow_{1,2,3,4}all.dat: Tecplot ordered zones, DATAPACKING=BLOCK, 7 variables
(x/c, y/c, U m/s, V m/s, uu, vv, uv m^2/s^2), each an I x J array stored with i fastest (see README_source.txt).

load_region(n, uinf=UINF) returns a dict of (J, I) arrays: x, y (over c), U, V (over U_inf), uu, vv, uv (over
U_inf^2), and mask (True where the point is usable: not zeroed out by the experimenters, not inside or on the hump
body). Usage: python -I -c "import sys; sys.path.insert(0, 'data/hump_greenblatt2006_2dpiv'); import read_2dpiv".
"""
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NAMES = ("x", "y", "U", "V", "uu", "vv", "uv")
# Reference velocity used by the NASA/TMR extract Extract_velandturb_2DPIV (= data/hump_greenblatt2006/
# noflow_vel_and_turb.exp.dat): recovered by check_2dpiv.py as U_dim / U_extract on coincident grid points
# (identical for all 492 points to < 1e-6 relative). See README.md.
UINF = 34.6


def read_raw(n):
    """Return (I, J, dict of (J, I) dimensional arrays) for region n (1..4), exactly as stored."""
    text = (HERE / f"PIV_noflow_{n}all.dat").read_text()
    m = re.search(r"I\s*=\s*(\d+)\s*,\s*J\s*=\s*(\d+)", text)
    ni, nj = int(m.group(1)), int(m.group(2))
    body = text[text.index("DT=("):]
    body = body[body.index(")") + 1:]
    vals = np.array(body.split(), dtype=float)
    if vals.size != 7 * ni * nj:
        raise ValueError(f"region {n}: {vals.size} values, expected {7 * ni * nj}")
    arr = vals.reshape(7, nj, ni)
    return ni, nj, dict(zip(NAMES, arr))


def hump_surface():
    """Aft hump surface (x/c, y/c) from Coords_backend.dat, sorted by x."""
    rows = []
    for ln in (HERE / "Coords_backend.dat").read_text().splitlines():
        p = ln.split()
        if len(p) == 3 and not ln.lstrip().startswith(("#", "variables", "zone")):
            rows.append((float(p[1]), float(p[2])))
    a = np.array(sorted(rows))
    return a[:, 0], a[:, 1]


def wall_y(x):
    """Wall height y_w/c under x/c: the aft hump surface from Coords_backend.dat for 0.6585 <= x/c <= 1.0, the
    floor (0) for x/c > 1.0, and NaN (unknown; not covered by the file, slot region) for x/c < 0.6585."""
    xs, ys = hump_surface()
    x = np.asarray(x, dtype=float)
    return np.where(x < xs[0], np.nan, np.where(x <= xs[-1], np.interp(x, xs, ys), 0.0))


def load_region(n, uinf=UINF):
    ni, nj, d = read_raw(n)
    out = {"x": d["x"], "y": d["y"]}
    for k in ("U", "V"):
        out[k] = d[k] / uinf
    for k in ("uu", "vv", "uv"):
        out[k] = d[k] / uinf ** 2
    zeroed = (d["U"] == 0) & (d["V"] == 0) & (d["uu"] == 0) & (d["vv"] == 0) & (d["uv"] == 0)
    with np.errstate(invalid="ignore"):
        inside = d["y"] <= wall_y(d["x"])  # NaN wall (x/c < 0.6585) compares False: not masked
    out["mask"] = ~zeroed & ~inside
    out["n_zeroed"] = int(zeroed.sum())
    out["n_inside"] = int((inside & ~zeroed).sum())
    return out
