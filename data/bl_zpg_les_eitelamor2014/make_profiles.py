"""Convert the Eitel-Amor, Orlu & Schlatter (2014) ZPG LES profiles to CSV.

Run with python3 -I from the repository root:
    python3 -I data/bl_zpg_les_eitelamor2014/make_profiles.py
Reads the gitignored download data/sources/eitelamor2014_les/x/vel_NNNNN.prof (FAU/KTH database
"profiles zip", Google Drive id 1sE5IARaH53kDkJwKKRMjEIZJxVytBNZj, a tar.gz) and writes
profile_ReTau_NNNN.csv and cases.csv here. Wall units as published; no smoothing.
"""
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "data", "sources", "eitelamor2014_les", "x")
STATIONS = ["%05d" % i for i in range(1000, 12000, 1000)]
HDR = "y_over_d99,y_plus,U_plus,dUdy_plus,uu_plus,vv_plus,ww_plus,uv_plus,k_plus"


def main():
    out = ["file,Re_theta,Re_delta_star,Re_tau,H12,c_f,ny"]
    for s in STATIONS:
        txt = open(os.path.join(SRC, "vel_%s.prof" % s), encoding="latin-1").read()
        num = lambda key: float(re.search(key + r"\s*=\s*([-0-9.eE+]+)", txt).group(1))
        m = dict(Re_theta=num(r"Re_\{\\theta\}"), Re_ds=num(r"Re_\{\\delta\^\*\}"), Re_tau=num(r"Re_\{\\tau\}"),
                 H=num(r"H_\{12\}"), cf=num(r"c_f"))
        a = np.array([l.split() for l in txt.splitlines() if l.strip() and not l.lstrip().startswith("%")],
                     dtype=float)
        # columns: y/d99 y+ U+ urms+ vrms+ wrms+ uv+ prms+ pu+ pv+ S(u) F(u) dU+/dy+ V+
        y_d, yp, U, ur, vr, wr, uv, dU = a[:, 0], a[:, 1], a[:, 2], a[:, 3], a[:, 4], a[:, 5], a[:, 6], a[:, 12]
        k = 0.5 * (ur**2 + vr**2 + wr**2)
        tag = "%04d" % round(m["Re_tau"])
        np.savetxt(os.path.join(HERE, "profile_ReTau_%s.csv" % tag),
                   np.column_stack([y_d, yp, U, dU, ur**2, vr**2, wr**2, uv, k]),
                   fmt="%.8e", delimiter=",", header=HDR, comments="")
        out.append("vel_%s.prof,%.3f,%.3f,%.4f,%.6f,%.9f,%d" % (s, m["Re_theta"], m["Re_ds"], m["Re_tau"], m["H"],
                                                               m["cf"], len(yp)))
        i = np.argmin(abs(y_d - 0.5))
        print("vel_%s: Re_tau %.1f, y+/(y/d99) at 0.5: %.1f" % (s, m["Re_tau"], yp[i] / y_d[i]))
    open(os.path.join(HERE, "cases.csv"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    sys.exit(main())
