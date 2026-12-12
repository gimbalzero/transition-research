"""Audition 17 (screen-grade; declared in STATE.md at dcb98a8 before this run): is class (i) (pointwise thin-layer rules
of order <= 2, l_m = X F) empty on resolved data? Groups a = l_m tau'/tau, b = l_m U''/U', s = l_m^2 tau''/tau
(l_m = sqrt(tau)/|U'|, tau = total shear stress); g = sqrt(|s|) on concave points. Primary: stress peaks (a = 0),
g against b; full: Delaunay in (a, b)."""
import glob, sys
import numpy as np
import sympy as sp
from scipy.signal import savgol_filter
from scipy.interpolate import LinearNDInterpolator
R = "../../../../../data/"
for sub in ("hump_uzun2017_wrles", "periodic_hill_krank2018", "backstep_le_moin_kim1997"):
    sys.path.insert(0, R + sub)
import read_uzun as RU, read_krank as RK, read_lmk as RL

# ---- exact part: dimension matrix, null space, span check ----
names = ["tau", "tau1", "tau2", "U1", "U2"]; D = sp.Matrix([[2, 1, 0, 0, -1], [-2, -2, -2, -1, -1]])   # rows L, T
ns = D.nullspace()
print(f"0. dimension matrix rank {D.rank()}, null space dimension {len(ns)} (5 quantities - 2 dimensions = 3)")
# a = l tau1/tau, b = l U2/U1, s = l^2 tau2/tau with l = tau^(1/2) U1^-1 (exponent vectors over names)
lv = sp.Matrix([sp.Rational(1, 2), 0, 0, -1, 0])
a = lv + sp.Matrix([-1, 1, 0, 0, 0]); b = lv + sp.Matrix([0, 0, 0, -1, 1]); s = 2 * lv + sp.Matrix([-1, 0, 1, 0, 0])
M = sp.Matrix.hstack(a, b, s)
print(f"   D * [a b s] = {list(D * M)} (all 0: dimensionless); rank of [a b s] = {M.rank()} (3: a basis of the null space)")

def fields(y, U, uv, nu, delta, wf):
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
    g = np.linspace(y[0], y[-1], 600); h = g[1] - g[0]; w = max(7, int(round(wf * delta / h)) | 1)
    Ug = np.interp(g, y, U); uvg = np.interp(g, y, uv)
    U1 = savgol_filter(Ug, w, 3, deriv=1, delta=h); U2 = savgol_filter(Ug, w, 3, deriv=2, delta=h)
    tau = -uvg * np.sign(U1) + nu * np.abs(U1)                  # total shear stress in the sense of the strain
    t1 = savgol_filter(tau, w, 3, deriv=1, delta=h) * np.sign(U1); t2 = savgol_filter(tau, w, 3, deriv=2, delta=h)
    U1a = np.abs(U1); U2s = U2 * np.sign(U1)
    with np.errstate(all="ignore"):
        l = np.sqrt(np.maximum(tau, 0)) / U1a
        A = l * t1 / tau; B = l * U2s / U1a; S = l ** 2 * t2 / tau; Rv = tau / (nu * U1a)
    return g, tau, A, B, S, Rv

def wall_set(eta, yplus, U, uv, nu, wf):
    g, tau, A, B, S, Rv = fields(eta, U, uv, nu, 1.0, wf)
    yp = np.interp(g, eta, yplus); m = (yp >= 30) & (g >= 0.1) & (g <= 0.9) & np.isfinite(S) & (tau > 0)
    k = np.argmax(np.where(m, tau, -np.inf)); peak = None
    if m[k] and 0 < k < len(g) - 1 and m[k - 1] and m[k + 1] and tau[k] >= tau[k - 1] and tau[k] >= tau[k + 1]:
        peak = (B[k], S[k])
    return dict(A=A[m], B=B[m], S=S[m], Rv=Rv[m], peak=peak)

def sep_set(y, U, uv, nu, wf):
    o = np.argsort(y); y, U, uv = y[o], U[o], uv[o]
    dU = np.convolve(np.gradient(U, y), [.25, .5, .25], "same"); kmin, kmax = int(np.argmin(U)), int(np.argmax(U))
    dw = (U[kmax] - U[kmin]) / np.max(dU[kmin:kmax + 1]); ypk = y[int(np.argmax(-uv))]
    g, tau, A, B, S, Rv = fields(y, U, uv, nu, dw, wf)
    m = (np.abs(g - ypk) <= dw) & np.isfinite(S) & (tau > 0)
    k = np.argmax(np.where(m, tau, -np.inf))
    return dict(A=A[m], B=B[m], S=S[m], Rv=Rv[m], peak=(B[k], S[k]))

def load(wf):
    W, P = {}, {}
    for re in (4000, 5000, 6000):
        a_ = np.loadtxt(R + f"bl_zpg_sillero2013/profile_ReTheta_{re}.csv", delimiter=",", skiprows=1)
        W[f"ZPG Sillero {re}"] = wall_set(a_[:, 0], a_[:, 1], a_[:, 2], a_[:, 7], 1.0 / a_[:, 1][np.argmin(abs(a_[:, 0] - 1))] * a_[:, 0][np.argmin(abs(a_[:, 0] - 1))], wf)
    for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        d = np.load(R + f"apg_bl_dns/bobke2017_{case}.npz"); bb = d["beta"][d["idx"]]; n = len(bb)
        for j in sorted(set([int(np.argmax(bb))] + list(np.linspace(n // 2, n - 1, 5).astype(int)))):
            ix = int(d["idx"][j]); ut, nu, d99 = d["ut"][ix], d["nu"][ix], d["delta99"][ix]; y = d["y"][j]
            W[f"APG {case} j{j} b{bb[j]:.2f}"] = wall_set(y / d99, y * ut / nu, d["U"][j] / ut, d["uv"][j] / ut ** 2, nu / (ut * d99), wf)
    for f in sorted(glob.glob(R + "apg_kitsios2017/kitsios2017_beta*_x*.dat")):
        hd = open(f).readline(); nu = float(hd.split("nu=")[1].split()[0]); ut = float(hd.split("u_tau=")[1].split()[0]); d99 = float(hd.split("delta99=")[1].split()[0])
        a_ = np.loadtxt(f, comments="#")
        W[f"APG Kitsios {f.split('kitsios2017_')[1][:-4]}"] = wall_set(a_[:, 0] / d99, a_[:, 0] * ut / nu, a_[:, 1] / ut, a_[:, 5] / ut ** 2, nu / (ut * d99), wf)
    for re in (5600, 10595):
        P[f"hill {re}"] = [sep_set(*(lambda d, km: (d["y_H"][: km + 1], d["U"][: km + 1], d["uv"][: km + 1]))(d, int(np.argmax(d["U"]))), 1.0 / re, wf)
                           for d in (RK.station(re, n) for n in (2, 3, 4, 5, 6))]
    C = RU.columns()
    P["hump WRLES"] = [sep_set(C[xt]["y_c"], C[xt]["U"], C[xt]["uv"], 1.0 / 936000, wf) for xt in np.round(np.arange(0.66, 1.101, 0.02), 2)]
    P["step DNS"] = [sep_set(RL.profile(n)["y_h"], RL.profile(n)["U"], RL.profile(n)["uv"], 1.0 / 5100, wf) for n in (360, 411)]
    return W, P

LO, HI = 1 / 1.44, 1.44
for wf in (0.1, 0.05, 0.2):
    print(f"\n========== window {wf} delta{'  (primary)' if wf == 0.1 else ''} ==========")
    W, P = load(wf)
    print("viscous group nu_t/nu, median: wall " + f"{np.median(np.concatenate([w['Rv'] for w in W.values()])):.0f}" + "; " +
          "; ".join(f"{k} {np.median(np.concatenate([c['Rv'] for c in v])):.0f}" for k, v in P.items()))
    # primary: peaks
    wp = np.array([w["peak"] for w in W.values() if w["peak"] is not None and w["peak"][1] < 0])
    print(f"(P) wall-row interior stress peaks (concave): {len(wp)} of {len(W)} rows: " + ", ".join(f"b {p[0]:.2f} g {np.sqrt(-p[1]):.2f}" for p in wp))
    verdictP = {}
    if len(wp) >= 2:
        o = np.argsort(wp[:, 0]); bx, gy = wp[o, 0], np.sqrt(-wp[o, 1])
        for fl, cols in P.items():
            pk = [c["peak"] for c in cols if c["peak"][1] < 0]
            r = [np.sqrt(-s_) / np.interp(b_, bx, gy) for b_, s_ in pk if bx[0] <= b_ <= bx[-1]]
            allp = " ".join(f"(b {b_:.2f}, g {np.sqrt(-s_):.2f})" for b_, s_ in pk)
            if len(r) >= 3:
                med = float(np.median(r)); verdictP[fl] = med
                print(f"   {fl:11}: matched {len(r)}  median g_sep/g_wall {med:.2f}  {'OUTSIDE' if not (LO <= med <= HI) else 'inside'} [0.69, 1.44]   peaks {allp}")
            else:
                print(f"   {fl:11}: matched {len(r)} (< 3): not scored   peaks {allp}")
    # full: Delaunay in (a, b)
    A_ = np.concatenate([w["A"] for w in W.values()]); B_ = np.concatenate([w["B"] for w in W.values()]); S_ = np.concatenate([w["S"] for w in W.values()])
    cv = S_ < 0
    print(f"(F) wall reference points: {len(S_)}, concave {100 * cv.mean():.0f}%")
    G = np.c_[A_[cv], B_[cv]]; sc = G.std(0); f = LinearNDInterpolator(G / sc, np.sqrt(-S_[cv]))
    rng = np.random.default_rng(0); jj = rng.choice(len(G), min(200, len(G)), replace=False); e = []
    for j in jj:
        mm = np.ones(len(G), bool); mm[j] = False
        q = float(LinearNDInterpolator(G[mm] / sc, np.sqrt(-S_[cv][mm]))(*(G[j] / sc)))
        if np.isfinite(q): e.append(abs(q / np.sqrt(-S_[cv][j]) - 1))
    print(f"    leave-one-out error of the wall surface (200 samples): median {np.median(e):.2f}, 90th pct {np.percentile(e, 90):.2f}")
    verdictF = {}
    for fl, cols in P.items():
        a2 = np.concatenate([c["A"] for c in cols]); b2 = np.concatenate([c["B"] for c in cols]); s2 = np.concatenate([c["S"] for c in cols])
        m = s2 < 0; q = f(a2[m] / sc[0], b2[m] / sc[1]); r = np.sqrt(-s2[m]) / q; r = r[np.isfinite(r)]
        if len(r) >= 10:
            med = float(np.median(r)); verdictF[fl] = med
            print(f"   {fl:11}: concave {m.sum()} of {len(s2)}, matched {len(r)}  median {med:.2f}  IQR {np.percentile(r, 25):.2f}-{np.percentile(r, 75):.2f}  {'OUTSIDE' if not (LO <= med <= HI) else 'inside'}")
        else:
            print(f"   {fl:11}: concave {m.sum()} of {len(s2)}, matched {len(r)} (< 10): not scored;  a range {np.nanmin(a2):.2f}..{np.nanmax(a2):.2f}, b range {np.nanmin(b2):.2f}..{np.nanmax(b2):.2f}")
    print(f"    wall (a, b) range among concave points: a {np.min(G[:, 0]):.2f}..{np.max(G[:, 0]):.2f}, b {np.min(G[:, 1]):.2f}..{np.max(G[:, 1]):.2f}")
    if verdictP or verdictF:
        outP = [k for k, v in verdictP.items() if not (LO <= v <= HI)]; inP = [k for k, v in verdictP.items() if LO <= v <= HI]
        outF = [k for k, v in verdictF.items() if not (LO <= v <= HI)]; inF = [k for k, v in verdictF.items() if LO <= v <= HI]
        if verdictP and not inP and (not verdictF or not inF): v = "EMPTY on these data (in the matched region)"
        elif inP or inF: v = "NOT EXCLUDED for " + ", ".join(sorted(set(inP + inF)))
        else: v = "MIXED"
    else:
        v = "SEPARATES (no overlap scored)"
    print(f"VERDICT window {wf}: (P) {verdictP}  (F) {verdictF} -> {v}")
    print("hump vs step peaks (reported): hump " + " ".join(f"({c['peak'][0]:.2f},{np.sqrt(max(-c['peak'][1], 0)):.2f})" for c in P["hump WRLES"])
          + " | step " + " ".join(f"({c['peak'][0]:.2f},{np.sqrt(max(-c['peak'][1], 0)):.2f})" for c in P["step DNS"]))
