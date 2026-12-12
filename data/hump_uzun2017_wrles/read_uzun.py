"""Reader for the Uzun & Malik (2017) NASA-hump wall-resolved LES data committed here.
Usage: sys.path.insert(0, 'data/hump_uzun2017_wrles'); import read_uzun.
columns() -> dict {x_target: dict of arrays x_c, y_wall_c, y_c, d_c (= y - y_wall), rho, U, V, p, uu, vv, ww, uv}
            from columns_retheta5000.csv (made by make_columns.py from the full field). U, V over U_inf; uu.. over U_inf^2;
            uv is u'v' (negative in the separated shear layer); p over p_inf; rho over rho_inf.
extracted() -> dict {x/c: (11-column array)} from LESextracted_profiles_Retheta5000.dat (columns as its VARIABLES line).
surface(q) -> (x/c, value) for q in ('Cp', 'Cf')."""
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent

def columns():
    a = np.loadtxt(HERE / "columns_retheta5000.csv", delimiter=",", skiprows=1)
    names = ("x_target", "x_c", "y_wall_c", "y_c", "rho", "U", "V", "p", "uu", "vv", "ww", "uv")
    out = {}
    for xt in np.unique(a[:, 0]):
        b = a[a[:, 0] == xt]; d = dict(zip(names, b.T)); d["d_c"] = d["y_c"] - d["y_wall_c"]; out[round(float(xt), 2)] = d
    return out

def extracted():
    out, cur, key = {}, [], None
    for l in open(HERE / "LESextracted_profiles_Retheta5000.dat"):
        if l.startswith("ZONE"):
            if key is not None: out[key] = np.array(cur)
            key = float(l.split("=")[2].strip().strip('"')); cur = []
        elif l.strip() and l.lstrip()[0] in "-0123456789.":
            cur.append([float(v) for v in l.split()])
    out[key] = np.array(cur)
    return out

def surface(q):
    a = np.array([[float(v) for v in l.split()] for l in open(HERE / f"WallHump-{q}-Retheta5000.dat")
                  if l.strip() and l.lstrip()[0] in "-0123456789."])
    return a[:, 0], a[:, 1]
