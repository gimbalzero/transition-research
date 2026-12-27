"""Do the single-swirl curves of run.py stay clear of carrying? python check_singles.py DRAWS SEED      (N 96, lags to 0.72 in 20 steps, as set 1)
Why: in check_carry.log the product of the three single curves (moving frame) was 0.747 at lag 0.36, the theory 0.902. Suspected, not shown: the large flow V stood in the two-time average's leg there.
Flow: steady large V on |k| = 1, energy 1, no viscosity, no stirring; weak round field s and independent nudge d, both to first order (base V alone).
 answer          <d(a,0) . P[d(X) + dX_d . grad V]>            as GL in run.py
 average         <s(a,0) . P[s(X) + dX_s . grad V]>            as QL in run.py, to first order in s
 average, full   <s(a,0) . P[V(X) + s(X) + dX_s . grad V]>     with V left in, s having 1e-5 of V's speed: the reading of check_carry.py
To first order s and d obey the same equation, so answer and average must agree here within error: a check that the two readings are alike. Whether they differ in turbulence is not decided here.
f = factor by which the theory's forgetting by V must be slowed for equal length up to the plan's cut.
LINES, pushed before the first run, for answer and average (first order) in waves 2.5-5, 5-8, 8-12.7, 16-23.5: (1) f and its 95% interval (draws resampled) within 0.87 to 1.15; (2) ln f(answer) - ln f(average) with its interval within +-0.14.
A miss is told to the judge of the single curves as a miss."""
import sys
import numpy as np
from box import Box
from run import Path, low
from trio import Trios
from theory import Theory
from analyse import length
DRAWS, SEED = int(sys.argv[1]), int(sys.argv[2]); N, T, DT, NL = 96, 0.72, 0.006, 20; b = Box(N, 0.0, np.float64); g = np.arange(N) * 2 * np.pi / N; z, y, x = np.meshgrid(g, g, g, indexing="ij")
V = b.proj(b.spec(np.stack([np.sin(z) + np.cos(y), np.sin(x) + np.cos(z), np.sin(y) + np.cos(x)]))); V = V * np.sqrt(1 / b.energy(V)); every = int(round(T / NL / DT)); t = np.linspace(0, T, NL + 1); iw = np.rint(b.k2).astype(int).ravel(); spec, R = 0, []; BD = ((2.5, 5.), (5., 8.), (8., 12.7), (16., 23.5)); NM = ("answer", "average", "average, full")
for m in range(DRAWS):
    r = np.random.default_rng([SEED, m]); s, d = (b.random(r, lambda k: k**(-5 / 3)) for _ in range(2)); s, d = (q * (1e-5 / np.sqrt(b.energy(q))) for q in (s, d)); spec = spec + np.bincount(iw, (b.w * b.keep * 0.5 * (np.abs(s)**2 + np.abs(d)**2).sum(0) / 2).ravel(), N**2)[:int((N / 3)**2) + 1]
    p = Trios(b, 2); n = p.n; pk = np.sqrt((p.kk**2).sum(0)); pw = np.where(p.kk[0] == 0, 1., 2.); sl, dl = low(b, s, n), low(b, d, n); u, tang, rec = V, [s, d], []; dot = lambda a, v: (pw * (np.conj(a) * v).real.sum(0)); cut = lambda e: [e[(pk >= lo) & (pk < hi)].sum() for lo, hi in BD]
    for i in range(NL * every + 1):
        if i % 2 == 0:
            p.advance(u, tang, 0 if i == NL * every else 2 * DT)
            if i % every == 0: q = [p.spec(v) for v in (p.vel[1][0], p.vel[1][1], p.vel[0])]; rec.append([cut(dot(dl, q[1])), cut(dot(sl, q[0])), cut(dot(sl, q[0] + q[2]))])
        if i < NL * every: u, tang = b.step(u, tang, DT, None)
    R.append(rec)
th = Theory(N, 0.0); cnt = np.bincount(iw[b.keep.ravel()], b.w.ravel()[b.keep.ravel()], N**2)[:th.K2 + 1]; W = spec; M = th.M[:, 1] / cnt[1]; F = np.geomspace(.25, 4, 65); R = np.array(R); rng = np.random.default_rng(0); J = [rng.integers(0, DRAWS, DRAWS) for _ in range(2000)]; ok = 0; print("lag                 ", " ".join("%6.3f" % q for q in t[::4]))
for j, (lo, hi) in enumerate(BD):
    o = (th.k >= lo) & (th.k < hi); G = lambda f: (W[o][:, None] * np.exp(-np.outer(M[o], t**2 / 2) / f**2)).sum(0) / W[o].sum(); ref = G(1.0); tl = [length(G(f), t, ref) for f in F]; inv = lambda l: np.interp(l, tl, np.log(F)); B = []; print("waves %g to %g\n  theory            " % (lo, hi), " ".join("%6.3f" % q for q in ref[::4]))
    for c in range(3):
        a = R[:, :, c, j]; f = a.mean(0); d_ = inv(length(np.array([a[q].mean(0) for q in J]), t, ref)); v = inv(length(f, t, ref)); l_, h_ = np.percentile(d_, [2.5, 97.5]); B.append((v, d_)); g_ = np.log(.87) <= l_ and h_ <= np.log(1.15); ok += g_ and c < 2
        print("  %-18s" % NM[c], " ".join("%6.3f" % q for q in (f / f[0])[::4]), "  f %.3f [%.3f, %.3f]" % tuple(np.exp((v, l_, h_))), ("pass" if g_ else "MISS") if c < 2 else "(no line)")
    e = B[0][1] - B[1][1]; l_, h_ = np.percentile(e, [2.5, 97.5]); g_ = l_ >= -.14 and h_ <= .14; ok += g_; print("  ln f(answer) - ln f(average) = %+.3f [%+.3f, %+.3f] %s" % (B[0][0] - B[1][0], l_, h_, "pass" if g_ else "MISS"))
print("single curves clear of carrying:", "pass" if ok == 12 else "MISS (%d of 12 lines hold)" % ok)
