"""I21b driver (SCREEN-GRADE): frozen-mean-field SA and k-omega 2006 on the hump (WRLES) and the step (D&S alpha 0).
Declared in ../../STATE.md ("I21b declared"). Paths file-relative. Usage: python run_i21b.py"""
import csv, sys, pathlib, time
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; D = HERE.parents[5] / "data"
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(D / "hump_uzun2017_wrles")); sys.path.insert(0, str(D / "backstep_le_moin_kim1997"))
import frozen, read_uzun, read_lmk  # noqa: E402

MS = (0.1, 0.3, 1.0, 3.0, 10.0)

def nut_meas(uv, dUdy, nu):
    return np.maximum(-uv / np.where(np.abs(dUdy) > 1e-9, dUdy, 1e-9), nu)

# ------------------------------------------------------------ hump
def hump_field(grid):
    cols = read_uzun.columns(); ks = sorted(cols)
    nx_fac, ny = (1, 160) if grid == "A" else (2, 320)
    eta = np.r_[0.0, np.geomspace(5e-6, 0.25, ny - 1)]
    xc = np.array([np.median(cols[k]["x_c"]) for k in ks]); yw = np.array([cols[k]["y_wall_c"][0] for k in ks])
    g = lambda q: np.array([np.interp(eta, cols[k]["d_c"], cols[k][q]) for k in ks])
    U, V, uv = g("U"), g("V"), g("uv"); kk = 0.5 * (g("uu") + g("vv") + g("ww"))
    if nx_fac == 2:
        x2 = np.linspace(xc[0], xc[-1], 2 * len(xc) - 1)
        it = lambda A: np.array([np.interp(x2, xc, A[:, j]) for j in range(A.shape[1])]).T
        U, V, uv, kk, yw, xc = it(U), it(V), it(uv), it(kk), np.interp(x2, xc, yw), x2
    nu = 1 / 936000.0
    F = frozen.Field(xc, eta, U, V, yw, nu, eta[None, :] * np.ones((len(xc), 1)))
    return F, uv, kk

def step_field(grid):
    rows = [r for r in csv.DictReader(l for l in open(D / "backstep_driver1985_profiles" / "profiles_alpha0.csv") if not l.startswith("#"))]
    st = sorted({float(r["x_H"]) for r in rows if 0.0 <= float(r["x_H"]) <= 8.0})
    dx, dy = (0.05, 0.025) if grid == "A" else (0.025, 0.0125)
    eta = np.arange(0.1, 3.0 + 1e-9, dy); x = np.arange(0.0, 8.0 + 1e-9, dx)
    prof = {}
    for xs in st:
        rr = sorted([r for r in rows if float(r["x_H"]) == xs and float(r["y_H"]) <= 3.6], key=lambda r: float(r["y_H"]))
        y = np.array([float(r["y_H"]) for r in rr]); f = lambda q: np.array([float(r[q]) for r in rr])
        U, V, uv, k = f("U"), f("V"), f("uv"), 0.75 * (f("uu") + f("vv"))
        if xs == 0.0:                                     # step face below y = 1: no-slip wall, zero turbulence
            y = np.r_[0.1, 1.0, y]; U = np.r_[0, 0, U]; V = np.r_[0, 0, V]; uv = np.r_[0, 0, uv]; k = np.r_[1e-8, 1e-8, k]
        prof[xs] = [np.interp(eta, y, q) for q in (U, V, uv, k)]
    S_ = np.array(st)
    def fx(q):
        A = np.array([prof[s][q] for s in st]); return np.array([np.interp(x, S_, A[:, j]) for j in range(len(eta))]).T
    U, V, uv, kk = fx(0), fx(1), fx(2), fx(3)
    X, Y = np.meshgrid(x, eta, indexing="ij")
    dist = np.minimum(Y, np.where(Y <= 1.0, np.maximum(X, 1e-6), np.hypot(X, Y - 1.0)))
    F = frozen.Field(x, eta, U, V, np.zeros_like(x), 1 / 36000.0, dist)
    return F, uv, kk, st

def inflow_nut(uv0, dU0, nu, eta=None):
    """Amendment 1: -uv/dU/dy where -uv >= 0.05 of its peak and dU/dy > 0; elsewhere nu (SA inflow then 3 nu).
    Amendment 2: bounded by the attached-layer mixing-length value 0.41 eta sqrt(-uv) (inflow data reduction only)."""
    good = (-uv0 >= 0.05 * np.max(-uv0)) & (dU0 > 0)
    nt = nut_meas(uv0, dU0, nu)
    if eta is not None:
        nt = np.minimum(nt, np.maximum(0.41 * eta * np.sqrt(np.maximum(-uv0, 0.0)), nu))
    return np.where(good, nt, nu)

def peak_ratios(F, res, uv_meas, targets, near):
    out = []
    for xt in targets:
        i = int(np.argmin(np.abs(F.x - xt)))
        sel = F.eta > near
        j = int(np.argmax(np.where(sel, -uv_meas[i], -np.inf)))
        dU = F.Uy[i] + F.Vx[i]
        uvm = res["nut"][i] * dU
        mp = float(np.max(np.where(sel, uvm, -np.inf)))
        DU = F.U[i].max() - F.U[i].min(); dw = DU / np.max(np.abs(F.Uy[i][sel]))
        nm = nut_meas(uv_meas[i, j], dU[j], F.nu)
        out.append(dict(x=F.x[i], uv_meas=-uv_meas[i, j] / DU**2, uv_mod=mp / DU**2, nut_meas=nm / (DU * dw),
                        nut_mod=res["nut"][i, j] / (DU * dw), r=mp / -uv_meas[i, j]))
    return out

def run_case(name, F, uv, kk, targets, near, bcs):
    nu = F.nu
    i0 = 0; k_in = np.maximum(kk[i0], 1e-10)
    nti = inflow_nut(uv[i0], F.Uy[i0] + F.Vx[i0], nu, F.eta)            # amendments 1, 2
    res = {}
    for model in ("komega", "SA"):
        for bc in bcs:
            for m in MS:
                t = time.time()
                if model == "komega":
                    w_in = np.maximum(m * k_in / nti, 1e-3)
                    if bc == "wall":
                        wb = 60 * nu / (frozen.B0 * F.eta[1] ** 2) * np.ones(len(F.x))
                        r = frozen.solve_komega(F, k_in, w_in, "dirichlet", kbot=np.zeros(len(F.x)), wbot=wb)
                    elif bc == "B":
                        kb = np.maximum(kk[:, 0], 1e-10); nb = nut_meas(uv[:, 0], (F.Uy + F.Vx)[:, 0], nu)
                        r = frozen.solve_komega(F, k_in, w_in, "dirichlet", kbot=kb, wbot=np.maximum(kb / nb, 1e-3))
                    else:
                        r = frozen.solve_komega(F, k_in, w_in, "neumann")
                else:
                    n_in = np.where(nti > nu, nti / m, 3 * nu)
                    if bc == "wall":
                        r = frozen.solve_sa(F, n_in, "dirichlet", nbot=np.zeros(len(F.x)))
                    elif bc == "B":
                        r = frozen.solve_sa(F, n_in, "dirichlet", nbot=nut_meas(uv[:, 0], (F.Uy + F.Vx)[:, 0], nu))
                    else:
                        r = frozen.solve_sa(F, n_in, "neumann")
                res[(model, bc, m)] = (peak_ratios(F, r, uv, targets, near), r["iters"], r["change"], time.time() - t)
                print("  [%s %s %s bc %s m %g] its %d ch %.0e %.0fs ratios %s" % (name, F.shape, model, bc, m, r["iters"], r["change"], time.time() - t,
                      " ".join("%.3f" % d["r"] for d in res[(model, bc, m)][0])), flush=True)
    return res

if __name__ == "__main__":
    TH, TS = (0.80, 0.90, 1.00), (3.0, 4.0, 6.0)
    allres = {}
    for grid in ("A", "B"):
        F, uv, kk = hump_field(grid)
        allres[("hump", grid)] = run_case("hump", F, uv, kk, TH, 0.002, ("wall",))
        F, uv, kk, st = step_field(grid)
        allres[("step", grid)] = run_case("step", F, uv, kk, TS, 0.15, ("A", "B"))
        print("grid %s done" % grid, flush=True)
    for flow, tg in (("hump", TH), ("step", TS)):
        print("\n==== %s: model/data of peak -uv (and -uv/dU^2, nu_t/(dU d_w) model | data) by inflow factor m" % flow)
        for key in sorted({k for k in allres[(flow, "A")]}):
            model, bc, m = key
            ra, it_a, ch_a, ta = allres[(flow, "A")][key]; rb, it_b, ch_b, tb = allres[(flow, "B")][key]
            cells = []
            for a, b in zip(ra, rb):
                cells.append("x %.2f: %.2f (B %.2f%s) uv/dU2 %.4f|%.4f nut %.4f|%.4f" % (a["x"], a["r"], b["r"], "" if abs(b["r"] / a["r"] - 1) <= 0.02 else " FLAG", a["uv_mod"], a["uv_meas"], a["nut_mod"], a["nut_meas"]))
            print("  %-6s bc %-4s m %-4g [it %d/%d, ch %.0e/%.0e] " % (model, bc, m, it_a, it_b, ch_a, ch_b) + " ; ".join(cells))
    print("\nVERDICT (declared kill rule, grid A; step bottom A):")
    for model in ("komega", "SA"):
        dead = True; both = False
        for m in MS:
            h = [d["r"] for d in allres[("hump", "A")][(model, "wall", m)][0]][:2]
            s = [d["r"] for d in allres[("step", "A")][(model, "A", m)][0]]
            step_ok = all(abs(v - 1) <= 0.2 for v in s); hump_low = all(v < 0.8 for v in h)
            hump_ok = all(abs(v - 1) <= 0.2 for v in h)
            if step_ok and not hump_low: dead = False
            if not step_ok: dead = dead and True
            both = both or (step_ok and hump_ok)
            print("  %-6s m %-4g hump 0.80/0.90 %s  step 3/4/6 %s  step ok %s  hump<0.8 %s" % (model, m, " ".join("%.2f" % v for v in h), " ".join("%.2f" % v for v in s), step_ok, hump_low))
        any_step = any(all(abs(d["r"] - 1) <= 0.2 for d in allres[("step", "A")][(model, "A", m)][0]) for m in MS)
        print("  -> %s: %s" % (model, "both flows reproduced at some m: failure lies in the mean-flow coupling" if both else
              ("DEAD (hump < 0.8 wherever the step is within +-20%)" if any_step and dead else
               ("step never within +-20% at x/H 3, 4, 6: kill rule not decidable as declared" if not any_step else "survives"))))
    print("\nSECOND READING (step): Le, Moin & Kim peak -uv/dU^2 at x/h 4, 6 (Re_h 5100):",
          " ".join("%.4f" % (-read_lmk.profile(n)["uv"].min() / (read_lmk.profile(n)["U"].max() - read_lmk.profile(n)["U"].min()) ** 2) for n in (360, 411)))
