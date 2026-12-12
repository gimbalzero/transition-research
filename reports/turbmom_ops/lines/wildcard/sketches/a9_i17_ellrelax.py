"""Audition 9 = backlog I17 (screen-grade). The scout's declared kill test, run as written
(reports/turbmom_ops/ideas/scout_2026-12-12c.md, Charter A, 'Kill test'), committed before it is run.

Inputs from DNS (wall units): k, eps, <vv>, S, the uv transport T_uv (turbulent + pressure).
Local uv balance:  0 = P_uv + k f - eps uv/k + T_uv,   P_uv = -<vv> S.
Elliptic step (Durbin 1993 form): L^2 f'' - f = -[Pi_h(uv) + eps uv/k]/k,  Pi_h = -C1 (eps/k) uv - C2 P_uv,
L = C_L max(k^1.5/eps, C_eta (1/eps)^(1/4)), C_eta = 80 (nu = 1 in wall units).
Eliminating uv = (k/eps)(P_uv + k f + T_uv) gives the linear BVP
    L^2 f'' - C1 f = -[(1 - C1)(P_uv + T_uv) - C2 P_uv]/k,
with f = measured f at y+ = 50, and at the centre f' = 0 (Couette, uv symmetric) or f = 0 (channel).
Fit (C1, C2, C_L) on HJ 2000 tau/k at y/h 0.1-0.7; predict HJ 550, 950 and LM Couette 500 (100pi, 20pi).
Kill if any of (a)-(d) (see STATE.md, audition 9)."""
import numpy as np
from scipy.optimize import minimize
R = "../../../../../data/"
ld = lambda p: np.loadtxt(p, comments="%")

def hj(re):
    uv = ld(R + f"channel_dns/hoyas_jimenez_Re{re}.bal.uv"); kb = ld(R + f"channel_dns/hoyas_jimenez_Re{re}.bal.kbal")
    pr = ld(R + f"channel_dns/hoyas_jimenez_Re{re}.prof")
    yh, yp = pr[:, 0], pr[:, 1]
    k = 0.5 * (pr[:, 3] ** 2 + pr[:, 4] ** 2 + pr[:, 5] ** 2); vv = pr[:, 4] ** 2; uvv = pr[:, 10]
    S = np.gradient(pr[:, 2], yp)
    eps = np.interp(yh, kb[:, 0], np.abs(kb[:, 2])); T = np.interp(yh, uv[:, 0], uv[:, 5] + uv[:, 6])
    return dict(yh=yh, yp=yp, k=k, vv=vv, uv=uvv, S=S, eps=eps, T=T, centre="f=0")

def lm(box):
    b = R + f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_"
    uv, kb, fl, m = ld(b + "RSTE_uv_prof.txt"), ld(b + "RSTE_k_prof.txt"), ld(b + "vel_fluc_prof.txt"), ld(b + "mean_prof.txt")
    yh, yp = fl[:, 0], fl[:, 1]
    # extend to the centre y/h = 1 by symmetry of k, vv, uv, eps, S, T in Couette (files stop at y/delta 0.9937)
    yc = yh[-1] + (1 - yh[-1]); ypc = yp[-1] * 1.0 / yh[-1]
    ext = lambda a: np.append(a, a[-1])
    return dict(yh=ext(yh) * 0 + np.append(yh, 1.0), yp=np.append(yp, ypc), k=ext(fl[:, 8]), vv=ext(fl[:, 3]), uv=ext(fl[:, 5]),
                S=ext(np.interp(yh, m[:, 0], m[:, 3])), eps=ext(np.abs(np.interp(yh, kb[:, 0], kb[:, 7]))),
                T=ext(np.interp(yh, uv[:, 0], uv[:, 3] + uv[:, 6])), centre="f'=0")

def solve(d, C1, C2, CL, n=1500):
    i0 = np.argmin(abs(d["yp"] - 50.0))
    yp = np.linspace(d["yp"][i0], d["yp"][-1], n); h = yp[1] - yp[0]
    g = lambda q: np.interp(yp, d["yp"], d[q])
    k, vv, S, eps, T = g("k"), g("vv"), g("S"), g("eps"), g("T")
    P = -vv * S
    L = CL * np.maximum(k ** 1.5 / eps, 80.0 * eps ** -0.25)
    uv0 = d["uv"][i0]; f0 = (d["eps"][i0] * uv0 / d["k"][i0] - (-d["vv"][i0] * d["S"][i0]) - d["T"][i0]) / d["k"][i0]
    rhs = -((1 - C1) * (P + T) - C2 * P) / k
    A = np.zeros((n, n)); b = rhs.copy()
    for j in range(1, n - 1):
        A[j, j - 1] = A[j, j + 1] = L[j] ** 2 / h ** 2; A[j, j] = -2 * L[j] ** 2 / h ** 2 - C1
    A[0, 0] = 1; b[0] = f0
    if d["centre"] == "f=0":
        A[-1, -1] = 1; b[-1] = 0.0
    else:
        A[-1, -1] = 2 * L[-1] ** 2 / h ** 2 * -1 - C1; A[-1, -2] = 2 * L[-1] ** 2 / h ** 2
    f = np.linalg.solve(A, b)
    uv = (k / eps) * (P + k * f + T)
    return yp / d["yp"][-1], -uv / k

def tk_meas(d, q):
    return np.interp(q, d["yh"], -d["uv"] / d["k"])

def tk_pred(d, prm, q):
    yy, tk = solve(d, *prm); return np.interp(q, yy, tk)

H2000 = hj(2000)
fitq = np.arange(0.1, 0.71, 0.05)
def cost(prm):
    if not (0.3 < prm[0] < 6 and -0.5 < prm[1] < 1.2 and 0 <= prm[2] < 2): return 1e9
    try:
        r = tk_pred(H2000, prm, fitq) / tk_meas(H2000, fitq) - 1
    except Exception:
        return 1e9
    return float(np.sum(r ** 2)) if np.all(np.isfinite(r)) else 1e9
best = None
for s in ((1.8, 0.6, 0.2), (1.2, 0.3, 0.05), (2.5, 0.8, 0.4), (1.5, 0.5, 0.01), (3.0, 0.6, 0.8)):
    o = minimize(cost, s, method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-10, maxiter=3000))
    print(f"fit start {s}: C1 {o.x[0]:.3f} C2 {o.x[1]:.3f} C_L {o.x[2]:.4f}  sum sq rel err {o.fun:.3e}")
    if best is None or o.fun < best.fun: best = o
prm = best.x
print(f"BEST: C1 {prm[0]:.3f}  C2 {prm[1]:.3f}  C_L {prm[2]:.4f}  (fit on HJ 2000 tau/k, y/h 0.1-0.7)")
print("HJ 2000 fit: " + "  ".join(f"{q:.2f}: {tk_pred(H2000, prm, q):.3f}/{tk_meas(H2000, q):.3f}" for q in fitq))
# (a)
ka = False
for re in (550, 950):
    d = hj(re); qs = (0.2, 0.3, 0.4, 0.5, 0.6)
    e = [tk_pred(d, prm, q) / tk_meas(d, q) - 1 for q in qs]; nbad = sum(abs(x) > 0.10 for x in e)
    print(f"(a) HJ {re}: " + "  ".join(f"{q}: {tk_pred(d, prm, q):.3f}/{tk_meas(d, q):.3f} ({100 * x:+.1f}%)" for q, x in zip(qs, e)) + f"  misses >10%: {nbad}")
    ka |= nbad > 2
# (b), (c)
kb_ = kc = False
for box in ("100PI", "020PI"):
    d = lm(box); qs = (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.97)
    e = [tk_pred(d, prm, q) / tk_meas(d, q) - 1 for q in qs]; nbad = sum(abs(x) > 0.15 for x in e)
    print(f"(b) LM 500 {box}: " + "  ".join(f"{q}: {tk_pred(d, prm, q):.3f}/{tk_meas(d, q):.3f} ({100 * x:+.1f}%)" for q, x in zip(qs, e)) + f"  misses >15%: {nbad}")
    kb_ |= nbad >= 3
    rp = tk_pred(d, prm, 0.97) - tk_pred(d, prm, 0.3); rm = tk_meas(d, 0.97) - tk_meas(d, 0.3)
    print(f"(c) LM 500 {box}: predicted rise of tau/k from y/h 0.3 to 0.97: {rp:+.4f}; measured {rm:+.4f}; needed >= {0.034 / 2:.3f}")
    kc |= rp < 0.034 / 2
kd = prm[2] < 0.05
print(f"(d) best-fit C_L {prm[2]:.4f} (kill if < 0.05)")
print(f"VERDICT: (a) {'KILL' if ka else 'pass'}  (b) {'KILL' if kb_ else 'pass'}  (c) {'KILL' if kc else 'pass'}  (d) {'KILL' if kd else 'pass'}"
      f"  -> {'KILLED' if (ka or kb_ or kc or kd) else 'SURVIVES'} (screen-grade)")
