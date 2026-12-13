"""Loader for data/periodic_hill_balakumar2015_dns (see README).
field() -> dict of float64 arrays (800, 351) [x index, wall-normal index]: x, y, U, V, rho, P_k, eps, k, minus_uv.
profiles() -> {x_station: dict(j, y, U, V, uu, vv, ww, uv)}; balance() -> {(eq, x_station): dict(j, y, Advec, Prod,
PreStr, Diffu, Dissip, Comp, Force, Total)}, eq in Tau_11, Tau_22, Tau_33, Tau_12, K.E; wall(name) for CF.dat/CP.dat
-> {zone: (x, value)}."""
import re
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent


def field():
    with np.load(HERE / "hill_field.npz") as z:
        return {k: z[k].astype(float) for k in z.files}


def _zones(name):
    t = (HERE / name).read_text()
    var = [v.strip() for v in t.split("\n", 1)[0].split("=", 1)[1].split(",")]
    parts = re.split(r'\n\s*ZONE T="([^"]*)"\s*\n', t)
    return var, [(h.strip(), np.array(b.split(), dtype=float).reshape(-1, len(var))) for h, b in zip(parts[1::2], parts[2::2])]


def profiles():
    var, zs = _zones("profiles.dat")
    keys = ["j", "y", "U", "V", "uu", "vv", "ww", "uv"]
    return {float(h.split("X=")[1]): dict(zip(keys, a.T)) for h, a in zs}


def balance():
    var, zs = _zones("balance.dat")
    keys = ["j", "y", "Advec", "Prod", "PreStr", "Diffu", "Dissip", "Comp", "Force", "Total"]
    return {(h.split()[0], float(h.split("X=")[1])): dict(zip(keys, a.T)) for h, a in zs}


def wall(name="CF.dat"):
    var, zs = _zones(name)
    return {h: (a[:, 0], a[:, 1]) for h, a in zs}
