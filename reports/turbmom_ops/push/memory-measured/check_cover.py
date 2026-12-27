"""Why check_analyse2.py missed: bias of the program, or intervals too narrow with few groups? python check_cover.py REPEATS
Same made-up flow, factor 0.6 and noise. First without noise (bias alone), then with many draws of the noise at 24, 60 and 120 windows (8, 20 and 40 groups)."""
import sys
import numpy as np
import trio
from analyse import blocks, length, find_f, NB, F
from theory import Theory, direct, OUT
R = int(sys.argv[1]); N, nu, T, n, f = 96, 0.0169, 0.48, 21, 0.6; th = Theory(N, nu); t = np.linspace(0, T, n)
K = int(th.k[-1]); a = np.arange(-K, K + 1); q = (a[:, None, None]**2 + a[None, :, None]**2 + a[None, None]**2).ravel(); cnt = np.bincount(q[q <= th.K2], minlength=th.K2 + 1); k = np.maximum(th.k, 1)
U = np.where(th.k > 0, 0.13 * np.maximum(k, 1.5)**(-11 / 3) * np.exp(-5.2 * k * nu**.75), 0); visc = np.exp(-nu * np.arange(th.K2 + 1)[:, None] * t)
tr = lambda G: (lambda x: np.array([direct(c, *x)[OUT[c]] for c in "LMES"]).T)(th.tables(U, G))
fa = np.linspace(0, T / f, 641); Ya = th.memory(U, fa, True)[1]; true = tr(visc * np.exp(-np.array([np.interp(t / f, fa, y) for y in Ya])))          # as made in check_analyse2.py
fine = np.linspace(0, 4 * T, 32 * (n - 1) + 1); Y = th.memory(U, fine, True)[1]; slow = lambda g: visc * np.exp(-np.array([np.interp(t / g, fine, y) for y in Y]))   # as read in analyse2.py
tab = [tr(slow(g)) for g in F]; base = tr(slow(1.0)); r = np.random.default_rng(123)
for i, c in enumerate("LMES"):
    ref = base[:, i]; tb = np.array([length(x[:, i], t, ref) for x in tab]); print("trio %s without noise: f %.4f, true %.1f" % (c, np.exp(find_f(length(true[:, i], t, ref), tb)), f), flush=True)
    for m in (24, 60, 120):
        bl = blocks(np.repeat([1, 2, 3, 4], m // 4)); hit95 = hit99 = 0; est = []
        for _ in range(R):
            d = true[:, i] + r.normal(0, .05, (m, n)) * true[0, i]; g = np.array([d[j].mean(0) for j in bl]); lb = find_f(length(g[r.integers(0, len(bl), (NB, len(bl)))].mean(1), t, ref), tb); lo, l2, h2, hi = np.exp(np.percentile(lb, [.5, 2.5, 97.5, 99.5]))
            hit99 += lo <= f <= hi; hit95 += l2 <= f <= h2; est.append(np.exp(find_f(length(d.mean(0), t, ref), tb)))
        print("   %3d windows, %2d groups: mean f %.4f, scatter %.4f; true value inside the 95%% interval %.1f%%, the 99%% interval %.1f%% of %d" % (m, len(bl), np.mean(est), np.std(est), 100 * hit95 / R, 100 * hit99 / R, R), flush=True)
