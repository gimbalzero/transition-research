"""Made-up windows whose eddy forgetting is the theory's slowed by a known factor, viscosity untouched, plus noise: does analyse.py find the factor? python check_analyse.py DIR"""
import subprocess, sys, json
import numpy as np
from theory import Theory, direct, OUT, SHELLS
N, nu, T, n, D = 96, 0.0169, 0.72, 21, sys.argv[1]; th = Theory(N, nu); t = np.linspace(0, T, n); r = np.random.default_rng(0)
K = int(th.k[-1]); a = np.arange(-K, K + 1); q = (a[:, None, None]**2 + a[None, :, None]**2 + a[None, None]**2).ravel(); cnt = np.bincount(q[q <= th.K2], minlength=th.K2 + 1); k = np.maximum(th.k, 1)
U = np.where(th.k > 0, 0.13 * np.maximum(k, 1.5)**(-11 / 3) * np.exp(-5.2 * k * nu**.75), 0); f = 1.4; m = 24; fine = np.linspace(0, T, 321); Y = th.memory(U, fine, True)[1]
G = np.exp(-nu * np.arange(th.K2 + 1)[:, None] * t) * np.array([np.interp(t / f, fine, y) for y in np.exp(-Y)]); tb = th.tables(U, G); F = np.array([direct(c, *tb)[OUT[c]] for c in "LMES"]).T
sh = np.ones((n, 7)); rng_ = lambda s: (16.0, 23.5) if s == 5 else SHELLS[s]
for s in (1, 2, 3, 5):
    o = (th.k >= rng_(s)[0]) & (th.k < rng_(s)[1]); w = (cnt * U)[o]; sh[:, s] = (w[:, None] * G[o]).sum(0) / w.sum()
o = {"dF": F * (1 + 0.0) + r.normal(0, .05, (m, n, 4)) * F[0]}
for key in ("GL", "QL", "GLfix", "GE", "QE"): o[key] = sh + r.normal(0, .03, (m, n, 7))
np.savez(D + "/made.npz", seed=np.repeat([1, 2, 3, 4], 6), spec=np.repeat((cnt * U)[None], m, 0), eps=np.ones((m, n)), E=np.ones((m, n, 7)) / 3, **o)
out = subprocess.run([sys.executable, "analyse.py", str(N), str(nu), str(T), D + "/made.npz", D + "/made.json"], capture_output=True, text=True); print(out.stderr[-600:], end="")
j = json.load(open(D + "/made.json"))["rows"]; bad = 0
for x, v in j.items():
    lo, hi = np.exp(np.percentile(v["draws"], [0.5, 99.5])); ok = lo <= f <= hi; bad += not ok; print("%-46s f %.3f, 99%% interval %.3f to %.3f, true %.1f %s" % (x, np.exp(v["lnf"]), lo, hi, f, "ok" if ok else "MISS"))
print("known factor found:", "pass" if bad <= 1 else "FAIL")
