"""Reader for the Bentaleb, Lardeau & Leschziner (2012) curved backward-facing step LES data committed here.
columns() -> {x_target: dict of arrays x, y, p, U, V, W, uu, vv, ww, uv, uw, vw, k, d (= y - y_wall at that x)}, over H and U_in.
wall() -> dict of arrays x, y_wall, Cp, tau_w, dstar, theta, d99 from curvedbackstep_wallquantities.dat. Re_H = 13700."""
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
RE = 13700.0

def wall():
    a = np.array([[float(v) for v in l.split()] for l in open(HERE / "curvedbackstep_wallquantities.dat")
                  if l.strip() and l.lstrip()[0] in "-0123456789."])
    return dict(zip(("x", "y_wall", "Cp", "tau_w", "dstar", "theta", "d99"), a.T))

def columns():
    a = np.loadtxt(HERE / "columns.csv", delimiter=",", skiprows=1)
    names = ("x_target", "x", "y", "p", "U", "V", "W", "uu", "vv", "ww", "uv", "uw", "vw", "k")
    w = wall(); out = {}
    for xt in np.unique(a[:, 0]):
        d = dict(zip(names, a[a[:, 0] == xt].T)); d["d"] = d["y"] - np.interp(d["x"][0], w["x"], w["y_wall"]); out[round(float(xt), 2)] = d
    return out
