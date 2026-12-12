"""Reader for the Krank, Kronbichler & Wall (2018) periodic-hill DNS reference data (files verbatim from mediaTUM,
doi:10.14459/2018mp1415670, CC BY 4.0). Usage: sys.path.insert(0, 'data/periodic_hill_krank2018'); import read_krank.

station(re, n) -> dict with x_H (float) and arrays y_H, U, V, W, uu, vv, ww, uv, k (normalised by H and u_b; uv is u'v',
negative where the stress transfers momentum downward), ordered bottom wall -> top wall.
wall(re, side) -> dict with arrays x_H, cf, cp ('bottom' or 'top').
"""
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
COLS = ("y_H", "U", "V", "W", "uu", "vv", "ww", "uv", "k")

def _rows(p):
    return np.array([[float(v) for v in l.replace(",", " ").split()] for l in open(p) if l.strip() and not l.lstrip().startswith("%")])

def station(re, n):
    p = HERE / f"KKW_DNS_Periodic_Hill_Re{re}_Station{n:02d}.dat"
    x = next(float(l.split("=")[1]) for l in open(p) if l.startswith("% Station:"))
    a = _rows(p); a = a[np.argsort(a[:, 0])]
    d = dict(zip(COLS, a.T)); d["x_H"] = x
    return d

def wall(re, side):
    a = _rows(HERE / f"KKW_DNS_Periodic_Hill_Re{re}_cf_cp_{side}.dat")
    return dict(x_H=a[:, 0], cf=a[:, 1], cp=a[:, 2])
