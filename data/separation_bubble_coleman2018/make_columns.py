"""Extract vertical columns from the Coleman, Rumsey & Spalart (2018) separation-bubble DNS, Case C field
(Qofxy_CaseC_xavg.dat, 205 points in y (i, fastest) x 6499 in x (j); not committed: 263 MB, kept in
data/sources/separation_bubble_coleman2018/, see README). Columns at the grid x nearest x/Y = -4.00, -3.95, ..., 2.00.
Variables: x, y, U, V, Psi, Omega_z, P/rho, <w'w'>_vort, <u'u'>, <v'v'>, <w'w'>, -<u'v'> (over U_inf and Y).
Run with python -I from the repository root; the untrusted input is parsed as numbers only."""
import re
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
SRC = HERE.parents[0] / "sources" / "separation_bubble_coleman2018" / "Qofxy_CaseC_xavg.dat"
t = open(SRC).read(); h, body = t.split("DT=(", 1)
I = int(re.search(r"I=(\d+)", h).group(1)); J = int(re.search(r"J=(\d+)", h).group(1))
v = np.array(body[body.index(")") + 1:].split()[: 12 * I * J], dtype=float).reshape(12, J, I)
x = v[0, :, 0]
rows = []
for xt in np.round(np.arange(-4.0, 2.0001, 0.05), 2):
    j = int(np.argmin(abs(x - xt))); assert np.ptp(v[0, j]) == 0
    for i in range(I):
        rows.append([xt] + [v[q, j, i] for q in range(12)])
np.savetxt(HERE / "columns_caseC.csv", np.array(rows), delimiter=",", fmt="%.7e",
           header="x_target,x,y,U,V,Psi,Omega_z,P,omega2,uu,vv,ww,minus_uv", comments="")
print(f"I {I} J {J}; wrote {len(rows)} rows, {len(set(r[0] for r in rows))} columns; y range {v[1, 0].min():.4f}..{v[1, 0].max():.4f}")
