"""Audition 15 (screen-grade; declared in STATE.md at 0bffac1, details at 322ed22, before this run): a-priori test of the
stress-concavity source (companion (3)). Target length c L_c, L_c = sqrt(max(tau_tot, eps k)/(-tau_tot'')) where tau'' < 0.
c fixed on the hill DNS (Re_H 10595) alone. K1 ZPG BL (Sillero), K2 APG BL (Bobke), K3 separated-layer peaks."""
import io, contextlib, importlib.util
import numpy as np
from scipy.signal import savgol_filter
R = "../../../../../data/"
spec = importlib.util.spec_from_file_location("a13", "a13_Llc.py"); A = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(A)      # a13: columns with L (= L_lc at the peak), lm, for step(D&S), humpA, humpB, hill(10595)

c = float(np.median([p["lm"] / p["L"] for p in A.pts["hill"]]))
print(f"c = median(l_m/L_lc) at the stress peak, hill Re_H 10595, x/H 0.5-4: {c:.3f}  (values {[round(p['lm'] / p['L'], 3) for p in A.pts['hill']]})")

def wall_profile(eta, yplus, Uplus, uvp, kp, eps):
    """eta = y/delta99; wall units. Returns eta grid (0.1-0.6 band mask), l_m, L_c (inf where tau'' >= 0)."""
    g = np.linspace(0, 1.2, 600); h = g[1] - g[0]
    dU = np.gradient(Uplus, yplus)
    tau = np.interp(g, eta, -uvp + dU); k = np.interp(g, eta, kp)
    d99_plus = yplus[np.argmin(abs(eta - 1.0))] / max(eta[np.argmin(abs(eta - 1.0))], 1e-12)
    t2 = savgol_filter(tau, 51, 3, deriv=2, delta=h) / d99_plus ** 2            # d2/dy+2
    lm = np.interp(g, eta, np.sqrt(np.maximum(-uvp, 0)) / np.maximum(np.abs(dU), 1e-12))
    Lc = np.where(t2 < 0, np.sqrt(np.maximum(tau, eps * k) / np.maximum(-t2, 1e-300)), np.inf)
    band = (g >= 0.1) & (g <= 0.6)
    return g[band], lm[band], Lc[band]

for eps in (0.01, 0.001, 0.1):
    print(f"\n===== eps_tau = {eps}{'  (primary)' if eps == 0.01 else ''} =====")
    # K1
    fr_all = []
    print("K1 ZPG BL (Sillero), eta 0.1-0.6: fraction of points with c L_c > 1.2 l_m; median c L_c / l_m")
    for re in (4000, 4500, 5000, 5500, 6000):
        a = np.loadtxt(R + f"bl_zpg_sillero2013/profile_ReTheta_{re}.csv", delimiter=",", skiprows=1)
        g, lm, Lc = wall_profile(a[:, 0], a[:, 1], a[:, 2], a[:, 7], a[:, 8], eps)
        r = c * Lc / lm; raised = r > 1.2; fr_all.append(raised)
        fin = np.isfinite(r)
        print(f"   Re_theta {re}: raised {100 * raised.mean():5.1f}%   active (tau''<0) {100 * fin.mean():5.1f}%   "
              f"median cL_c/l_m over active {np.median(r[fin]) if fin.any() else np.nan:.2f}")
    f1 = np.concatenate(fr_all).mean(); k1 = f1 > 1 / 3
    print(f"   pooled: raised {100 * f1:.1f}% -> K1 {'DIES' if k1 else 'passes'}")
    # K2
    n2 = 0
    print("K2 APG BL (Bobke 2017), last station, eta 0.1-0.6:")
    for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
        d = np.load(R + f"apg_bl_dns/bobke2017_{case}.npz"); j = -1; ix = int(d["idx"][j])
        ut, nu, d99 = d["ut"][ix], d["nu"][ix], d["delta99"][ix]
        y = d["y"][j]; yp = y * ut / nu; Up = d["U"][j] / ut; uvp = d["uv"][j] / ut ** 2; kp = 0.5 * (d["uu"][j] + d["vv"][j] + d["ww"][j]) / ut ** 2
        g, lm, Lc = wall_profile(y / d99, yp, Up, uvp, kp, eps)
        r = c * Lc / lm; fr = (r > 1.2).mean(); n2 += fr > 1 / 3; fin = np.isfinite(r)
        print(f"   {case}: beta {d['beta'][ix]:.2f}  raised {100 * fr:5.1f}%   active {100 * fin.mean():5.1f}%   "
              f"median cL_c/l_m over active {np.median(r[fin]) if fin.any() else np.nan:.2f}")
    k2 = n2 >= 3
    print(f"   cases over 1/3: {n2} of 5 -> K2 {'DIES' if k2 else 'passes'}")
    # K3 (peaks; eps does not enter at the stress peak where tau >> eps k)
    pk = [("WRLES", p) for p in A.pts["humpB"]]
    for nnn in (360, 411):
        d = A.RL.profile(nnn) if hasattr(A, "RL") else None
    import sys; sys.path.insert(0, R + "backstep_le_moin_kim1997"); import read_lmk as RL
    for nnn in (360, 411):
        d = RL.profile(nnn); cc = A.column(d["y_h"], d["U"], d["uv"], d["y_h"]); cc.update(x=d["x_h"]); pk.append(("stepDNS", cc))
    for n in (2, 3, 4, 5, 6):
        d = A.RK.station(5600, n); km = int(np.argmax(d["U"])); y = d["y_H"][: km + 1]
        cc = A.column(y, d["U"][: km + 1], d["uv"][: km + 1], y - y[0]); cc.update(x=d["x_H"]); pk.append(("hill5600", cc))
    low = [(lab, p["x"], c * p["L"] / p["lm"]) for lab, p in pk if np.isfinite(p["L"])]
    f3 = np.mean([q < 1 / 1.2 for _, _, q in low]); k3 = f3 > 1 / 3
    print("K3 separated-layer peaks: c L_lc / l_m (dies where < 0.83)")
    for lab in ("WRLES", "stepDNS", "hill5600"):
        v = [q for l_, _, q in low if l_ == lab]; print(f"   {lab}: n {len(v)}  median {np.median(v):.2f}  range {min(v):.2f}-{max(v):.2f}")
    print(f"   pooled fraction below 1/1.2: {100 * f3:.1f}% -> K3 {'DIES' if k3 else 'passes'}")
    print(f"VERDICT at eps {eps}: K1 {'DIES' if k1 else 'pass'}, K2 {'DIES' if k2 else 'pass'}, K3 {'DIES' if k3 else 'pass'} -> "
          f"{'DIES' if (k1 or k2 or k3) else 'SURVIVES'}")
