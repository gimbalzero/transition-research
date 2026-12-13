"""Build hill_field.npz from the Balakumar periodic-hill DNS (Re_h 2800, M 0.2; NASA TMR file dns-avg.dat).

Input (not committed; gitignored data/sources/balakumar_hill/unz_dns-avg-dat/dns-avg.dat, see README): 16 Tecplot
BLOCK zones of 54 x 351 points (x, wall-normal), variables X,Y,UAVG,VAVG,DAVG,PROD,DISSIP,PRO/DISS,KE,SHEAR.
Neighbouring zones overlap by 4 columns. The last two columns of each zone carry a different PROD (and PRO/DISS),
presumably one-sided derivatives at the block edge; every other variable is identical in the overlap. Rule: for an
overlapping x, the column from the zone in which it is NOT one of the last two columns is kept. The field is periodic
(x = 9 equals x = 0 exactly); x >= 9 is dropped, leaving 800 columns at uniform dx = 0.01125 h.
Output: float32 arrays of shape (800, 351) [x index, wall-normal index]; PRO/DISS is not kept (derived).
Untrusted input is parsed as numbers only. Run from the repository root:
python -I data/periodic_hill_balakumar2015_dns/make_field.py
"""
import hashlib, re, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "sources" / "balakumar_hill" / "unz_dns-avg-dat" / "dns-avg.dat"
NAMES = ["X", "Y", "UAVG", "VAVG", "DAVG", "PROD", "DISSIP", "PRO/DISS", "KE", "SHEAR"]
OUT = {"x": "X", "y": "Y", "U": "UAVG", "V": "VAVG", "rho": "DAVG", "P_k": "PROD", "eps": "DISSIP", "k": "KE",
       "minus_uv": "SHEAR"}


def main():
    raw = SRC.read_text()
    print("source sha256", SRC.name, hashlib.sha256(raw.encode()).hexdigest())
    hdr = raw.split("\n", 1)[0]
    assert [s.strip() for s in hdr.split("=", 1)[1].split(",")] == NAMES, hdr
    zh = re.findall(r'ZONE T="\s*(\d+)\s*", I=\s*(\d+)\s*,\s*J=\s*(\d+)', raw)
    bodies = re.split(r"\n\s*ZONE[^\n]*\n", raw)[1:]
    assert len(zh) == len(bodies) == 16
    cols = {}
    for (t, I, J), body in zip(zh, bodies):
        I, J = int(I), int(J)
        z = np.array(body.split(), dtype=float).reshape(len(NAMES), J, I)
        assert np.ptp(z[0], axis=0).max() == 0.0  # x constant along each wall-normal grid line
        for i in range(I):
            xv = round(float(z[0][0, i]), 6)
            if xv in cols and i >= I - 2:
                continue
            cols[xv] = z[:, :, i]
    xs = np.array(sorted(cols))
    F = np.array([cols[v] for v in xs])  # (nx, nvar, J)
    i9 = int(np.where(np.isclose(xs, 9.0))[0][0])
    assert np.abs(F[i9, 1:] - F[0, 1:]).max() == 0.0
    F = F[:i9]
    assert np.allclose(np.diff(xs[:i9]), 0.01125)
    sub = {k: np.ascontiguousarray(F[:, NAMES.index(v), :]).astype(np.float32) for k, v in OUT.items()}
    p = HERE / "hill_field.npz"
    np.savez_compressed(p, **sub)
    print(f"x {xs[0]:.5f}..{xs[i9-1]:.5f} ({i9} columns); wrote {p.name}: {len(sub)} arrays of shape {sub['x'].shape},"
          f" {p.stat().st_size} bytes, sha256 {hashlib.sha256(p.read_bytes()).hexdigest()}")
    print("arrays:", " ".join(sub))


if __name__ == "__main__":
    sys.exit(main())
