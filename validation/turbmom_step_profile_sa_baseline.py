"""Code baseline: the posted NASA TMR CFL3D SA profiles evaluated with the same station metrics as the data.

This runs no turbulence model. It reads the SA results posted by TMR (second-finest grid; TMR: "thorough grid
studies were not performed ... representative, but not truth") and applies the definitions of
validation/turbmom_step_profile_targets.py (E1 vorticity thickness, peak -uv, maximum backflow) at the stations
where both SA and data exist, so that the parent can see which targets the standard model already meets.
Inputs: data/tmr_backstep/backstep_cfl3d_{vel,uv}_sa.dat, data/hump_greenblatt2006/sa_cfl3d/*_{vel,uv}_*.dat,
        and the data CSVs. Run: python validation/turbmom_step_profile_sa_baseline.py > ...sa_baseline.log
"""
import csv
import re
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
BFS = ROOT / "data" / "backstep_driver1985_profiles"
HUMP = ROOT / "data" / "hump_greenblatt2006"


def read_csv(path):
    with open(path) as f:
        return list(csv.DictReader([l for l in f if not l.startswith("#")]))


def central_slope(y, u):
    """Second-order central first derivative on a non-uniform grid (same as the targets script)."""
    h1, h2 = y[1:-1] - y[:-2], y[2:] - y[1:-1]
    d = (h1**2 * u[2:] - h2**2 * u[:-2] + (h2**2 - h1**2) * u[1:-1]) / (h1 * h2 * (h1 + h2))
    return y[1:-1], d


def read_zones(path):
    zones, cur = {}, None
    for ln in Path(path).read_text().splitlines():
        m = re.search(r'ZONE T="[^"]*?=\s*(?:approx\s*)?(-?[\d.]+)"', ln, re.I)
        if m:
            cur = float(m.group(1))
            zones[cur] = []
            continue
        p = ln.split()
        if cur is not None and len(p) == 3:
            try:
                zones[cur].append([float(v) for v in p])
            except ValueError:
                pass
    return {k: np.array(v) for k, v in zones.items()}


def metrics(y, u, uv, ycut, ylo=-1.0):
    """Station metrics over ylo <= y <= ycut (ylo = lowest measured height, so SA and data share the window)."""
    o = np.argsort(y)
    y, u, uv = y[o], u[o], uv[o]
    k = (y <= ycut) & (y >= ylo - 1e-9)
    y, u, uv = y[k], u[k], uv[k]
    y, i = np.unique(y, return_index=True)
    u, uv = u[i], uv[i]
    du = u.max() - u.min()
    _, d = central_slope(y, u)
    ip = int(np.argmax(-uv))
    return dict(umin=u.min(), y_umin=y[np.argmin(u)], uvpk=-uv[ip], y_uvpk=y[ip], du=du, e1=du / d.max())


print("Backward-facing step (Driver & Seegmiller, alpha 0): TMR CFL3D SA vs data, same metric definitions")
print("SA profile limited to the measured window: lowest LDV height (y/H = 0.1) <= y/H <= 4 (excludes the opposite wall)")
print("Vorticity thickness is a shear-layer measure only up to reattachment (x/H <= 6.26); later values are listed, not targets")
vel = read_zones(ROOT / "data/tmr_backstep/backstep_cfl3d_vel_sa.dat")
uvz = read_zones(ROOT / "data/tmr_backstep/backstep_cfl3d_uv_sa.dat")
rows = read_csv(BFS / "profiles_alpha0.csv")
print("  x/H | U_min  SA / data | y(Umin) SA / data | -uv_pk*1e3 SA / data | y(pk) SA / data | dw_E1 SA / data")
for x in (1.0, 4.0, 6.0, 10.0):
    v, w = vel[x], uvz[x]
    rr = [r for r in rows if float(r["x_H"]) == x]
    g = lambda kk: np.array([float(r[kk]) for r in rr])
    s = metrics(v[:, 1], v[:, 2], np.interp(v[:, 1], w[:, 1], w[:, 2]), 4.0, g("y_H").min())
    d = metrics(g("y_H"), g("U"), g("uv"), 4.0)
    print(f" {x:4.1f} | {s['umin']:6.3f} / {d['umin']:6.3f} |  {s['y_umin']:5.3f} / {d['y_umin']:4.2f}  |"
          f"   {s['uvpk'] * 1e3:6.2f} / {d['uvpk'] * 1e3:6.2f}     |  {s['y_uvpk']:5.3f} / {d['y_uvpk']:4.2f}  |"
          f"  {s['e1']:.3f} / {d['e1']:.3f}")
s1, s4 = (metrics(vel[x][:, 1], vel[x][:, 2], np.interp(vel[x][:, 1], uvz[x][:, 1], uvz[x][:, 2]), 4.0, 0.1)["e1"]
          for x in (1.0, 4.0))
print(f"  SA two-point growth (delta_omega(4) - delta_omega(1))/3 = {(s4 - s1) / 3:.3f}; "
      "data, same two stations, E1: see targets log (stations 1 and 4)")

print()
print("NASA hump (Greenblatt et al.): TMR CFL3D SA (no plenum, 817 x 217) vs 2-D PIV, same metric definitions")
print("SA profile limited to the measured window: lowest PIV point <= y/c <= 0.2 (below the contoured top wall); tunnel y/c")
vel = read_zones(HUMP / "sa_cfl3d/nasahump_cfl3d_vel_noplenum_sa.dat")
uvz = read_zones(HUMP / "sa_cfl3d/nasahump_cfl3d_uv_noplenum_sa.dat")
piv = read_csv(HUMP / "profiles_piv.csv")
print("  x/c | U_min  SA / data | -uv_pk*1e3 SA / data | y(pk) SA / data   | dw_E1 SA (raw diff) / data (E1 table)")
tg = {}
for ln in (ROOT / "validation/turbmom_step_profile_targets.log").read_text().splitlines():
    m = re.match(r"^(\d\.\d\d)\s+(-?[\d.]+)\s+[\d.]+\s+([\d.]+)\s+([\d.]+)\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+[\d.]+\s+([\d.]+)", ln)
    if m:
        tg[float(m.group(1))] = (float(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5)))
for x in (0.65, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3):
    v, w = vel[x], uvz[x]
    ylo = min(float(r["y_c"]) for r in piv if float(r["station"]) == x)
    s = metrics(v[:, 1], v[:, 2], np.interp(v[:, 1], w[:, 1], w[:, 2]), 0.2, ylo)
    d = tg[x]
    print(f" {x:4.2f} | {s['umin']:6.3f} / {d[0]:6.3f} |   {s['uvpk'] * 1e3:6.2f} / {d[1]:6.2f}     | "
          f"{s['y_uvpk']:6.4f} / {d[2]:6.4f} |  {s['e1']:.4f} / {d[3]:.4f}")
print("Data columns are copied from validation/turbmom_step_profile_targets.log (Savitzky-Golay E1 for PIV).")
