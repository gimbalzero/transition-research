"""Scatter of the new reading from the trial windows (seeds 911 to 913, 2 windows each). Averages are not printed. python trial2.py DIR"""
import glob, sys
import numpy as np
import trio
from analyse import length
from theory import Theory, direct, OUT
fs = sorted(glob.glob(sys.argv[1] + "/w_*.npz")); W = [np.load(f) for f in fs]; d = np.array([w["dF"] for w in W]); spec = np.mean([w["spec"].astype(float).mean(0) for w in W], 0); N, nu, T = 96, 0.0169, 0.48; n = d.shape[1]; t = np.linspace(0, T, n)
th = Theory(N, nu); K = int(th.k[-1]); a = np.arange(-K, K + 1); q = (a[:, None, None]**2 + a[None, :, None]**2 + a[None, None]**2).ravel(); cnt = np.bincount(q[q <= th.K2], minlength=th.K2 + 1); U = spec / np.maximum(cnt, 1); U[0] = 0
G = th.memory(U, t, True)[0]; tb = th.tables(U, G); g = d.reshape(3, 2, n, 4).mean(1); r = np.random.default_rng(0); ln = {}
print("%d windows in 3 groups (one per seed); finite %s; all of them at one start-up state each, so this is rough" % (len(W), np.isfinite(d).all()))
for i, c in enumerate("LMES"):
    ref = direct(c, *tb)[OUT[c]]; cut = np.nonzero(ref <= .05 * ref[0])[0]; L = lambda x: np.log(length(x, t, ref)); jk = np.array([L(g[[k for k in range(3) if k != j], :, i].mean(0)) for j in range(3)]); ln[c] = jk
    se = np.sqrt(2 / 3 * ((jk - jk.mean())**2).sum()); print("class %s: standard error of ln length %.3f with 6 windows (jackknife over seeds); expected half width of 95%% at 60, 80, 120 windows: %s; theory below 5%% at lag %s" % (c, se, " ".join("%.3f" % (1.96 * se * np.sqrt(6 / m)) for m in (60, 80, 120)), "%.3f" % t[cut[0]] if len(cut) else "none inside"))
for x in "LMS": v = ln["E"] - ln[x]; se = np.sqrt(2 / 3 * ((v - v.mean())**2).sum()); print("ln ratio E - %s: standard error %.3f with 6 windows; half width at 60, 80, 120: %s" % (x, se, " ".join("%.3f" % (1.96 * se * np.sqrt(6 / m)) for m in (60, 80, 120))))
