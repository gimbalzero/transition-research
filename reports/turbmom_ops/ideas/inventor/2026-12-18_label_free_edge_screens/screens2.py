"""Inventor screens part 2 (screen-grade): momentum-quiescence Q = |tau|/max|tau| + |tau'|/max|tau'| as the stream detector."""
import sys, csv
import numpy as np
from pathlib import Path
R = Path(sys.argv[1]); D = R / "data"; c = 1.118; kap = 0.401
out = []
def emit(s=""):
    print(s); out.append(s)
emit("S5a  ZPG BL (Schlatter & Orlu DNS): first eta where Q < 1% (tau total, smoothed derivative), U/U_e there, and tau/tau_w at 1.118 d99")
for pth in sorted((D / "bl_dns").glob("vel_*_dns.prof")):
    A = np.array([[float(v) for v in ln.split()] for ln in open(pth) if ln.strip() and not ln.startswith("%")])
    et, Up, uv, dU = A[:, 0], A[:, 2], A[:, 6], A[:, 12]; tau = dU - uv
    m = et > 0.02
    e = np.linspace(0.02, et.max(), 3000); ti = np.interp(e, et, tau)
    k = 25; ts = np.convolve(ti, np.ones(k) / k, mode="same")
    tp = np.gradient(ts, e)
    Q = np.abs(ts) / np.abs(ts).max() + np.abs(tp) / np.abs(tp[(e > 0.05) & (e < 1.5)]).max()
    j = np.where((e > 0.5) & (Q < 0.01))[0]
    eq = e[j[0]] if len(j) else float("nan")
    Ue = Up[-1]
    emit(f"S5a  Re_theta {pth.stem.split('_')[1]}: eta(Q<1%) {eq:.3f}; U/U_e there {np.interp(eq, et, Up)/Ue:.5f}; "
         f"tau/tau_w at 1.118 {np.interp(1.118, et, tau):.4f}; at 1.5 {np.interp(1.5, et, tau):.4f}; eta_max {et.max():.2f}")
emit()
emit("S5b  step (D&S alpha 0), tau proxy = measured -uv: quiescent point q (Q < eps above the -uv peak), U_s = U(q),"
     " e = 1% point toward U_s, LEA anchor a = sign change of the stress below the peak; Y = a + c(e - a);"
     " owner fallback (wall) gives l = kappa H(d, Y - d); and a two-sided reading with a lower quiescent point")
rowsb = [r for r in csv.DictReader(ln for ln in open(D / "backstep_driver1985_profiles" / "profiles_alpha0.csv")
                                   if not ln.startswith("#"))]
for eps in (0.01, 0.05):
    for stn in sorted(set(int(r["station"]) for r in rowsb)):
        rr = [r for r in rowsb if int(r["station"]) == stn]; xH = float(rr[0]["x_H"])
        if xH < 0.5 or xH > 8: continue
        y = np.array([float(r["y_H"]) for r in rr]); U = np.array([float(r["U"]) for r in rr]); uv = np.array([float(r["uv"]) for r in rr])
        o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
        t = -uv; i = int(np.argmax(t)); tp = np.gradient(t, y); dU = np.gradient(U, y)
        lm = float(np.sqrt(t[i]) / abs(dU[i]))
        Q = np.abs(t) / t[i] + np.abs(tp) / np.abs(tp).max()
        jq = np.where((np.arange(len(y)) > i) & (Q < eps))[0]
        if not len(jq):
            emit(f"S5b eps {eps:.2f} x/H {xH:4.1f}: no quiescent point above the peak"); continue
        q = y[jq[0]]; Us = U[jq[0]]
        d = np.abs(U - Us); dm = d[:jq[0]+1].max()
        j = np.where((np.arange(len(y)) > i) & (np.arange(len(y)) <= jq[0]) & (d < 0.01 * dm))[0]
        e = y[j[0]] if len(j) else q
        sc = np.where((np.arange(len(y) - 1) < i) & (np.sign(t[:-1]) != np.sign(t[1:])))[0]
        a = y[sc[-1]] if len(sc) else 0.0
        Y = a + c * (e - a); dd = y[i]
        lA = kap * dd * (Y - dd) / Y
        jl = np.where((np.arange(len(y)) < i) & (Q < eps))[0]
        ql = y[jl[-1]] if len(jl) else None
        if ql is not None:
            Ylo = e - c * (e - ql); Yhi = ql + c * (e - ql)
            b1, b2 = dd - Ylo, Yhi - dd; l2 = kap * b1 * b2 / (b1 + b2)
            s2 = f"lower quiescent {ql:.2f}: two-sided ratio {lm / l2:.2f}"
        else:
            s2 = "no lower quiescent point"
        emit(f"S5b eps {eps:.2f} x/H {xH:4.1f}: peak {dd:.2f}; q {q:.2f} U_s {Us:.3f}; e {e:.2f}; a {a:.2f}; Y {Y:.2f};"
             f" meas/model (wall-owned, LEA edge) {lm / lA:.2f}; {s2}")
Path(sys.argv[2]).write_text("\n".join(out) + "\n")
