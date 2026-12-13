"""I23b (SCREEN-GRADE; declared c3f9efe in ../../STATE.md): normalisation robustness of I23. One run: python i23b.py > i23b.out
Reuses the I23 loaders (definitions part of i23.py, executed without its report section)."""
import pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
src = (HERE / "i23.py").read_text(); exec(compile(src.split('print("I23: v\'2 budgets')[0], "i23_defs", "exec"))

def frame(y, U, uv, vv, bud):          # replaces the I23 frame: same peak and window, more lengths
    o = np.argsort(y); y, U, uv, vv = y[o], U[o], uv[o], vv[o]; bud = {k: v[o] for k, v in bud.items()}
    jm = int(np.argmin(U)); sel = np.arange(len(y)) >= jm
    DU = U.max() - U.min(); Uy = np.gradient(U, y); jg = int(np.argmax(np.where(sel, np.abs(Uy), -np.inf))); dw = DU / abs(Uy[jg])
    jp = int(np.argmax(np.where(sel, -uv, -np.inf))); yp = y[jp]; half = -uv[jp] / 2
    lo = [y[jp] - y[j] for j in range(jp, jm - 1, -1) if -uv[j] <= half][:1]
    hi = [y[j] - y[jp] for j in range(jp, len(y)) if -uv[j] <= half][:1]
    lh = float(np.mean(lo + hi)) if (lo or hi) else np.nan
    yy = np.linspace(yp - 0.1 * dw, yp + 0.1 * dw, 41); yy = yy[(yy >= y[0]) & (yy <= y[-1])]
    m = lambda a: float(np.mean(np.interp(yy, y, a)))
    t = {k: m(v) for k, v in bud.items()}
    return dict(t=t, DU=DU, dw=dw, lh=lh, Sp=abs(m(Uy)), Smax=abs(Uy[jg]), vv=m(vv), yp=yp, ygrad=y[jg],
                Umax=U.max(), Umin=U.min(), yUmax=y[int(np.argmax(U))], yUmin=y[jm])

rows = []
for s, nnn in ((0.64, 360), (0.96, 411)):
    st = lmk(nnn); st["xsep_dist"] = st["x"]                                 # LMK separation at x = 0
    for cn, fn in (("curved step LES", curved), ("periodic hill LES", hill)):
        c = fn(s)
        if cn == "curved step LES":
            w = read_cbfs.wall(); neg = w["x"][w["tau_w"] < 0]; c["xsep_dist"] = c["x"] - float(neg.min())
        else:
            log = open(D / "periodic_hill_les_temmerman_budgets" / "make_columns.log").read()
            c["xsep_dist"] = c["x"] - float(log.split("x_sep ")[1].split()[0])
        rows.append((s, cn, c, st))

print("I23b: (a) what delta_omega measures")
seen = set()
for s, cn, c, st in rows:
    for name, f in ((cn, c), ("LMK step", st)):
        if (name, s) in seen: continue
        seen.add((name, s))
        inside = abs(f["ygrad"] - f["yp"]) <= f["dw"]
        print("  s %.2f %-18s y_peak %.3f  y(max|Uy|) %.3f  offset %+.2f d_w  [%s]  Umax %.3f @%.3f  Umin %+.3f @%.3f  dU %.3f  d_w %.3f  l_h %.3f  x-x_sep %.2f  S_p %.3f  S_max %.3f"
              % (s, name, f["yp"], f["ygrad"], (f["ygrad"] - f["yp"]) / f["dw"], "in layer" if inside else "FLAG: outside +-1 d_w",
                 f["Umax"], f["yUmax"], f["Umin"], f["yUmin"], f["DU"], f["dw"], f["lh"], f["xsep_dist"], f["Sp"], f["Smax"]))

def norms(f):
    Pi, tau = f["t"]["Pi"], f["vv"] / f["t"]["eps"]
    return dict(Pi_raw=Pi / f["DU"]**3, Pi_L1=Pi * f["dw"] / f["DU"]**3, Pi_L2=Pi * f["lh"] / f["DU"]**3, Pi_L3=Pi * f["xsep_dist"] / f["DU"]**3,
                Pi_L4=Pi / (f["DU"]**2 * f["Sp"]), tau_L1=tau * f["Smax"], tau_L2=tau * f["DU"] / f["lh"], tau_L3=tau * f["DU"] / f["xsep_dist"], tau_L4=tau * f["Sp"])

print("\n(b) crest/step ratios (Pi_raw is per dU^3/(h or H), no length)")
keys = ("Pi_raw", "Pi_L1", "Pi_L2", "Pi_L3", "Pi_L4", "tau_L1", "tau_L2", "tau_L3", "tau_L4")
print("  %-28s " % "pair" + " ".join("%8s" % k for k in keys))
R = {k: [] for k in keys}
for s, cn, c, st in rows:
    nc, ns = norms(c), norms(st)
    r = {k: nc[k] / ns[k] for k in keys}
    for k in keys: R[k].append(r[k])
    print("  %-28s " % ("%s s %.2f" % (cn, s)) + " ".join("%8.2f" % r[k] for k in keys))
    print("  %-28s " % "   values crest | step" + "  ".join("%s %.3g|%.3g" % (k, nc[k], ns[k]) for k in ("Pi_L4", "tau_L4")))
lo, hi = 1 / 1.3, 1.3
med = float(np.median(R["tau_L4"])); anyin = any(lo <= v <= hi for v in R["tau_L4"])
print("\nRULES")
print("  residence time (L4): ratios %s, median %.2f -> %s" % (" ".join("%.2f" % v for v in R["tau_L4"]), med,
      "WITHDRAWN (median within 1.3 of unity)" if lo <= med <= hi else ("stands, NOT ROBUST (a single ratio within 1.3)" if anyin else "STANDS (all four outside 1.3)")))
p = R["Pi_L4"]
print("  H-Pi (L4): ratios %s -> %s" % (" ".join("%.2f" % v for v in p), "kill REOPENED (all >= 1.2)" if all(v >= 1.2 for v in p) else
      ("kill STANDS (all <= 1.0)" if all(v <= 1.0 for v in p) else "NORMALISATION-DEPENDENT (I23 kill downgraded)")))
print("(c) Re_h 5100 (LMK) vs Re_H 13700 (curved step) and Re_h 10595 (hill); crest eps22 is the budget remainder; LMK Pi not split.")
