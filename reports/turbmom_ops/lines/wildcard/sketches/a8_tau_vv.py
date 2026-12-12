"""Audition 8 (screen-grade, declared in STATE.md first): is tau/<vv> one value where eta = Sk/eps > 2.5 across channel
and Couette, and does the backstep recovery share it?  Committed data only."""
import csv
from collections import defaultdict
import numpy as np
R = "../../../../../data/"
def rows(p):
    return np.array([[float(v) for v in l.split()] for l in open(p) if l.strip() and l.lstrip()[0] not in "%#*"
                     and all(c in "0123456789.+-eE " for c in l.strip())])
pool = []
for Re in (550, 2000):
    a = rows(R + f"channel_dns/hoyas_jimenez_Re{Re}.prof"); b = rows(R + f"channel_dns/hoyas_jimenez_Re{Re}.bal.kbal")
    Ret = a[-1, 1] / a[-1, 0]; y = a[:, 0]; U = a[:, 2]; vv = a[:, 4] ** 2
    k = 0.5 * (a[:, 3] ** 2 + a[:, 4] ** 2 + a[:, 5] ** 2); tau = -a[:, 10]; S = np.gradient(U, a[:, 1])
    eps = np.interp(y, b[:, 0], np.abs(b[:, 2]))
    for q in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9):
        i = np.argmin(abs(y - q)); eta = S[i] * k[i] / eps[i]
        print(f"channel {Re} y/h {q}: tau/vv {tau[i] / vv[i]:.3f}  tau/k {tau[i] / k[i]:.3f}  eta {eta:.2f}  P/eps {tau[i] * S[i] / eps[i]:.2f}")
        if eta > 2.5: pool.append(("channel", tau[i] / vv[i]))
for box in ("100PI", "020PI"):
    V = rows(R + f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_vel_fluc_prof.txt")
    A = rows(R + f"couette_dns_lee_moser2018/LM_Couette_R0500_{box}_RSTE_k_prof.txt")
    for q in (0.1, 0.2, 0.3, 0.5, 0.7, 0.8, 0.9, 0.99):
        g = lambda c, X=V: np.interp(q, X[:, 0], X[:, c])
        k, vv, t = g(8), g(3), -g(5); pe = np.interp(q, A[:, 0], A[:, 2] / np.abs(A[:, 7])); eta = pe / (t / k)
        print(f"Couette LM500 {box} y/h {q}: tau/vv {t / vv:.3f}  tau/k {t / k:.3f}  eta {eta:.2f}  P/eps {pe:.2f}")
        if eta > 2.5: pool.append(("Couette", t / vv))
M = rows(R + "couette_dns/Cou2000.16pi.avg.txt")
E = None
for c in ("uu", "vv", "ww"):
    B = rows(R + f"couette_budget_hoyas2024/Cou2000.16pi6pi.{c}.txt"); E = 0.5 * np.abs(B[:, 2]) if E is None else E + 0.5 * np.abs(B[:, 2])
for q in (0.1, 0.2, 0.3, 0.5, 0.7, 0.8, 0.9, 1.0):
    i = np.argmin(abs(M[:, 0] - q)); j = np.argmin(abs(B[:, 0] - q))
    k = 0.5 * (M[i, 3] ** 2 + M[i, 4] ** 2 + M[i, 5] ** 2); vv = M[i, 4] ** 2; t = -M[i, 6]; eta = M[i, 7] * k / E[j]
    print(f"Couette HO2000 y/h {q}: tau/vv {t / vv:.3f}  tau/k {t / k:.3f}  eta {eta:.2f} (mean-file S, budget eps)")
    if eta > 2.5: pool.append(("Couette", t / vv))
v = np.array([p[1] for p in pool]); mid = 0.5 * (v.max() + v.min())
print(f"(a) eta > 2.5 pool, n = {len(v)}: tau/vv {v.min():.3f}-{v.max():.3f}; half-range about the midpoint {mid:.3f}: "
      f"{100 * (v.max() - mid) / mid:.1f}%  (kill if > 15%)")
D = R + "backstep_driver1985_profiles/"
rws = list(csv.DictReader(l for l in open(D + "profiles_alpha6.csv") if not l.startswith("#")))
st = defaultdict(list)
for r in rws: st[float(r["x_H"])].append(r)
out = 0; n = 0
for x in sorted(st):
    if x < 1: continue
    rr = sorted(st[x], key=lambda r: float(r["y_H"])); yy = np.array([float(r["y_H"]) for r in rr])
    vv = np.array([float(r["vv"]) for r in rr]); t = -np.array([float(r["uv"]) for r in rr])
    ys = (1.0,) if x < 6 else (0.15, 0.3, 0.45, 0.6)   # shear layer at the lip height before reattachment (LR about 6.3)
    s = []
    for yq in ys:
        r_ = float(np.interp(yq, yy, t) / np.interp(yq, yy, vv)); s.append(f"y {yq}: {r_:.3f}")
        if x >= 6:
            n += 1; out += abs(r_ - mid) > 0.25 * mid
    print(f"step 6deg x/H {x}: " + "  ".join(s))
print(f"(b) recovery points (x/H >= 6, 0.15-0.6 H) outside +-25% of {mid:.3f}: {out}/{n}  (kill if more than a third)")
