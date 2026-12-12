"""Reader for the Le, Moin & Kim (1997) backward-facing-step DNS (ERCOFTAC Classic Collection case 031; files verbatim).
profile(nnn) -> dict x_h and arrays y_h, U, V, urms, vrms, wrms, uv (over U0, U0^2; uv is u'v'), for nnn in
STATIONS = {181: -3, 360: 4, 411: 6, 513: 10, 641: 15, 744: 19}; y/h measured from the bottom wall at that station."""
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
STATIONS = {181: -3.0, 360: 4.0, 411: 6.0, 513: 10.0, 641: 15.0, 744: 19.0}

def profile(nnn):
    a = np.array([[float(v) for v in l.split()] for l in open(HERE / f"x-{nnn}.dat") if l.strip() and not l.lstrip().startswith("#")])
    a = a[np.argsort(a[:, 0])]
    d = dict(zip(("y_h", "U", "V", "urms", "vrms", "wrms", "uv"), a.T)); d["x_h"] = STATIONS[nnn]
    return d

def stat_info():
    rows = [l.split() for l in open(HERE / "stat-inf.dat") if l.strip() and not l.lstrip().startswith("#")]
    t = [np.array([float(v) for v in r]) for r in rows]
    return np.array(t[:6]), np.array(t[6:12]), np.array(t[12:18])   # (x/h, Delta_999, Delta*, Theta, H, G), (x/h, U_e, U_tau, Cf, Cp), (x/h, Re_delta*, Re_theta, Re_tau)
