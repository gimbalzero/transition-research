"""Extract wall-normal columns from the Uzun & Malik (2017) hump WRLES mean field (Re_theta 5000 case,
WallHump-Retheta5000.dat; not committed: 82.6 MB, kept in data/sources/hump_uzun2017/, see README for the download and
sha256). Grid lines are vertical (x constant along j) in both overset zones: the 'Fine Grid' (45 points, wall to about
0.005 c above it) and the 'Coarse Grid' (113 points, from the top of the fine grid to the top wall). Coarse i-points
coincide with every other fine i-point. Each column is the fine column plus the coarse column above it (the coarse
point that duplicates the fine top is dropped). Output: columns_retheta5000.csv at the grid x nearest to x/c = 0.60,
0.61, ..., 1.40. Run with python -I from the repository root; untrusted input is only parsed as numbers."""
import re
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
SRC = HERE.parents[0] / "sources" / "hump_uzun2017" / "WallHump-Retheta5000.dat"
NAMES = ("x", "y", "rho", "U", "V", "p", "uu", "vv", "ww", "uv")

def zones(path):
    out = {}
    for zz in open(path).read().split("ZONE T=")[1:]:
        name = zz.split('"')[1]; head, body = zz.split("DT=(", 1)
        I = int(re.search(r"I=(\d+)", head).group(1)); J = int(re.search(r"J=(\d+)", head).group(1))
        v = np.array(body[body.index(")") + 1:].split()[: 10 * I * J], dtype=float).reshape(10, J, I)
        out[name] = dict(zip(NAMES, v))
    return out

if __name__ == "__main__":
    Z = zones(SRC); F, C = Z["Fine Grid"], Z["Coarse Grid"]
    rows = []
    for xt in np.round(np.arange(0.60, 1.4001, 0.01), 2):
        ic = int(np.argmin(abs(C["x"][0] - xt))); xg = C["x"][0, ic]; i_f = int(np.argmin(abs(F["x"][0] - xg)))
        assert abs(F["x"][0, i_f] - xg) < 1e-9 and np.ptp(C["x"][:, ic]) == 0 and np.ptp(F["x"][:, i_f]) == 0
        yw = F["y"][0, i_f]
        cols = [np.concatenate([F[q][:, i_f], C[q][1:, ic]]) for q in NAMES]
        assert abs(C["y"][0, ic] - F["y"][-1, i_f]) < 1e-9
        for j in range(len(cols[0])):
            rows.append([xt, xg, yw] + [c[j] for c in cols[1:]])
    hdr = "x_target,x_c,y_wall_c,y_c,rho,U,V,p,uu,vv,ww,uv"
    np.savetxt(HERE / "columns_retheta5000.csv", np.array(rows), delimiter=",", header=hdr, comments="", fmt="%.9e")
    print(f"wrote {len(rows)} rows, {len(set(r[0] for r in rows))} columns")
