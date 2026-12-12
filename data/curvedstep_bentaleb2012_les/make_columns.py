"""Extract vertical columns from the Bentaleb, Lardeau & Leschziner (2012) curved-step LES mean field
(curvedbackstep_vel_stress.dat, cell-centred, 768 x 160, I lines vertical: x constant along j; not committed, kept in
data/sources/curvedstep_bentaleb2012/, see README). Columns at the cell x nearest x/H = -3.0, -2.9, ..., 8.0.
Run with python -I from the repository root; the untrusted input is parsed as numbers only."""
import re
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
SRC = HERE.parents[0] / "sources" / "curvedstep_bentaleb2012" / "curvedbackstep_vel_stress.dat"
NAMES = ("x", "y", "p", "U", "V", "W", "uu", "vv", "ww", "uv", "uw", "vw", "k")
t = open(SRC).read(); h, body = t.split("DT=(", 1)
I = int(re.search(r"I=(\d+)", h).group(1)); J = int(re.search(r"J=(\d+)", h).group(1))
v = np.array(body[body.index(")") + 1:].split()[: 13 * I * J], dtype=float).reshape(13, J, I)
rows = []
for xt in np.round(np.arange(-3.0, 8.0001, 0.1), 2):
    i = int(np.argmin(abs(v[0, 0] - xt))); assert np.ptp(v[0, :, i]) == 0
    for j in range(J):
        rows.append([xt] + [v[q, j, i] for q in range(13)])
np.savetxt(HERE / "columns.csv", np.array(rows), delimiter=",", fmt="%.7e",
           header="x_target," + ",".join(NAMES), comments="")
print(f"I {I} J {J}; wrote {len(rows)} rows, {len(set(r[0] for r in rows))} columns")
