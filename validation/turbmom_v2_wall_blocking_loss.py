"""Exploration, screen-grade (Philippa): the sheared blocking form of turbmom_v2_wall_blocking.py with the loss of the v motion in place of the whole loss.
Plan written first and report: reports/turbmom_ops/ideas/v2_wall_blocking.md, last section."""
import os

import numpy as np
from scipy.optimize import brentq
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"
D = ROOT + "data/channel_dns/"
src = open(ROOT + "validation/turbmom_v2_wall_blocking.py").read()
ns = {"np": np}
exec(src[src.index("def sheared("):src.index("K1 = brentq")], ns)   # the form, unchanged
sheared = ns["sheared"]
far = 1e7
K = brentq(lambda z: sheared(far, 1.0, 1/(0.4*far), 1/(0.4*far), z, (900, 80, 48)) - 1.55, 1, 60)
print("K0 = %.3f" % K)
Y = np.array([5., 8, 10, 15, 20, 30, 50])
RUNS = {182: 180, 547: 550, 934: 950, 2004: 2000}
names = ["k loss (before)", "D1 1.5 vv", "D2 .75 (vv+ww)", "control y2 loss_vv/8"]
res, sims = {n: {} for n in names}, {}
for R, f in RUNS.items():
    base = D + "hoyas_jimenez_Re%d" % f
    p = np.loadtxt(base + ".prof", comments="%")
    L = {c: np.loadtxt(base + ".bal." + c, comments="%") for c in ("kbal", "vv", "ww")}
    l = {c: -np.interp(Y, a[:, 1], a[:, 2]) for c, a in L.items()}
    sim, tau = np.interp(Y, p[:, 1], p[:, 4])**2, 1 - Y/R
    S = tau + np.interp(Y, p[:, 1], p[:, 10])
    sims[R] = sim
    print("Re %d  eps used / k loss: D1" % R, np.round(1.5*l["vv"]/l["kbal"], 3), " D2", np.round(.75*(l["vv"]+l["ww"])/l["kbal"], 3))
    for n, eps in zip(names, (l["kbal"], 1.5*l["vv"], .75*(l["vv"]+l["ww"]))):
        a = np.array([sheared(*z, K) for z in zip(Y, tau, eps, S)])
        b = np.array([sheared(*z, K, (360, 140, 80)) for z in zip(Y, tau, eps, S)])
        res[n][R] = b/sim
        print("   grid difference %-16s %.3f%%" % (n, 100*np.abs(a/b - 1).max()))
    res[names[3]][R] = Y**2*l["vv"]/8/sim
i = list(Y).index(10)
for n in names:
    print("\n" + n + "   form/sim at y+ " + " ".join("%g" % y for y in Y))
    for R in RUNS:
        print("  %5d " % R, " ".join("%6.2f" % q for q in res[n][R]))
    miss = max(np.abs(res[n][R][:6] - 1).max() for R in RUNS)
    sp = np.log(res[n][182][i]*sims[182][i] / (res[n][2004][i]*sims[2004][i]))
    print("  largest miss 5-30: %.0f%%  -> %s;  speed effect y+10 ln(182/2004) = %.3f (sim %.3f)" % (
        100*miss, "PASS" if miss <= .15 else "FAIL", sp, np.log(sims[182][i]/sims[2004][i])))
