"""Convert the Delft DU-BLF planar PIV profiles (Knoop, Hassanein & Baars 2025; 4TU dataset
doi:10.4121/d0af5e8b-6bde-4c02-a165-c752b5ab435a, CC BY 4.0) to CSV in wall units.

Run with python3 -I from the repository root:
    python3 -I data/bl_zpg_piv_knoop2025/make_profiles.py
Reads data/sources/delft_tbl_2023/PIV/U{05,10,15,20}/EXPparam.mat (gitignored) and writes
profile_U{05,...}.csv and cases.csv. delta99 is recomputed here as the first height where
Ubar = 0.99 Uinf (linear interpolation); the file's own `delta` is kept as delta_file.
No smoothing or filtering is applied.
"""
import os
import sys

import numpy as np
import scipy.io

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "data", "sources", "delft_tbl_2023", "PIV")
CASES = ["U05", "U10", "U15", "U20"]
HDR = "y_over_d99,y_plus,U_plus,uu_plus,vv_plus,uv_plus,y_m,U_ms"


def delta99(y, U, Uinf):
    i = np.argmax(U >= 0.99 * Uinf)
    return y[i - 1] + (0.99 * Uinf - U[i - 1]) * (y[i] - y[i - 1]) / (U[i] - U[i - 1])


def main():
    out = ["case,Uinf_ms,u_tau_ms,nu_m2s,delta99_m,delta_file_m,delta_star_m,theta_m,H12,Re_tau_d99,"
           "Re_tau_file,Re_theta,y_plus_first,n"]
    for c in CASES:
        d = scipy.io.loadmat(os.path.join(SRC, c, "EXPparam.mat"), squeeze_me=True)
        nu = float(d["mu"]) / float(d["rho"])
        ut, Uinf = float(d["Utau"]), float(d["Uinf"])
        y, U, uu, vv, uv = (np.asarray(d[k], float) for k in ("y", "Ubar", "uu", "vv", "uv"))
        d99 = delta99(y, U, Uinf)
        data = np.column_stack([y / d99, y * ut / nu, U / ut, uu / ut**2, vv / ut**2, uv / ut**2, y, U])
        np.savetxt(os.path.join(HERE, "profile_%s.csv" % c), data, fmt="%.8e", delimiter=",", header=HDR,
                   comments="")
        out.append("%s,%.5f,%.6f,%.6e,%.6f,%.6f,%.6f,%.6f,%.5f,%.1f,%.1f,%.1f,%.2f,%d" % (
            c, Uinf, ut, nu, d99, float(d["delta"]), float(d["deltastar"]), float(d["theta"]), float(d["H"]),
            ut * d99 / nu, ut * float(d["delta"]) / nu, Uinf * float(d["theta"]) / nu, y[0] * ut / nu, len(y)))
        print("%s: Re_tau(d99) %.0f, delta99/delta_file %.4f" % (c, ut * d99 / nu, d99 / float(d["delta"])))
    open(os.path.join(HERE, "cases.csv"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    sys.exit(main())
