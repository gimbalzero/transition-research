"""Audition 30 (frozen at 27c3f55): blind test of l_m/L = c (L = k^(3/2)/eps) on channel, pipe, Couette, ZPG boundary layer
and mixing-layer DNS with tabulated k and eps. Wall readers for Schlatter-Orlu, Sillero and Lee-Moser channel are imported
from validation/turbmom_wall_budget_dns.py (unchanged); the others are read here. Identity: l_m/L = (tau/k)^(3/2)/(P/eps)."""
import importlib.util, os, sys
import numpy as np
import scipy
print(f"python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../../.."))
spec = importlib.util.spec_from_file_location("wb", os.path.join(ROOT, "validation/turbmom_wall_budget_dns.py")); WB = importlib.util.module_from_spec(spec); spec.loader.exec_module(WB)
import a24_common as C
print("label (i): blindness is limited; the log-layer value is textbook (about 0.16), so only points with P/eps away from 1 carry information; reported per class: fraction of scored points with |P/eps - 1| > 0.3 and the l_m/L median on those points alone.")
print("label (ii): d3's statement that Sillero carries no eps was wrong (wall_budget_dns/zpg_sillero has component budgets); d3's verdict stands on its data.")
D = os.path.join(ROOT, "data")
def pt(k, tau, shear, eps):
    ok = (k > 0) & (tau > 0) & (shear > 0) & (eps > 0)
    lm = np.where(ok, np.sqrt(np.abs(tau)) / np.where(shear > 0, shear, 1) * eps / np.where(k > 0, k, 1) ** 1.5, np.nan)
    pe = np.where(ok, tau * shear / np.where(eps > 0, eps, 1), np.nan); tk = np.where(ok, tau / np.where(k > 0, k, 1), np.nan)
    return lm, pe, tk
def wall_station(eta, yplus, k, tau, shear, eta_b, eps_b):
    eps = np.interp(eta, eta_b, eps_b); lm, pe, tk = pt(k, tau, shear, eps)
    reg = (yplus >= 30) & (eta >= 0.1) & (eta <= 0.9); cen = eta > 0.9
    dec = [np.nanmedian(lm[(eta >= a) & (eta < a + 0.1)]) if np.any((eta >= a) & (eta < a + 0.1)) else np.nan for a in np.arange(0, 1.0, 0.1)]
    off = reg & (np.abs(pe - 1) > 0.3) & np.isfinite(lm)
    return dict(offfrac=off.sum() / max((reg & np.isfinite(lm)).sum(), 1), offlm=lm[off], v=np.nanmedian(lm[reg]), pe=np.nanmedian(pe[reg]), tk=np.nanmedian(tk[reg]), centre=np.nanmedian(lm[cen]) if cen.any() else np.nan,
                pe_c=np.nanmedian(pe[cen]) if cen.any() else np.nan, dec=dec)
cls = {k: [] for k in ("channel", "pipe", "Couette", "ZPG BL", "mixing layer")}
for name, mean, terms in WB.lee_moser_cases():
    cls["channel"].append((name, wall_station(*mean, terms[0], terms[1])))
for re_ in (550, 950, 2000):
    p = np.loadtxt(os.path.join(D, f"channel_dns/hoyas_jimenez_Re{re_}.prof"), comments="%"); b = np.loadtxt(os.path.join(D, f"channel_dns/hoyas_jimenez_Re{re_}.bal.kbal"), comments="%")
    k = (p[:, 3] ** 2 + p[:, 4] ** 2 + p[:, 5] ** 2) / 2
    cls["channel"].append((f"Hoyas-Jimenez {re_}", wall_station(p[:, 0], p[:, 1], k, np.abs(p[:, 10]), p[:, 6], b[:, 0], np.abs(b[:, 2]))))
for re_ in (180, 360, 550, 1000):
    a = np.loadtxt(os.path.join(D, f"wall_budget_dns/pipe_el_khoury/pipe_{re_}.dat"), comments="#")
    k = (a[:, 2] ** 2 + a[:, 3] ** 2 + a[:, 4] ** 2) / 2; eps = -(a[:, 7] + a[:, 8] + a[:, 9]) / 2
    cls["pipe"].append((f"El Khoury {re_}", wall_station(a[:, 0], a[:, 1], k, np.abs(a[:, 5]), -a[:, 6], a[:, 0], eps)))
for box in ("020PI", "100PI"):
    pre = os.path.join(D, f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_")
    m = np.loadtxt(pre + "mean_prof.txt", comments="%"); f = np.loadtxt(pre + "vel_fluc_prof.txt", comments="%"); b = np.loadtxt(pre + "RSTE_k_prof.txt", comments="%")
    cls["Couette"].append((f"Lee-Moser Couette 500 {box}", wall_station(m[:, 0], m[:, 1], f[:, 8], np.abs(f[:, 5]), m[:, 3], b[:, 0], np.abs(b[:, 7]))))
for name, mean, terms in list(WB.schlatter_cases()) + list(WB.sillero_cases()):
    cls["ZPG BL"].append((name, wall_station(*mean, terms[0], terms[1])))
for case in ("case1", "case2", "case3"):
    st = C._shl05(case); n = len(st)
    for s in st[n // 2:]:
        f = s["label"]; txt = open(os.path.join(D, f"free_shear_r85/rogers_moser1994_shl05/{case}/{f}")).read().split("---End of Header---", 1)[1]
        a = np.array([[float(v) for v in l.split()[:9]] for l in txt.splitlines() if l.strip() and not l.lstrip().startswith("#")])
        y, U, uv, k, eps = a[:, 0], a[:, 1], a[:, 6], (a[:, 3] + a[:, 4] + a[:, 5]) / 2, np.abs(a[:, 8])
        yo, Uo, uvo = C.orient(y, U, uv, "ml", +1); n_, dw, ypk = C.raw_points_in_window(yo, Uo, uvo)
        sgn = 1 if np.median(np.diff(U)) > 0 else -1
        shear = np.abs(np.gradient(U, y)); tau = -uv * np.sign(np.gradient(U, y))
        lm, pe, tk = pt(k, tau, shear, eps)
        # positions in the oriented frame: oriented y may be mirrored; use distance from the stress peak in the raw frame
        ypk_raw = y[int(np.argmax(np.abs(uv)))]; z = (y - ypk_raw) / dw
        reg = np.abs(z) <= 1; edge = np.abs(z) > 1
        dec = [np.nanmedian(lm[(z >= a) & (z < a + 0.5)]) if np.any((z >= a) & (z < a + 0.5)) else np.nan for a in np.arange(-2.5, 2.5, 0.5)]
        off = reg & (np.abs(pe - 1) > 0.3) & np.isfinite(lm)
        cls["mixing layer"].append((f"RM94 {case} {f}", dict(offfrac=off.sum() / max((reg & np.isfinite(lm)).sum(), 1), offlm=lm[off], v=np.nanmedian(lm[reg]), pe=np.nanmedian(pe[reg]), tk=np.nanmedian(tk[reg]),
                                     centre=np.nanmedian(lm[edge]), pe_c=np.nanmedian(pe[edge]), dec=dec)))
print("Station values (region: wall y+ >= 30, 0.1 <= y/delta <= 0.9; mixing layer |y - y_pk| <= delta_omega):")
res = {}
for c, sts in cls.items():
    v = np.array([s["v"] for _, s in sts])
    spread = (np.nanmax(v) / np.nanmin(v)) if len(v) < 4 else np.nanpercentile(v, 75) / np.nanpercentile(v, 25)
    med = float(np.nanmedian(v)); res[c] = (med, spread)
    for nm, s in sts:
        print(f"   {c:13} {nm:32} l_m/L {s['v']:.3f}  P/eps {s['pe']:.2f}  -uv/k {s['tk']:.3f}  (tau/k)^1.5/(P/eps) {s['tk'] ** 1.5 / s['pe']:.3f}  | centre/edge l_m/L {s['centre']:.3f} P/eps {s['pe_c']:.2f}")
    dec = np.nanmedian(np.array([s["dec"] for _, s in sts], dtype=float), axis=0)
    lab = "y/delta deciles 0-0.1 .. 0.9-1.0" if c != "mixing layer" else "(y - y_pk)/delta_omega bins -2.5 .. 2.5 step 0.5"
    print(f"   {c:13} CLASS median l_m/L {med:.3f}  spread {spread:.2f}  P/eps {np.nanmedian([s['pe'] for _, s in sts]):.2f}  -uv/k {np.nanmedian([s['tk'] for _, s in sts]):.3f}")
    allo = np.concatenate([s["offlm"] for _, s in sts]); fr = np.mean([s["offfrac"] for _, s in sts])
    print(f"   {c:13} off-equilibrium (|P/eps - 1| > 0.3): mean fraction of scored points {fr:.2f}; l_m/L median on those points {np.nanmedian(allo) if len(allo) else np.nan:.3f} (n {len(allo)})")
    print(f"   {c:13} by {lab}: " + " ".join(f"{d:.3f}" for d in dec))
inside = all(0.12 <= m <= 0.16 for m, _ in res.values()); out = [c for c, (m, _) in res.items() if not (0.10 <= m <= 0.18)]
wide = [c for c, (_, s) in res.items() if s > 1.5]
v = "REFUTED (" + ", ".join(([f"outside 0.10-0.18: {out}"] if out else []) + ([f"spread > 1.5: {wide}"] if wide else [])) + ")" if (out or wide) else ("SUPPORTED (every class median in 0.12-0.16)" if inside else "undecided (a class median in 0.10-0.12 or 0.16-0.18)")
print(f"\nFROZEN-RULE REPORT: class medians " + ", ".join(f"{c} {m:.3f} (spread {s:.2f})" for c, (m, s) in res.items()) + f" -> {v}")
