"""Extract vertical columns from the Coleman, Rumsey & Spalart (2018) separation-bubble DNS fields
(Qofxy_Case{A,B,C}_xavg.dat; not committed, kept in data/sources/separation_bubble_coleman2018/, see README).
The variable order differs between cases; it is read from each file's VARIABLES list. Columns at the grid x nearest
x/Y = -4.00, -3.95, ..., 2.00, written with one schema (missing variables as nan):
x, y, U, V, Psi, Omega_z, P/rho, <omega'omega'>, <u'u'>, <v'v'>, <w'w'>, -<u'v'> (over U_inf and Y).
Run with python -I from the repository root (argument: cases, default "C"); untrusted input is parsed as numbers only."""
import re, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
OUT = ["x", "y", "U", "V", "Psi", "Omega_z", "P", "omega2", "uu", "vv", "ww", "minus_uv"]
MAP = {"x": "x", "y": "y", "U": "U", "V": "V", "Psi": "Psi", "Omega_z": "Omega_z", "P/\\\\rho": "P",
       "\\\\bar(\\\\omega'_j \\\\omega'_j)": "omega2", "\\\\bar(u'u')": "uu", "\\\\bar(v'v')": "vv", "\\\\bar(w'w')": "ww", "-\\\\bar(u'v')": "minus_uv"}
for case in (sys.argv[1] if len(sys.argv) > 1 else "C"):
    t = open(HERE.parents[0] / "sources" / "separation_bubble_coleman2018" / f"Qofxy_Case{case}_xavg.dat").read()
    h, body = t.split("DT=(", 1)
    names = re.findall(r'"([^"]*)"', h.split("ZONE")[0])[1:]
    I = int(re.search(r"I=(\d+)", h).group(1)); J = int(re.search(r"J=(\d+)", h).group(1)); nv = len(names)
    v = np.array(body[body.index(")") + 1:].split()[: nv * I * J], dtype=float).reshape(nv, J, I)
    idx = {MAP[n]: q for q, n in enumerate(names)}
    x = v[idx["x"], :, 0]; rows = []
    for xt in np.round(np.arange(-4.0, 2.0001, 0.05), 2):
        j = int(np.argmin(abs(x - xt))); assert np.ptp(v[idx["x"], j]) == 0
        for i in range(I):
            rows.append([xt] + [v[idx[o], j, i] if o in idx else np.nan for o in OUT])
    np.savetxt(HERE / f"columns_case{case}.csv", np.array(rows), delimiter=",", fmt="%.7e",
               header="x_target," + ",".join(OUT), comments="")
    print(f"case {case}: variables {[MAP[n] for n in names]}; I {I} J {J}; wrote {len(rows)} rows, {len(set(r[0] for r in rows))} columns; y range {v[idx['y'], 0].min():.4f}..{v[idx['y'], 0].max():.4f}")
