"""As check_analyse.py, for analyse2.py: made-up trio windows, eddy forgetting slowed by 0.6, viscosity untouched, plus noise. python check_analyse2.py DIR"""
import json, subprocess, sys
import numpy as np
import trio
from theory import Theory, direct, OUT
N, nu, T, n, m, f, D = 96, 0.0169, 0.48, 21, 24, 0.6, sys.argv[1]; th = Theory(N, nu); t = np.linspace(0, T, n); r = np.random.default_rng(0)
K = int(th.k[-1]); a = np.arange(-K, K + 1); q = (a[:, None, None]**2 + a[None, :, None]**2 + a[None, None]**2).ravel(); cnt = np.bincount(q[q <= th.K2], minlength=th.K2 + 1); k = np.maximum(th.k, 1)
U = np.where(th.k > 0, 0.13 * np.maximum(k, 1.5)**(-11 / 3) * np.exp(-5.2 * k * nu**.75), 0); fine = np.linspace(0, T / f, 641); Y = th.memory(U, fine, True)[1]
G = np.exp(-nu * np.arange(th.K2 + 1)[:, None] * t) * np.exp(-np.array([np.interp(t / f, fine, y) for y in Y])); tb = th.tables(U, G); F = np.array([direct(c, *tb)[OUT[c]] for c in "LMES"]).T
np.savez(D + "/made2.npz", seed=np.repeat([1, 2, 3, 4], 6), spec=np.repeat((cnt * U)[None], m, 0), eps=np.ones((m, n)), E=np.full((m, n, 1), 1 / 3), dF=F + r.normal(0, .05, (m, n, 4)) * F[0])
out = subprocess.run([sys.executable, "analyse2.py", str(N), str(nu), str(T), D + "/made2.npz", D + "/made2.json", "set1.log"], capture_output=True, text=True); print(out.stderr[-900:], end="")
ok = 0
for x, v in json.load(open(D + "/made2.json"))["rows"].items():
    lo, hi = np.exp(np.percentile(v["draws"], [0.5, 99.5])); g = lo <= f <= hi; ok += g; print("%-36s f %.3f, 99%% interval %.3f to %.3f, true %.1f %s" % (x, np.exp(v["lnf"]), lo, hi, f, "ok" if g else "MISS"))
print("known factor found:", "pass" if ok == 4 else "FAIL")
