"""Task B: is the thin-bubble slow tier a property of the growth measure? Rule frozen in PREDICTIONS.md (Task B).
SCREEN-GRADE. Usage: OMP_NUM_THREADS=1 python -I task_b.py"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import profiles as P
G_l, G_om, TH = 0.007767, 0.059284, 0.2251
from scipy.special import erf
eta = np.linspace(-6, 6, 20001); u = 0.5 * (1 + erf(eta)); th = np.trapezoid(u * (1 - u), eta); dom = 1 / (np.gradient(u, eta).max())
print(f"erf reference theta_ml/delta_om = {th/dom:.4f} (frozen 0.2251)")

def meas(y, U, uv):
    s = np.abs(np.gradient(U, y)); i = int(np.argmax(-uv))
    lpk = np.sqrt(-uv[i]) / s[i]
    jlo = int(np.argmin(U[:i + 1])); jhi = i + int(np.argmax(U[i:]))
    Ulo, Uhi = U[jlo], U[jhi]; dU = Uhi - Ulo; Uc = 0.5 * (Uhi + Ulo)
    seg = slice(jlo, jhi + 1)
    dom = dU / s[seg].max()
    th = np.trapezoid((U[seg] - Ulo) * (Uhi - U[seg]) / dU ** 2, y[seg])
    return lpk, dom, th, dU, Uc

def ratios(F, lo, hi):
    xi = np.array([r[0] for r in F["stations"]]) - F["xs"]
    M = np.array([meas(r[2], r[3], r[4]) for r in F["stations"]])
    w = (xi / F["Lb"] >= lo) & (xi / F["Lb"] <= hi) & (xi > 0)
    r = (M[w, 3] / M[w, 4]).mean()
    b = [np.polyfit(xi[w], M[w, k], 1)[0] / r for k in range(3)]
    return dict(n=int(w.sum()), l=b[0] / G_l, om=b[1] / G_om, th=b[2] / (TH * G_om), C=2 * b[1])

F = P.load(include_xiao=False)
B = __import__("numpy").load(P.D / "gaussian_bump_uzun_malik_dns" / "bump2M_subset.npz")
C = np.load(P.D / "convdiv_channel_laval_dns" / "convdiv_lower.npz")
def strided(name, X, Y, U, uv, xs, xr, nu, stride):
    recs = []
    for i in range(0, X.shape[0], stride):
        y = Y[i]; m = y <= y[int(np.argmax(U[i]))]
        if m.sum() > 10: recs.append((float(X[i, 0]), y[0], *P._cut(y[m], U[i][m], uv[i][m])))
    return dict(xs=xs, xr=xr, Lb=xr - xs, stations=recs)
T = {c: F[f"Coleman {c}"] for c in "ABC"}
T = {f"Coleman {c}": F[f"Coleman {c}"] for c in "ABC"}
T["Gaussian bump"] = strided("bump", B["x"], B["y"], B["U"], B["uv"], 0.102, 0.423, 0, 4)
T["conv-div"] = strided("cd", C["x"], C["y"], C["U"], C["uv"], 5.763, 6.600, 0, 2)
print("\nflow | n | ratio_l ratio_om ratio_theta | D = max/min | in band 0.9-1.6? | C_dom = 2 beta_om (WMM 0.16) || window 0-0.5: n ratio_l ratio_om ratio_theta")
nD = 0; band = False; out = {}
for nm, f in T.items():
    o = ratios(f, 0.1, 0.75); s = ratios(f, 0.0, 0.5)
    v = np.array([o["l"], o["om"], o["th"]])
    Dv = v.max() / v.min() if (v > 0).all() else np.inf
    inb = bool(((v >= 0.9) & (v <= 1.6)).any())
    nD += Dv > 1.5; band |= inb; out[nm] = (v, Dv)
    print(f"{nm:14s} {o['n']:3d} | {o['l']:6.2f} {o['om']:6.2f} {o['th']:6.2f} | {Dv:6.2f} | {'YES' if inb else 'no ':3s} | {o['C']:+.3f} || {s['n']:3d} {s['l']:6.2f} {s['om']:6.2f} {s['th']:6.2f}")
print(f"\nflows with D > 1.5: {nD} of 5 (artefact if >= 2); any measure in band 0.9-1.6: {band}")
print("VERDICT (frozen rule):", "ARTEFACT" if (nD >= 2 or band) else "REAL")
print("WMM 2020 C_dom = 0.16 corresponds to ratio_om = %.2f" % (0.08 / G_om))
