"""D52 preparation, assumption test of the stress-energy link (screen-grade, declared in D52 SEEN): is
C_eff = tau / (sqrt(k) L_a S), L_a = kappa d min(tau_hat, 1), one constant across channel, Couette and the step recovery?"""
import csv
from collections import defaultdict
import numpy as np
K = 0.41; R = "../../../../../data/"
def rows(p):
    return np.array([[float(v) for v in l.split()] for l in open(p) if l.strip() and l.lstrip()[0] not in "%#*"
                     and all(c in "0123456789.+-eE " for c in l.strip())])
a = rows(R + "channel_dns/hoyas_jimenez_Re2000.prof"); Ret = a[-1, 1] / a[-1, 0]
y, U, up, vp, wp, uv = a[:, 0], a[:, 2], a[:, 3], a[:, 4], a[:, 5], a[:, 10]
k = 0.5 * (up**2 + vp**2 + wp**2); tau = -uv; S = np.gradient(U, y * Ret)
for e in (0.1, 0.2, 0.3, 0.5, 0.7):
    i = np.argmin(abs(y - e)); La = K * y[i] * Ret * tau[i]
    print(f"channel Re_tau {Ret:.0f} eta {e}: tau/k {tau[i] / k[i]:.3f}  C_eff {tau[i] / (np.sqrt(k[i]) * La * S[i]):.3f}")
a = rows(R + "couette_dns/Cou2000.16pi.avg.txt"); Ret = a[-1, 1] / a[-1, 0]
y, U, up, vp, wp, uv = a[:, 0], a[:, 2], a[:, 3], a[:, 4], a[:, 5], a[:, 6]
k = 0.5 * (up**2 + vp**2 + wp**2); tau = -uv; S = np.gradient(U, y * Ret)
for e in (0.1, 0.3, 0.5, 0.7, 0.9):
    i = np.argmin(abs(y - e)); La = K * y[i] * Ret
    print(f"Couette Re_tau {Ret:.0f} y/h {e}: tau/k {tau[i] / k[i]:.3f}  C_eff {tau[i] / (np.sqrt(k[i]) * La * S[i]):.3f}")
D = R + "backstep_driver1985_profiles/"
rws = list(csv.DictReader(l for l in open(D + "profiles_alpha6.csv") if not l.startswith("#")))
st = defaultdict(list)
for r in rws: st[float(r["x_H"])].append(r)
for x in (-4.0, 9.1, 10.0, 12.0, 14.0, 20.0):
    rr = sorted(st[x], key=lambda r: float(r["y_H"])); yy = np.array([float(r["y_H"]) for r in rr])
    UU = np.array([float(r["U"]) for r in rr]); uu = np.array([float(r["uu"]) for r in rr]); vv = np.array([float(r["vv"]) for r in rr])
    t = -np.array([float(r["uv"]) for r in rr]); kk = 0.75 * (uu + vv); SS = np.gradient(UU, yy)
    fl = 1.0 if x < 0 else 0.0; yq = fl + 0.15
    ti, ki, Si = (float(np.interp(yq, yy, q)) for q in (t, kk, SS))
    La = K * 0.15  # tau_hat > 1 downstream; upstream tau_hat about 1 at 0.15 H
    print(f"step 6deg x/H {x:5} y 0.15H: tau/k {ti / ki:.3f}  C_eff {ti / (np.sqrt(ki) * La * Si):.3f}  (l_m/(kappa y) {np.sqrt(ti) / Si / La:.2f})")
