"""Is the trio yardstick free of carrying? Written after the curves of sets 1 and 3 were read, because trio curves looked like curves at fixed points.
A weak round field (waves 5 and up) lives in one steady large flow V (all waves |k| = 1, curl V = V, so V stays put), no viscosity, no stirring.
The weak field cannot act on itself, so all forgetting comes from V. The theory takes carrying out: rate from V's strain only, about |k| = 1 times its speed.
Carrying at fixed points: about k times its speed, some ten times faster. Line written before the run, for class E and class S:
   trio length within 15% of the theory's           -> the yardstick is sound
   trio length below 0.67 of the theory's           -> the yardstick counts carrying as forgetting; trio words can't be read as the memory of the theory
Between: undecided. Printed beside: product of the three single curves at fixed points and in the moving frame."""
import numpy as np
from box import Box, CLASSES
from run import Path, low, ED
from theory import Theory, direct, OUT
N, T, DT, NL, DRAWS, EV = 64, 0.36, 0.006, 15, 6, 1.0
b = Box(N, 0.0, np.float64); g = np.arange(N) * 2 * np.pi / N; z, y, x = np.meshgrid(g, g, g, indexing="ij")
V = b.proj(b.spec(np.stack([np.sin(z) + np.cos(y), np.sin(x) + np.cos(z), np.sin(y) + np.cos(x)]))); V = V * np.sqrt(EV / b.energy(V)); print("V steady: |dV/dt| %.1e" % np.abs(b.rhs(V, [])[0]).max())
kk = np.sqrt(b.k2); every = int(round(T / NL / DT)); t = np.linspace(0, T, NL + 1); C = ("E", "S"); tri = {c: [] for c in C}; one = {q: [] for q in ("GE", "QE", "GL", "QL")}
bands = {"E": (5.0, 12.7), "S": (16.0, 32.0)}; iw = np.rint(b.k2).astype(int).ravel(); spec = 0
for m in range(DRAWS):
    r = np.random.default_rng([5, m]); u = b.random(r, lambda k: k**(-5 / 3)); u = u * (kk >= 5) * 1e-5; u = V + u; d = b.random(r, lambda k: k**(-5 / 3)) * (kk >= 5) * 1e-5
    spec = spec + np.bincount(iw, (b.w * b.keep * 0.5 * (np.abs(u - V)**2).sum(0)).ravel(), b.N**2)[:int((N / 3)**2) + 1]
    sg = [b.signs(r) for _ in C]; tang = [b.signed(c, u, sg[j]) for j, c in enumerate(C)] + [d]; pt = Path(b); n = pt.n; pk = np.sqrt((pt.kk**2).sum(0)); pw = np.where(pt.kk[0] == 0, 1., 2.)
    u0, d0, ul, dl = u, d, low(b, u - V, n), low(b, d, n); vl = low(b, V, n); rec = {q: [] for q in one}; tr = {c: [] for c in C}
    dot = lambda p, q: (np.conj(p) * q).real.sum(0)
    for i in range(NL * every + 1):
        if i % every == 0:
            for j, c in enumerate(C): tr[c].append(b.reading(c, sg[j] * u, sg[j] * tang[j]))
            for q, a, o in (("GE", d0, tang[-1]), ("QE", u0 - V, u - V)): rec[q].append([(b.w * dot(a, o))[b.keep & (kk >= lo) & (kk < hi)].sum() for lo, hi in bands.values()])
        if i % 2 == 0:
            pt.advance(u, tang[-1], 0 if i == NL * every else 2 * DT)
            if i % every == 0:
                R, D, _ = (pt.spec(q) for q in pt.vel)
                for q, a, o in (("GL", dl, D), ("QL", ul, R)): rec[q].append([(pw * dot(a, o))[(pk >= lo) & (pk < min(hi, n // 2 - .5))].sum() for lo, hi in bands.values()])
        if i < NL * every: u, tang = b.step(u, tang, DT, None)
    for c in C: tri[c].append(tr[c])
    for q in one: one[q].append(rec[q])
th = Theory(N, 0.0); cnt = np.bincount(iw[b.keep.ravel()], b.w.ravel()[b.keep.ravel()], b.N**2)[:th.K2 + 1]; U = spec / DRAWS / np.maximum(cnt, 1); U1 = EV / cnt[1]
G = np.exp(-np.outer(th.M[:, 1] * U1, t**2 / 2)); tab = th.tables(U, G); w = np.full(NL + 1, T / NL); w[0] = w[-1] = w[0] / 2; sh = lambda a: " ".join("%6.3f" % q for q in a[::3])
print("lag                      ", sh(t))
for i, c in enumerate(C):
    a = np.array(tri[c]); f = a.mean(0); se = a.std(0, ddof=1) / np.sqrt(DRAWS); ref = direct(c, *tab)[OUT[c]]; nrm = lambda q: (lambda e: e / e[0])(np.array(one[q]).mean(0)[:, i]); L = lambda v: (v / v[0]) @ w
    print("class %s, start fluid/theory %.3f\n  trio, measured         %s\n  its standard error     %s\n  theory                 %s\n  three at fixed points  %s\n  three, moving frame    %s" % (c, f[0] / ref[0], sh(f / f[0]), sh(se / f[0]), sh(ref / ref[0]), sh(nrm("GE") * nrm("QE")**2), sh(nrm("GL") * nrm("QL")**2)))
    q = L(f) / L(ref); print("  length, trio / theory %.3f -> %s" % (q, "sound" if abs(q - 1) <= .15 else "COUNTS CARRYING AS FORGETTING" if q < .67 else "undecided"))
