"""Build bump2M_subset.npz from the Uzun & Malik Gaussian (Boeing speed) bump DNS at Re_L = 2 million (NASA TMR file
SpeedBump-ReL-2M-Statistics.dat; not committed, gitignored data/sources/speedbump_uzun/, see README).
Source: one ordered BLOCK zone, I = 15146 streamwise x J = 384 wall-normal points, double precision, variables
x/L, y/L, rho/rho_inf, U/U_inf, V/U_inf, p/p_inf, uu, vv, ww, uv (over U_inf^2). Grid lines j are vertical (checked).
Subset: x/L in [-0.2, 0.7], every 8th streamwise point; wall-normal points j = 0..339 (wall to about 0.12-0.2 L above
it, above the shear layer and recirculation). Stored as float32, shape (n_x, 340) [x index, wall-normal index].
Untrusted input is parsed as numbers only. Run from the repository root:
python -I data/gaussian_bump_uzun_malik_dns/make_subset.py
"""
import hashlib, re, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "sources" / "speedbump_uzun" / "unz" / "SpeedBump-ReL-2M-Statistics.dat"
X0, X1, XSTRIDE, JMAX = -0.2, 0.7, 8, 340
OUT = ["x", "y", "rho", "U", "V", "p", "uu", "vv", "ww", "uv"]


def main():
    raw = SRC.read_bytes()
    print("source sha256", SRC.name, hashlib.sha256(raw).hexdigest())
    head = raw[:3000].decode("latin-1")
    names = re.findall(r'"([^"]*)"', head[head.upper().index("VARIABLES"):head.index("ZONE")])
    assert names == ["x/L", "y/L", "rho/rho_inf", "U/U_inf", "V/U_inf", "p/p_inf", "uu/U_inf^2", "vv/U_inf^2",
                     "ww/U_inf^2", "uv/U_inf^2"], names
    I = int(re.search(r"\bI=\s*(\d+)", head).group(1)); J = int(re.search(r"\bJ=\s*(\d+)", head).group(1))
    m = re.search(r"DATAPACKING=BLOCK\s*\n(\s*DT=\([^)]*\)\s*\n)?", head)
    a = np.array(raw[m.end():].split(), dtype=float)
    assert a.size == len(names) * I * J
    a = a.reshape(len(names), J, I)
    assert np.ptp(a[0], axis=0).max() == 0.0
    xs = a[0][0]
    ii = np.where((xs >= X0) & (xs <= X1))[0][::XSTRIDE]
    sub = {k: np.ascontiguousarray(a[q][:JMAX, ii].T).astype(np.float32) for q, k in enumerate(OUT)}
    p = HERE / "bump2M_subset.npz"
    np.savez_compressed(p, **sub)
    print(f"I {I} J {J}; x {xs[ii[0]]:.5f}..{xs[ii[-1]]:.5f}, {ii.size} columns (source i {ii[0]}..{ii[-1]} step {XSTRIDE}); j 0..{JMAX - 1}")
    print(f"wrote {p.name}: {len(sub)} arrays of shape {sub['x'].shape}, {p.stat().st_size} bytes, "
          f"sha256 {hashlib.sha256(p.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    sys.exit(main())
