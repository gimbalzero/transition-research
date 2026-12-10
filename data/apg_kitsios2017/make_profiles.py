"""Extract three profile stations per case from the Kitsios et al. (2017) APG TBL DNS statistics (Monash figshare,
doi 10.26180/5d1f2b59e66ea, CC BY 4.0). Source files (not committed, data/sources/ is gitignored):
  data/sources/kitsios2017/mildAPG_Beta1.dat, strongAPG_Beta39.dat  (columns x y U V uu vv ww uv uw vw; nu 0.000285714)
Run (the source files are untrusted downloads):  python3 -I data/apg_kitsios2017/make_profiles.py
Writes kitsios2017_<case>_x<x>.dat (y U uu vv ww uv in source units) and stations.dat (meta per station).
U_e = max over the profile of U (edge); delta99 = first y with U >= 0.99 U_e; u_tau = sqrt(nu dU/dy|_w) from the first
off-wall point (linear); beta = -(delta*/u_tau^2) U_e dU_e/dx with dU_e/dx by central differences over +-5 stations.
"""
import numpy as np
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "data" / "sources" / "kitsios2017"
NU = 0.000285714
rows = []
for case, fn in (("beta1", "mildAPG_Beta1.dat"), ("beta39", "strongAPG_Beta39.dat")):
    a = np.loadtxt(SRC / fn, skiprows=3)
    xs = np.unique(a[:, 0])
    ny = int((a[:, 0] == xs[0]).sum())
    A = a.reshape(len(xs), ny, 10)
    Ue = A[:, :, 2].max(axis=1)
    dUe = np.gradient(Ue, xs)
    dUe5 = np.array([(Ue[min(i + 5, len(xs) - 1)] - Ue[max(i - 5, 0)]) / (xs[min(i + 5, len(xs) - 1)] - xs[max(i - 5, 0)])
                     for i in range(len(xs))])
    for frac in (0.25, 0.5, 0.75):
        i = int(round(frac * (len(xs) - 1)))
        y, U = A[i, :, 1], A[i, :, 2]
        ue = Ue[i]
        d99 = float(y[np.argmax(U >= 0.99 * ue)])
        inside = y <= y[np.argmax(U)]
        ds = float(np.trapezoid((1 - U / ue)[inside], y[inside]))
        th = float(np.trapezoid((U / ue * (1 - U / ue))[inside], y[inside]))
        ut = float(np.sqrt(NU * U[1] / y[1]))
        beta = -ds / ut**2 * ue * dUe5[i]
        rows.append((case, xs[i], ut, d99, ds, th, ue * th / NU, beta, ue))
        np.savetxt(HERE / f"kitsios2017_{case}_x{xs[i]:.1f}.dat", A[i][:, [1, 2, 4, 5, 6, 7]],
                   header=f"Kitsios et al. 2017 {case} x={xs[i]:.4f} nu={NU} u_tau={ut:.6e} delta99={d99:.5f}\n"
                          "y U uu vv ww uv (source units, density 1)", fmt="%.10e")
with open(HERE / "stations.dat", "w") as f:
    f.write("# case x u_tau delta99 delta_star theta Re_theta beta(+-5 stations) U_e\n")
    for r in rows:
        f.write(f"{r[0]} {r[1]:.4f} {r[2]:.6e} {r[3]:.5f} {r[4]:.5f} {r[5]:.5f} {r[6]:.1f} {r[7]:.2f} {r[8]:.5f}\n")
print(open(HERE / "stations.dat").read())
