"""Audition 27a (frozen at db38adc): synthetic read-back of the a24 statistic. S1: analytic temporal mixing layer U = erf(eta)/2,
-uv = A exp(-eta^2) with A = (d delta_omega/dt)/(2 pi), d delta_omega/dt = 0.09 dU (eta = y/delta, delta_omega = sqrt(pi) delta;
exact self-similar balance dU/dt = -d(uv)/dy). S2: RM94 SHL05 case1 uvw.13. Truth = dense noise-free read at window 0.1.
Degraded: N in {15, 25, 40} points evenly over +-2 delta_omega about the stress peak; uv noise {0, 3, 6}% of peak; U noise 0.5%
dU; seeds 0..19. Criteria V1, V2 as frozen."""
import numpy as np
import scipy, sys
print(f'python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}')
from scipy.special import erf
import a24_common as C
import a27_common as R
eta = np.linspace(-4, 4, 2000); Aamp = 0.09 / (2 * np.pi)
S1 = (eta, 0.5 * erf(eta), -Aamp * np.exp(-eta ** 2), C.NU0)
s2 = [s for s in C._shl05("case1") if s["label"] == "uvw.13"][0]
y2, U2, uv2 = C.orient(s2["y"], s2["U"], s2["uv"], "ml", +1); S2 = (y2, U2, uv2, s2["nu"])
rows = []
for name, (y, U, uv, nu) in (("S1 analytic", S1), ("S2 RM94 uvw.13", S2)):
    truth = R.read([(y, U, uv, nu)])[0.1][0]
    n, dw, ypk = C.raw_points_in_window(y, U, uv)
    print(f"{name}: truth (dense, window 0.1) {truth:.3f}; dense forks " + ", ".join(f"{w}: {R.read([(y, U, uv, nu)])[w][0]:.3f}" for w in R.WINDOWS))
    for N in (15, 25, 40):
        for su in (0.0, 0.03, 0.06):
            ok = 0; within = 0; tot = 0; res = []
            for seed in range(20):
                rng = np.random.default_rng(seed)
                yy = np.linspace(ypk - 2 * dw, ypk + 2 * dw, N)
                UU = np.interp(yy, y, U) + rng.normal(0, 0.005 * (U.max() - U.min()), N)
                vv = np.interp(yy, y, uv) + rng.normal(0, su * np.max(np.abs(uv)), N)
                r = R.read([(yy, UU, vv, nu)], kind="ml"); p, f = R.rrel(r); v = r[0.1][0]
                err = abs(v / truth - 1) if np.isfinite(v) else np.inf
                rows.append((name, N, su, p, err)); res.append(v)
            rr = [x for x in rows if x[0] == name and x[1] == N and x[2] == su]
            fin = np.array([v for v in res if np.isfinite(v)])
            print(f"   N {N:2d} uv-noise {su:.2f}: finite {len(fin):2d}/20, median read {np.median(fin) if len(fin) else np.nan:.3f}, "
                  f"pass R-rel {sum(x[3] for x in rr):2d}, |err|<=0.25 {sum(x[4] <= 0.25 for x in rr):2d}")
noisy = [x for x in rows if x[2] > 0]
passed = [x for x in noisy if x[3]]; bad = [x for x in noisy if x[4] > 0.25]
v1 = sum(x[4] <= 0.25 for x in passed) / len(passed) if passed else np.nan
v2 = sum(not x[3] for x in bad) / len(bad) if bad else np.nan
print(f"\nnoisy reads {len(noisy)}; passing R-rel {len(passed)}; V1 (passing reads within 25%) = {v1:.2f} (needs >= 0.90) -> {'HOLDS' if v1 >= 0.9 else 'FAILS'}")
print(f"reads off by > 25% (incl. non-finite): {len(bad)}; V2 (of those, rejected by R-rel) = {v2:.2f} (needs >= 0.70) -> {'HOLDS' if v2 >= 0.7 else 'FAILS'}")
def vv(sel):
    pa = [x for x in sel if x[3]]; ba = [x for x in sel if x[4] > 0.25]
    a = sum(x[4] <= 0.25 for x in pa) / len(pa) if pa else np.nan; b = sum(not x[3] for x in ba) / len(ba) if ba else np.nan
    return a, b, len(sel), len(pa), len(ba)
for lab, sel in (("measured-like (N 15-25, noise 3-6%)", [x for x in rows if x[1] in (15, 25) and x[2] > 0]),
                 ("DNS-like (N 40, noise 0)", [x for x in rows if x[1] == 40 and x[2] == 0])):
    a, b, n, npass, nbad = vv(sel)
    print(f"split (coordinator addition): {lab}: reads {n}, pass R-rel {npass}, V1 {a:.2f}; off > 25% {nbad}, V2 {b:.2f}")
if not (v1 >= 0.9): print("OUTCOME: V1 fails -> R-rel not sufficient; noisy/measured readings UNUSABLE; only noise-free readings count")
elif v2 >= 0.7: print("OUTCOME: V1 and V2 hold -> R-rel ADOPTED")
else: print("OUTCOME: V1 holds, V2 fails -> R-rel adopted, reported as conservative in the wrong direction")
