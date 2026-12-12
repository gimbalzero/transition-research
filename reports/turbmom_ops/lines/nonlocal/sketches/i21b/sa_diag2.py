"""I21b SA grid diagnostic 2 (SCREEN-GRADE): where along x the eta-160 and eta-320 SA solutions diverge."""
import sys, pathlib, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
sys.argv = ["x", "none"]
src = open(HERE / "conv_i21b.py").read().split("model = sys.argv[1]")[0]
ns = {"__file__": str(HERE / "conv_i21b.py")}; exec(compile(src, "c", "exec"), ns)
R, frozen = ns["R"], ns["frozen"]
out = {}
for ny in (160, 320):
    F, uv, kk = ns["hump_field"](1, ny)
    nti = R.inflow_nut(uv[0], F.Uy[0] + F.Vx[0], F.nu, F.eta)
    j = int(np.argmax(nti)); print("ny %d inflow nu_t max %.2e at eta %.4f (uv there %.2e, dU %.2e); n masked %d" % (ny, nti[j], F.eta[j], -uv[0, j], (F.Uy + F.Vx)[0, j], int((nti > F.nu).sum())))
    r = frozen.solve_sa(F, np.where(nti > F.nu, nti, 3 * F.nu), "dirichlet", nbot=np.zeros(len(F.x)), iters=300)
    out[ny] = (F, r)
for xt in (0.60, 0.62, 0.65, 0.68, 0.70, 0.75, 0.80):
    s = []
    for ny in (160, 320):
        F, r = out[ny]; i = int(np.argmin(np.abs(F.x - xt)))
        s.append("ny %d max nu~ %.2e at eta %.4f" % (ny, r["nt"][i].max(), F.eta[np.argmax(r["nt"][i])]))
    print("x %.2f  " % xt + " | ".join(s))
