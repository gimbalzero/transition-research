"""I21b SA grid diagnostic (SCREEN-GRADE): model -uv and nu_t profiles at hump x/c 0.80 on eta grids 160/320/640."""
import sys, pathlib, numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
sys.argv = ["x", "none"]
src = open(HERE / "conv_i21b.py").read().split("model = sys.argv[1]")[0]
ns = {"__file__": str(HERE / "conv_i21b.py")}; exec(compile(src, "c", "exec"), ns)
R, frozen = ns["R"], ns["frozen"]
for ny in (160, 320, 640):
    F, uv, kk = ns["hump_field"](1, ny)
    nti = R.nut_meas(uv[0], F.Uy[0] + F.Vx[0], F.nu)
    r = frozen.solve_sa(F, nti, "dirichlet", nbot=np.zeros(len(F.x)), iters=300)
    i = int(np.argmin(np.abs(F.x - 0.8))); e = F.eta
    uvm = r["nut"][i] * (F.Uy[i] + F.Vx[i]); j = int(np.argmax(np.where(e > 0.002, uvm, -1)))
    jm = int(np.argmax(np.where(e > 0.002, -uv[i], -1)))
    print("ny %d: model peak -uv %.5f at eta %.4f; data peak %.5f at %.4f; nut_model at data peak %.2e; max nu~ in column %.2e at eta %.4f; inflow nu~ max %.2e"
          % (ny, uvm[j], e[j], -uv[i, jm], e[jm], r["nut"][i, jm], r["nt"][i].max(), e[np.argmax(r["nt"][i])], nti.max()))
    for q in (0.005, 0.01, 0.02, 0.04, 0.06, 0.08, 0.1):
        jj = int(np.argmin(np.abs(e - q)))
        print("    eta %.3f  U %.3f  nu~ %.2e  -uv_mod %.5f  -uv_dat %.5f" % (e[jj], F.U[i, jj], r["nt"][i, jj], uvm[jj], -uv[i, jj]))
