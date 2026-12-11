"""Convert the Rkein & Laval (2023) APG TBL DNS profiles (Recherche Data Gouv,
doi:10.57745/FMZ9HP, CC BY 4.0) to CSV.

Run with python3 -I from the repository root:
    python3 -I data/apg_bl_dns_rkein2023/make_profiles.py
Reads data/sources/laval_apg_dns/Profiles_ASCII/*.dat (gitignored; the authors' ASCII export of
TBL-APG-2D-STATISTICS, x-averaged over +-50 grid points = +-6.25 length units) and writes
profile_ReTheta_NNNN.csv, cases.csv and evolution.csv (every 8th streamwise station = every 1.0
length unit). nu = 1/2000 (authors' extract_profiles.py). u_tau and delta99 per profile are taken
from APG_Re8000_Evolution.dat at the profile's X (the profile header rounds u_tau to 4 digits).
"""
import glob
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "data", "sources", "laval_apg_dns", "Profiles_ASCII")
NU = 1.0 / 2000.0
HDR = "y_over_d99,y_plus,U_plus,V_plus,uu_plus,vv_plus,ww_plus,uv_plus,k_plus"


def main():
    ev = np.loadtxt(os.path.join(SRC, "APG_Re8000_Evolution.dat"), skiprows=1)
    X, Ue, ut, d99, d1, beta, th, Rth = ev.T
    Ret = d99 * ut / NU
    sel = slice(0, None, 8)
    np.savetxt(os.path.join(HERE, "evolution.csv"),
               np.column_stack([X, Ue, ut, d99, d1, th, d1 / th, beta, Rth, Ret])[sel],
               fmt="%.6f", delimiter=",", comments="",
               header="X,Ue,u_tau,delta99,delta1,theta,H12,beta,Re_theta,Re_tau")
    out = ["file,Re_theta,X,u_tau,Ue,delta99,delta1,theta,H12,beta,Re_tau,u_tau_header,beta_header,ny"]
    files = sorted(glob.glob(os.path.join(SRC, "APG_Re8000_Profiles_Re_theta_*.dat")),
                   key=lambda f: int(re.search(r"_(\d+)\.dat$", f).group(1)))
    for f in files:
        head = open(f).readline()
        h = dict((k, float(v)) for k, v in re.findall(r"(\w+)=([-0-9.]+)", head))
        j = int(np.argmin(abs(X - h["X"])))
        assert abs(X[j] - h["X"]) < 1e-3, (f, h["X"], X[j])
        a = np.loadtxt(f, skiprows=2)
        yp, U, V, ur, vr, wr, muv = a.T
        dp = d99[j] * ut[j] / NU
        data = np.column_stack([yp / dp, yp, U, V, ur**2, vr**2, wr**2, -muv, 0.5 * (ur**2 + vr**2 + wr**2)])
        tag = "%04d" % round(Rth[j])
        np.savetxt(os.path.join(HERE, "profile_ReTheta_%s.csv" % tag), data, fmt="%.8e", delimiter=",",
                   header=HDR, comments="")
        out.append("profile_ReTheta_%s.csv,%.1f,%.3f,%.6f,%.6f,%.6f,%.6f,%.6f,%.5f,%.4f,%.1f,%.4f,%.2f,%d" % (
            tag, Rth[j], X[j], ut[j], Ue[j], d99[j], d1[j], th[j], d1[j] / th[j], beta[j], dp, h["U_tau"], h["Beta"],
            len(yp)))
        print("Re_theta %.0f: Re_tau %.0f, beta %.2f, y+ max/delta99+ %.2f" % (Rth[j], dp, beta[j], yp[-1] / dp))
    open(os.path.join(HERE, "cases.csv"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    sys.exit(main())
