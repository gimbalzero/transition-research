"""Reader for the derived parameterized-periodic-hill data (derived.npz; see README and make_derived.py).
cases() -> sorted case names (alphXX-YYYY-ZZZZ); case(name) -> dict: x, y_wall, u_near, U_e, neg_regions, x_sep,
x_reat, x_prev_reat, and columns: list of 21 dicts (k = 0..20 at x_sep + k L/20) with x, y, U, V, uu, vv, ww, uv, diss.
Units: H (crest height) and U_b (bulk velocity at the crest); Re_H = 5600."""
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
RE = 5600.0
_D = None
def _d():
    global _D
    if _D is None: _D = np.load(HERE / "derived.npz")
    return _D
def cases():
    return sorted({k.split("__")[0] for k in _d().files})
def case(name):
    D = _d(); r = {k.split("__")[1]: D[k] for k in D.files if k.startswith(name + "__")}
    for k in ("x_sep", "x_reat", "x_prev_reat", "I", "J"):
        if k in r: r[k] = float(r[k])
    if "columns" in r:
        c = r.pop("columns"); r["columns"] = [dict(zip(("x", "y", "U", "V", "uu", "vv", "ww", "uv", "diss"), c[c[:, 0] == q][:, 1:].T)) for q in range(21)]
    return r
_N = None
def case_near(name):
    """Columns near detachment (derived_near.npz, make_derived.py --near): Lx, p_near (wall line at y_wall + 0.02 H),
    up (5 dicts, k = 1..5 at x_sep - k L/20) and near (dense list, every grid column with -dx <= xi <= 0.1 L + dx);
    each column dict: k or j, xi (= x - x_sep, periodic), x, y, U, V, uu, vv, ww, uv, diss, p."""
    global _N
    if _N is None: _N = np.load(HERE / "derived_near.npz")
    r = {k.split("__")[1]: _N[k] for k in _N.files if k.startswith(name + "__")}
    if not r: return None
    r["Lx"] = float(r["Lx"]); keys = ("tag", "xi", "x", "y", "U", "V", "uu", "vv", "ww", "uv", "diss", "p")
    for src, dst in (("up_columns", "up"), ("near_columns", "near")):
        c = r.pop(src); r[dst] = [dict(zip(keys, c[c[:, 0] == q].T)) for q in np.unique(c[:, 0])]
    return r
