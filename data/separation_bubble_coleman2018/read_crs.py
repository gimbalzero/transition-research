"""Reader for the Coleman, Rumsey & Spalart (2018) separation-bubble DNS data committed here (normalised by U_inf, Y).
surface(case) -> dict x, Cp, Ue (vorticity-based edge velocity), d995, dstar, theta, Rtheta, gamma_r, Cf.
columns(case) -> {x_target: dict x, y, U, V, Psi, Omega_z, P, omega2, uu, vv, ww, uv (= u'v', i.e. minus the file's -<u'v'>)}; cases A, B, C (Psi, P nan where the case lacks them).
nu(case) -> kinematic viscosity in these units, from theta / Rtheta (Rtheta is based on U_inf)."""
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent

def surface(case="C"):
    a = np.array([[float(v) for v in l.split()] for l in open(HERE / f"Qofx_Case{case}_xavg.dat") if l.strip() and l.strip()[0] in "-0123456789."])
    return dict(zip(("x", "Cp", "Ue", "d995", "dstar", "theta", "Rtheta", "gamma_r", "Cf"), a.T))

def nu(case="C"):
    s = surface(case); return float(np.median(s["theta"] / s["Rtheta"]))

def columns(case="C"):
    a = np.loadtxt(HERE / f"columns_case{case}.csv", delimiter=",", skiprows=1)
    names = ("x_target", "x", "y", "U", "V", "Psi", "Omega_z", "P", "omega2", "uu", "vv", "ww", "muv")
    out = {}
    for xt in np.unique(a[:, 0]):
        d = dict(zip(names, a[a[:, 0] == xt].T)); d["uv"] = -d.pop("muv"); out[round(float(xt), 2)] = d
    return out
