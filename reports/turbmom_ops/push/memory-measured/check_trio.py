"""The gate for the trio reading in the moving frame (trio.py). python check_trio.py carry|visc CLASSES N DRAWS SEED
Lines fixed and pushed before the first run; a class that misses any of them is DROPPED, not repaired.
 carry: the flow of check_carry.py unchanged (steady V on |k| = 1, energy 1, no viscosity, lags to 0.36), weak field on all waves; every class.
        pass = trio length within 15% of the theory's AND standard error of that ratio at most 0.05.  Larger error: not readable, dropped.
 visc : no flow, viscosity 0.0169; the answer is exactly exp(-nu (k2+p2+q2) t).  pass = length within 3%, or within two standard errors if these are at most 0.03.
        It shows that the reading does see forgetting where there is some.
Both: start within 10% of the theory's, or within two standard errors."""
import sys
import numpy as np
from trio import Trios
from box import Box
from theory import Theory, direct, OUT
kind, C, N, DRAWS, SEED = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); T, DT, NL, EV, WEAK = 0.36, 0.006, 15, 1.0, 1e-3
nu = 0.0 if kind == "carry" else 0.0169; b = Box(N, nu); g = np.arange(N) * 2 * np.pi / N; z, y, x = np.meshgrid(g, g, g, indexing="ij")
V = b.proj(b.spec(np.stack([np.sin(z) + np.cos(y), np.sin(x) + np.cos(z), np.sin(y) + np.cos(x)]))); V = (V * np.sqrt((EV if nu == 0 else 0) / b.energy(V))).astype(b.ct)
every = int(round(T / NL / DT)); t = np.linspace(0, T, NL + 1); iw = np.rint(b.k2).astype(int).ravel(); spec, tri = 0, []
for m in range(DRAWS):
    r = np.random.default_rng([SEED, m]); s = b.random(r, lambda k: k**(-5 / 3)); s = (s * (WEAK / np.sqrt(b.energy(s)))).astype(b.ct); u = V + s
    spec = spec + np.bincount(iw, (b.w * b.keep * 0.5 * (np.abs(s)**2).sum(0)).ravel(), N**2)[:int((N / 3)**2) + 1]
    sg = [b.signs(r) for _ in C]; tang = [b.signed(c, s, q) for c, q in zip(C, sg)]; pt = Trios(b, len(C), V); rec = []
    for i in range(NL * every + 1):
        if i % 2 == 0:
            pt.advance(u, tang, 0 if i == NL * every else 2 * DT)
            if i % every == 0: rec.append(pt.read(C, sg))
        if i < NL * every: u, tang = b.step(u, tang, DT, None)
    tri.append(rec)
th = Theory(N, nu); cnt = np.bincount(iw[b.keep.ravel()], b.w.ravel()[b.keep.ravel()], N**2)[:th.K2 + 1]; U = spec / DRAWS / np.maximum(cnt, 1)
G = np.exp(-np.outer(th.M[:, 1] * (EV if nu == 0 else 0) / cnt[1], t**2 / 2) - nu * np.outer(np.arange(th.K2 + 1), t)); tab = th.tables(U, G); w = np.full(NL + 1, T / NL); w[0] = w[-1] = w[0] / 2
tri = np.array(tri); sh = lambda a: " ".join("%6.3f" % q for q in a[::3]); L = lambda v: (v / v[..., :1]) @ w; rng = np.random.default_rng(0); print("%s, N %d, %d draws" % (kind, N, DRAWS)); print("lag     ", sh(t))
for i, c in enumerate(C):
    a = tri[:, :, i]; bs = np.array([a[rng.integers(0, DRAWS, DRAWS)].mean(0) for _ in range(2000)]); f = a.mean(0); ref = direct(c, *tab)[OUT[c]]; q, se = L(f) / L(ref), (L(bs) / L(ref)).std(); s0, e0 = f[0] / ref[0], a[:, 0].std(ddof=1) / np.sqrt(DRAWS) / abs(ref[0])
    start = abs(s0 - 1) <= max(.10, 2 * e0); ok = start and ((abs(q - 1) <= .15 and se <= .05) if kind == "carry" else (abs(q - 1) <= .03 or abs(q - 1) <= 2 * se <= .06))
    print("class %s\n  fluid  %s\n  +-1 se %s\n  theory %s\n  start %.3f +- %.3f, length / theory %.3f +- %.3f -> %s" % (c, sh(f / f[0]), sh(bs.std(0) / abs(f[0])), sh(ref / ref[0]), s0, e0, q, se, "pass" if ok else "DROPPED"))
