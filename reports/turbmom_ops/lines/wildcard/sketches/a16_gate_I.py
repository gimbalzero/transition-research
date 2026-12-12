"""Audition 16 = I22 gate test (screen-grade; declared in STATE.md at dfb8eaf before this run).
I = -l^2 d2|Omega|/dy2 / |Omega|, |Omega| = |dU/dy|, l = |uv|/(sqrt(k)|dU/dy|) (k-omega omega matched to the measured nu_t).
Thin-layer derivatives on 600 uniform points in y/delta, Savitzky-Golay cubic, window 0.1 delta."""
import csv, sys
import numpy as np
from scipy.signal import savgol_filter
R = "../../../../../data/"
for sub in ("hump_uzun2017_wrles", "periodic_hill_krank2018", "backstep_le_moin_kim1997"):
    sys.path.insert(0, R + sub)
import read_uzun as RU, read_krank as RK, read_lmk as RL
ld = lambda p, **kw: np.loadtxt(p, comments=kw.pop("comments", "%"), **kw)

def gate(y, U, k, uv, delta, n=600):
    o = np.argsort(y); y, U, k, uv = y[o], U[o], k[o], uv[o]
    g = np.linspace(y[0], y[-1], n); h = g[1] - g[0]
    w = max(5, int(round(0.1 * delta / h)) | 1)
    Ug = np.interp(g, y, U); kg = np.interp(g, y, k); uvg = np.interp(g, y, uv)
    S = savgol_filter(Ug, w, 3, deriv=1, delta=h); Om = np.abs(S)
    Om2 = savgol_filter(Om, w, 3, deriv=2, delta=h)
    l = np.abs(uvg) / (np.sqrt(np.maximum(kg, 1e-30)) * np.maximum(Om, 1e-30))
    I = -l ** 2 * Om2 / np.maximum(Om, 1e-30)
    return g, I, l, Om, uvg

def wall_max(g, I, yplus_of_g, eta_of_g):
    m = (yplus_of_g >= 30) & (eta_of_g <= 1.0)
    return float(np.max(I[m])), float(g[m][np.argmax(I[m])])

rows = []
# channel
for re in (550, 2000):
    a = ld(R + f"channel_dns/hoyas_jimenez_Re{re}.prof"); y = a[:, 0]; k = 0.5 * (a[:, 3] ** 2 + a[:, 4] ** 2 + a[:, 5] ** 2)
    g, I, *_ = gate(y, a[:, 2], k, a[:, 10], 1.0); yp = np.interp(g, a[:, 0], a[:, 1])
    rows.append((f"channel HJ{re}", *wall_max(g, I, yp, g)))
# Couette
V = ld(R + "couette_dns_lee_moser2018/LM_Couette_R0500_100PI_vel_fluc_prof.txt"); M = ld(R + "couette_dns_lee_moser2018/LM_Couette_R0500_100PI_mean_prof.txt")
U = np.interp(V[:, 0], M[:, 0], M[:, 2]); g, I, *_ = gate(V[:, 0], U, V[:, 8], V[:, 5], 1.0)
rows.append(("Couette LM500", *wall_max(g, I, np.interp(g, V[:, 0], V[:, 1]), g)))
# ZPG
for re in (2000, 3030):
    a = ld(R + f"bl_dns/vel_{re}_dns.prof"); k = 0.5 * (a[:, 3] ** 2 + a[:, 4] ** 2 + a[:, 5] ** 2)
    g, I, *_ = gate(a[:, 0], a[:, 2], k, a[:, 6], 1.0); rows.append((f"ZPG Schlatter {re}", *wall_max(g, I, np.interp(g, a[:, 0], a[:, 1]), g)))
for re in (4000, 6000):
    a = np.loadtxt(R + f"bl_zpg_sillero2013/profile_ReTheta_{re}.csv", delimiter=",", skiprows=1)
    g, I, *_ = gate(a[:, 0], a[:, 2], a[:, 8], a[:, 7], 1.0); rows.append((f"ZPG Sillero {re}", *wall_max(g, I, np.interp(g, a[:, 0], a[:, 1]), g)))
# APG Bobke (two stations by beta), and G3
zs = np.loadtxt(R + "bl_zpg_sillero2013/profile_ReTheta_4000.csv", delimiter=",", skiprows=1)
zl = np.sqrt(np.maximum(-zs[:, 7], 0)) / np.maximum(np.abs(zs[:, 3]), 1e-30) / (zs[:, 1][np.argmin(abs(zs[:, 0] - 1))] / zs[:, 0][np.argmin(abs(zs[:, 0] - 1))])
g3 = []
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    d = np.load(R + f"apg_bl_dns/bobke2017_{case}.npz"); b = d["beta"][d["idx"]]; nst = len(b)
    js = {"max beta": int(np.argmax(b))}
    sec = np.arange(nst // 2, nst); js["2nd-half median beta"] = int(sec[np.argmin(abs(b[sec] - np.median(b[sec])))])
    for lab, j in js.items():
        ix = int(d["idx"][j]); ut, nu, d99 = d["ut"][ix], d["nu"][ix], d["delta99"][ix]
        y = d["y"][j]; k = 0.5 * (d["uu"][j] + d["vv"][j] + d["ww"][j])
        g, I, l, Om, uvg = gate(y / d99, d["U"][j], k, d["uv"][j], 1.0)
        rows.append((f"APG {case} {lab} (beta {b[j]:.2f})", *wall_max(g, I, g * d99 * ut / nu, g)))
        m = (g * d99 * ut / nu >= 30) & (g >= 0.1) & (g <= 0.9) & (I > 0)
        if m.any():
            lm = np.sqrt(np.abs(uvg[m])) / Om[m] / 1.0          # in units of delta99 (y scaled by d99)
            ref = np.interp(g[m], zs[:, 0], zl)
            g3.append((f"{case} {lab}", m.sum(), float(np.median(lm / ref))))
# Kitsios
for f in sorted(__import__("glob").glob(R + "apg_kitsios2017/kitsios2017_beta*_x*.dat")):
    head = open(f).readline(); nu = float(head.split("nu=")[1].split()[0]); ut = float(head.split("u_tau=")[1].split()[0]); d99 = float(head.split("delta99=")[1].split()[0])
    a = np.loadtxt(f, comments="#"); k = 0.5 * (a[:, 2] + a[:, 3] + a[:, 4])
    g, I, *_ = gate(a[:, 0] / d99, a[:, 1], k, a[:, 5], 1.0)
    rows.append((f"APG Kitsios {f.split('/')[-1][11:-4]}", *wall_max(g, I, g * d99 * ut / nu, g)))

def sep_col(y, U, k, uv):
    o = np.argsort(y); y, U, k, uv = y[o], U[o], k[o], uv[o]
    dU = np.convolve(np.gradient(U, y), [.25, .5, .25], "same"); kmin, kmax = int(np.argmin(U)), int(np.argmax(U))
    DU = U[kmax] - U[kmin]; dw = DU / np.max(dU[kmin:kmax + 1]); ypk = y[int(np.argmax(-uv))]
    g, I, *_ = gate(y, U, k, uv, dw)
    m = np.abs(g - ypk) <= dw
    return float(np.max(I[m]))
sep = {"hump WRLES": [], "step DNS": [], "hill 5600": [], "hill 10595": []}
C = RU.columns()
for xt in np.round(np.arange(0.70, 0.851, 0.01), 2):
    c = C[xt]; sep["hump WRLES"].append((xt, sep_col(c["y_c"], c["U"], 0.5 * (c["uu"] + c["vv"] + c["ww"]), c["uv"])))
for nnn in (360, 411):
    d = RL.profile(nnn); sep["step DNS"].append((d["x_h"], sep_col(d["y_h"], d["U"], 0.5 * (d["urms"] ** 2 + d["vrms"] ** 2 + d["wrms"] ** 2), d["uv"])))
for re in (5600, 10595):
    for n in (2, 3, 4, 5, 6):
        d = RK.station(re, n); km = int(np.argmax(d["U"]))
        sep[f"hill {re}"].append((d["x_H"], sep_col(d["y_H"][: km + 1], d["U"][: km + 1], d["k"][: km + 1], d["uv"][: km + 1])))
print("separated columns, column-max I within +-delta_omega of the stress peak:")
for f, v in sep.items():
    print(f"  {f:10}: " + " ".join(f"{x}:{q:.2f}" for x, q in v) + f"   median {np.median([q for _, q in v]):.2f}  min {min(q for _, q in v):.2f}")
Ihmin = min(q for _, q in sep["hump WRLES"]); Ihmed = np.median([q for _, q in sep["hump WRLES"]])
print(f"\nwall rows, max I for y+ >= 30, eta <= 1 (G1 threshold I_h,min = {Ihmin:.2f}):")
g1 = False
for lab, mx, at in rows:
    hit = mx >= Ihmin; g1 |= hit
    print(f"  {lab:42}: max I {mx:7.2f} at eta {at:.2f}  {'REACHES the hump' if hit else ''}")
stmed = np.median([q for _, q in sep["step DNS"]]); g2 = stmed >= Ihmed
print(f"\nG2: step DNS median column-max I {stmed:.2f} vs hump median {Ihmed:.2f} -> {'step as large: DIES' if g2 else 'step smaller'}")
print("\nG3 (reported): APG points with I > 0 (y+>=30, eta 0.1-0.9): median (l_m/d99)_APG / (l_m/d99)_ZPG(Sillero 4000)")
for lab, n, r in g3: print(f"  {lab:30}: n {n:3d}  ratio {r:.2f}")
print(f"\nVERDICT (declared rule): G1 {'DIES' if g1 else 'pass'}, G2 {'DIES' if g2 else 'pass'} -> {'DIES' if (g1 or g2) else 'SURVIVES'} (screen-grade)")
