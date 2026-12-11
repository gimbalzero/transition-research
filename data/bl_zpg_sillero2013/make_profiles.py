"""Convert the Sillero, Jimenez & Moser (2013) ZPG DNS profiles to CSV.

Run with python3 -I from the repository root:
    python3 -I data/bl_zpg_sillero2013/make_profiles.py
Reads the gitignored downloads data/sources/sillero2013_profiles/Re_theta.NNNN.prof
(https://torroja.dmt.upm.es/turbdata/blayers/high_re/profiles/) and writes
profile_ReTheta_NNNN.csv and cases.csv here. No smoothing; wall units as published.
"""
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "data", "sources", "sillero2013_profiles")
CASES = [4000, 4500, 5000, 5500, 6000, 6500]
HDR = "y_over_d99,y_plus,U_plus,dUdy_plus,uu_plus,vv_plus,ww_plus,uv_plus,k_plus"


def read(path):
    txt = open(path, encoding="latin-1").read()
    num = lambda key: float(re.search(key + r"\s*=\s*([-0-9.eE+]+)", txt).group(1))
    meta = dict(u_tau=num(r"u_\{tau\}"), Re_theta=num(r"Re_\{theta\}"), Re_tau=num(r"Re_\{tau\}"),
                delta99=num(r"delta_99"), delta_star=num(r"delta\^\*"), theta=num(r"theta"))
    rows = [l.split() for l in txt.splitlines() if l.strip() and not l.lstrip().startswith("%")]
    a = np.array(rows, dtype=float)
    return meta, a


def main():
    out = ["Re_theta_nominal,Re_theta,Re_tau,u_tau_code,delta99_code,delta_star_code,theta_code,H12,ny"]
    for c in CASES:
        meta, a = read(os.path.join(SRC, "Re_theta.%d.prof" % c))
        # columns: 1 y/d99, 2 y+, 3-5 rms, 6 uv, 9 umed, 18 dumdy
        y_d, yp, ur, vr, wr, uv, U, dU = a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4], a[:, 5], a[:, 8], a[:, 17]
        k = 0.5 * (ur**2 + vr**2 + wr**2)
        data = np.column_stack([y_d, yp, U, dU, ur**2, vr**2, wr**2, uv, k])
        np.savetxt(os.path.join(HERE, "profile_ReTheta_%d.csv" % c), data, fmt="%.8e", delimiter=",",
                   header=HDR, comments="")
        out.append("%d,%.1f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f,%d" % (
            c, meta["Re_theta"], meta["Re_tau"], meta["u_tau"], meta["delta99"], meta["delta_star"],
            meta["theta"], meta["delta_star"] / meta["theta"], len(yp)))
        # identity check: Re_tau = y+ / (y/d99) on the grid
        i = np.argmin(abs(y_d - 0.5))
        print("Re_theta %d: Re_tau %.1f, y+/(y/d99) at y/d99=0.5: %.1f" % (c, meta["Re_tau"], yp[i] / y_d[i]))
    open(os.path.join(HERE, "cases.csv"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    sys.exit(main())
