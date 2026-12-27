"""Gate for classes s and T (small.py), with the legs of production. python check_small_gate.py carry|both DRAWS SEED        (N 96, lags to 0.24 in 20 steps, as in production)
 carry: steady large flow V on |k| = 1, energy 1, no viscosity.   both: the same with viscosity 0.0169 (V then loses 0.4% in the window, left out of the theory).
f = factor by which the theory's forgetting by V, viscosity left alone, must be slowed for equal length. Weak field to first order, as in check_prod.py.
LINES, pushed before the first run, for each flow: f and its whole 95% interval (draws resampled) within 0.87 to 1.15 for s and T, and ln f(T) - ln f(s) with its interval within +-0.14.
A miss of either class in either flow: this comparison is given up, not repaired."""
import sys
import numpy as np
import small
from small import Small, direct, UP
from trio import Trios
from theory import Theory
kind, DRAWS, SEED = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); C, N, T, DT, NL = "sT", 96, 0.24, 0.006, 20; nu = 0.0169 if kind == "both" else 0.0; b = Small(N, nu); g = np.arange(N) * 2 * np.pi / N; z, y, x = np.meshgrid(g, g, g, indexing="ij")
V = b.proj(b.spec(np.stack([np.sin(z) + np.cos(y), np.sin(x) + np.cos(z), np.sin(y) + np.cos(x)]))); V = (V * np.sqrt(1 / b.energy(V))).astype(b.ct); every = int(round(T / NL / DT)); t = np.linspace(0, T, NL + 1); iw = np.rint(b.k2).astype(int).ravel(); spec, tri = 0, []
for m in range(DRAWS):
    r = np.random.default_rng([SEED, m]); s = b.random(r, lambda k: k**(-5 / 3)); s = (s * (1e-3 / np.sqrt(b.energy(s)))).astype(b.ct); spec = spec + np.bincount(iw, (b.w * b.keep * 0.5 * (np.abs(s)**2).sum(0)).ravel(), N**2)[:int((N / 3)**2) + 1]
    sg = [b.signs(r) for _ in C]; tang = [b.signed(c, s, q) for c, q in zip(C, sg)] + [s]; p = Trios(b, 3); u, rec = V, []
    for i in range(NL * every + 1):
        if i % 2 == 0:
            p.advance(u, tang, 0 if i == NL * every else 2 * DT)
            if i % every == 0: leg = p.full(p.vel[1][-1]); rec.append([b.reading(c, q * leg, q * p.full(p.vel[1][j])) for j, (c, q) in enumerate(zip(C, sg))])
        if i < NL * every: u, tang = b.step(u, tang, DT, None)
    tri.append(rec)
th = Theory(N, nu); cnt = np.bincount(iw[b.keep.ravel()], b.w.ravel()[b.keep.ravel()], N**2)[:th.K2 + 1]; U = spec / DRAWS / np.maximum(cnt, 1); base = np.outer(th.M[:, 1] / cnt[1], t**2 / 2); visc = nu * np.outer(np.arange(th.K2 + 1), t); w = np.full(NL + 1, T / NL); w[0] = w[-1] = w[0] / 2
L = lambda v: (v / v[..., :1]) @ w; F = np.geomspace(.25, 4, 33); tab = [th.tables(U, np.exp(-visc - base / f**2)) for f in F]; one = th.tables(U, np.exp(-visc - base)); tri = np.array(tri); rng = np.random.default_rng(0); J = [rng.integers(0, DRAWS, DRAWS) for _ in range(2000)]; ok, B, V_ = 0, [], []
for i, c in enumerate(C):
    a = tri[:, :, i]; bs = np.array([a[j].mean(0) for j in J]); f = a.mean(0); ref = direct(c, *one)[UP]; tl = [L(direct(c, *q)[UP]) for q in tab]; inv = lambda l: np.interp(l, tl, np.log(F)); d, v = inv(L(bs)), inv(L(f)); lo, hi = np.percentile(d, [2.5, 97.5]); B.append(d); V_.append(v); g_ = np.log(.87) <= lo and hi <= np.log(1.15); ok += g_
    print("%s, class %s, %d draws: length / theory %.4f +- %.4f, f %.3f [%.3f, %.3f] -> %s" % (kind, c, DRAWS, L(f) / L(ref), (L(bs) / L(ref)).std(), np.exp(v), np.exp(lo), np.exp(hi), "pass" if g_ else "MISS"))
lo, hi = np.percentile(B[1] - B[0], [2.5, 97.5]); g_ = lo >= -.14 and hi <= .14; ok += g_; print("%s, ln f(T) - ln f(s) = %+.3f [%+.3f, %+.3f] -> %s" % (kind, V_[1] - V_[0], lo, hi, "pass" if g_ else "MISS")); print("gate, %s: %s" % (kind, "pass" if ok == 3 else "GIVEN UP"))
