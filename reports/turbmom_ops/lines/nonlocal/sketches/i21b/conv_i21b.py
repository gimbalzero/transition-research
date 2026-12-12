"""I21b convergence study (SCREEN-GRADE): hump, m = 1, SA and k-omega 2006; eta and xi refined separately.
Usage: python conv_i21b.py MODEL   (MODEL = komega or SA)."""
import sys, time, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import run_i21b as R, frozen, read_uzun  # noqa: E402

def hump_field(nxf, ny, eta_top=0.25, eta1=5e-6):
    cols = read_uzun.columns(); ks = sorted(cols)
    eta = np.r_[0.0, np.geomspace(eta1, eta_top, ny - 1)]
    xc = np.array([np.median(cols[k]["x_c"]) for k in ks]); yw = np.array([cols[k]["y_wall_c"][0] for k in ks])
    g = lambda q: np.array([np.interp(eta, cols[k]["d_c"], cols[k][q]) for k in ks])
    U, V, uv = g("U"), g("V"), g("uv"); kk = 0.5 * (g("uu") + g("vv") + g("ww"))
    if nxf > 1:
        x2 = np.linspace(xc[0], xc[-1], nxf * (len(xc) - 1) + 1)
        it = lambda A: np.array([np.interp(x2, xc, A[:, j]) for j in range(A.shape[1])]).T
        U, V, uv, kk, yw, xc = it(U), it(V), it(uv), it(kk), np.interp(x2, xc, yw), x2
    F = frozen.Field(xc, eta, U, V, yw, 1 / 936000.0, eta[None, :] * np.ones((len(xc), 1)))
    return F, uv, kk

model = sys.argv[1]
for nxf, ny in ((1, 160), (1, 320), (1, 640), (2, 160), (4, 160)):
    t = time.time(); F, uv, kk = hump_field(nxf, ny)
    nti = R.inflow_nut(uv[0], F.Uy[0] + F.Vx[0], F.nu, F.eta); k_in = np.maximum(kk[0], 1e-10)
    if model == "komega":
        wb = 60 * F.nu / (frozen.B0 * F.eta[1] ** 2) * np.ones(len(F.x))
        r = frozen.solve_komega(F, k_in, np.maximum(k_in / nti, 1e-3), "dirichlet", kbot=np.zeros(len(F.x)), wbot=wb)
    else:
        r = frozen.solve_sa(F, np.where(nti > F.nu, nti, 3 * F.nu), "dirichlet", nbot=np.zeros(len(F.x)), iters=400)
    pr = R.peak_ratios(F, r, uv, (0.80, 0.90, 1.00), 0.002)
    print("%-6s xi x%d (nx %d) ny %d: its %d ch %.0e  ratios %s  (%.0fs)" % (model, nxf, len(F.x), ny, r["iters"], r["change"],
          " ".join("%.3f" % d["r"] for d in pr), time.time() - t), flush=True)
