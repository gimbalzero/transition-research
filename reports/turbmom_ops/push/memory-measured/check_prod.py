"""Condition R1: the carry flow of check_trio.py with the legs of production (nothing taken out). python check_prod.py CLASSES N DRAWS SEED
Base = the steady flow V alone (steady solution, no viscosity); the weak field is one more tangent, so its leg is s(X) + dX_s . grad V, as in run2.py to first order in the weak field.
f as in the plan: here the theory's forgetting is exp(-M t2/2), slowed: exp(-M (t/f)2/2), and f is sought so that the lengths agree.
LINE, pushed before the first run: f and its whole 95% interval (draws resampled) within 0.87 to 1.15, every class. A class that misses is dropped from the reading of sets 4 to 6."""
import sys
import numpy as np
from trio import Trios
from box import Box
from theory import Theory, direct, OUT
C, N, DRAWS, SEED = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); T, DT, NL = 0.36, 0.006, 15; b = Box(N, 0.0); g = np.arange(N) * 2 * np.pi / N; z, y, x = np.meshgrid(g, g, g, indexing="ij")
V = b.proj(b.spec(np.stack([np.sin(z) + np.cos(y), np.sin(x) + np.cos(z), np.sin(y) + np.cos(x)]))); V = (V * np.sqrt(1 / b.energy(V))).astype(b.ct); every = int(round(T / NL / DT)); t = np.linspace(0, T, NL + 1); iw = np.rint(b.k2).astype(int).ravel(); spec, tri = 0, []
for m in range(DRAWS):
    r = np.random.default_rng([SEED, m]); s = b.random(r, lambda k: k**(-5 / 3)); s = (s * (1e-3 / np.sqrt(b.energy(s)))).astype(b.ct); spec = spec + np.bincount(iw, (b.w * b.keep * 0.5 * (np.abs(s)**2).sum(0)).ravel(), N**2)[:int((N / 3)**2) + 1]
    sg = [b.signs(r) for _ in C]; tang = [b.signed(c, s, q) for c, q in zip(C, sg)] + [s]; p = Trios(b, len(C) + 1); u, rec = V, []
    for i in range(NL * every + 1):
        if i % 2 == 0:
            p.advance(u, tang, 0 if i == NL * every else 2 * DT)
            if i % every == 0: leg = p.full(p.vel[1][-1]); rec.append([b.reading(c, q * leg, q * p.full(p.vel[1][j])) for j, (c, q) in enumerate(zip(C, sg))])
        if i < NL * every: u, tang = b.step(u, tang, DT, None)
    tri.append(rec)
th = Theory(N, 0.0); cnt = np.bincount(iw[b.keep.ravel()], b.w.ravel()[b.keep.ravel()], N**2)[:th.K2 + 1]; U = spec / DRAWS / np.maximum(cnt, 1); base = np.outer(th.M[:, 1] / cnt[1], t**2 / 2); w = np.full(NL + 1, T / NL); w[0] = w[-1] = w[0] / 2
L = lambda v: (v / v[..., :1]) @ w; F = np.geomspace(.25, 4, 17); tr = lambda f: (lambda q: {c: direct(c, *q)[OUT[c]] for c in C})(th.tables(U, np.exp(-base / f**2))); tab = [tr(f) for f in F]; one = tr(1.0); tri = np.array(tri); rng = np.random.default_rng(0); ok = 0
for i, c in enumerate(C):
    a = tri[:, :, i]; bs = np.array([a[rng.integers(0, DRAWS, DRAWS)].mean(0) for _ in range(2000)]); f = a.mean(0); inv = lambda l: np.exp(np.interp(l, [L(q[c]) for q in tab], np.log(F))); lo, hi = np.percentile(inv(L(bs)), [2.5, 97.5]); v = inv(L(f)); g_ = .87 <= lo and hi <= 1.15 and .87 <= v <= 1.15; ok += g_
    print("class %s, N %d, %d draws: length / theory %.3f +- %.3f, f %.3f [%.3f, %.3f] -> %s" % (c, N, DRAWS, L(f) / L(one[c]), (L(bs) / L(one[c])).std(), v, lo, hi, "pass" if g_ else "DROPPED")); print("  fluid  " + " ".join("%6.3f" % q for q in (f / f[0])[::3]) + "\n  theory " + " ".join("%6.3f" % q for q in (one[c] / one[c][0])[::3]))
