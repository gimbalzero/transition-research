"""Convert the TMR hump profile files (verbatim copies in this directory) into CSV files.

Inputs: noflow_vel_and_turb.exp.dat (2-D PIV, centre plane, 8 stations x/c = 0.65 ... 1.3),
        noflow_u_inflow.exp.dat (inflow U(y) at x/c = -2.14, dimensional).
Outputs: profiles_piv.csv, inflow_u.csv. Run: python -I data/hump_greenblatt2006/make_profiles.py (log: .log)
"""
import csv
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

rows, station = [], None
for ln in (HERE / "noflow_vel_and_turb.exp.dat").read_text().splitlines():
    m = re.search(r'x/c=([\d.]+)', ln)
    if m:
        station = float(m.group(1))
        continue
    p = ln.split()
    if station is not None and len(p) == 7:
        rows.append([station] + [float(v) for v in p])
with open(HERE / "profiles_piv.csv", "w", newline="") as f:
    f.write("# Greenblatt et al. (2006) NASA hump, no flow control: 2-D PIV centre-plane extract (TMR noflow_vel_and_turb.exp.dat)\n")
    f.write("# x_c, y_c: x/c, y/c in tunnel coordinates (origin on the splitter plate at the hump leading edge; y is NOT\n")
    f.write("# wall distance); U, V over U_inf; uu, vv, uv over U_inf^2 (uv = u'v', negative in the shear layer)\n")
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["station", "x_c", "y_c", "U", "V", "uu", "vv", "uv"])
    for r in rows:
        w.writerow([f"{r[0]:g}"] + [f"{v:.7g}" for v in r[1:]])

inflow = []
for ln in (HERE / "noflow_u_inflow.exp.dat").read_text().splitlines():
    p = ln.split()
    try:
        inflow.append((float(p[0]), float(p[1])))
    except (ValueError, IndexError):
        pass
with open(HERE / "inflow_u.csv", "w", newline="") as f:
    f.write("# Greenblatt et al. (2006) NASA hump inflow profile at x/c = -2.14 (TMR noflow_u_inflow.exp.dat)\n")
    f.write("# y_mm above the splitter plate, U in m/s (dimensional, as supplied); c = 420 mm\n")
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["y_mm", "U_ms"])
    for y, u in inflow:
        w.writerow([f"{y:.5f}", f"{u:.5f}"])

a = np.array(rows)
print(f"PIV profiles: {len(rows)} points")
for s in sorted(set(a[:, 0])):
    b = a[a[:, 0] == s]
    print(f"  x/c = {s:4.2f}: {len(b):3d} points, y/c {b[:, 2].min():.4f} .. {b[:, 2].max():.4f}, "
          f"x/c spread {b[:, 1].min():.4f} .. {b[:, 1].max():.4f}")
y, u = np.array(inflow).T
print(f"Inflow profile: {len(y)} points, y = {y.min():.3f} .. {y.max():.3f} mm, U = {u.min():.2f} .. {u.max():.2f} m/s")
