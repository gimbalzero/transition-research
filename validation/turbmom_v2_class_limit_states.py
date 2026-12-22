"""The judge's three plain-shear states in the closed form (turbmom_v2_class_limit.py) and in the full stress equations; and T1, T3 over the sources' range with b33 treated in three ways."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from turbmom_v2_class_limit import constants, line, pipe, settles, window
from turbmom_v2_route_a_screen import SHEAR, rate, sources

src = np.array(list(sources().values()))
b33 = -src[:, 0] - src[:, 1]
print("1. b33 in the seven sources: " + " ".join(f"{v:+.3f}" for v in b33) + f"; mean {b33.mean():+.3f}, standard deviation {b33.std(ddof=1):.3f}")
print("\n2. The judge's states, exact symmetries kept")
pi = src[:, 3].mean()
for s in ((0.154, -0.227, -0.156), (0.089, -0.121, -0.167), (0.088, -0.098, -0.172)):
    D, E, B = s[0] - s[1], s[0] + s[1], -s[2]
    l = line(D, E)
    g5, g4, g3s = constants(D, E, B, l)
    g = dict(g1=l * pi - 2 * (pi - 1), g1s=0.0, g3s=g3s, g4=g4, g5=g5)
    b0 = np.array([[s[0], s[2], 0], [s[2], s[1], 0], [0, 0, -E]])
    M, lo, hi = window(D, E, B, l)
    m = -1.0
    st = np.array([[m / l + E / 2, -0.05, 0], [-0.05, -m / l + E / 2, 0], [0, 0, -E]])
    print(f"   {s}: b33 {-E:+.3f} ({(-E - b33.mean()) / b33.std(ddof=1):+.1f} sd); l {l:.2f} g1 {g['g1']:.2f} g3* {g3s:.2f} g4 {g4:.2f} g5 {g5:.2f}; balance {abs(rate(b0, SHEAR, 2 * B / pi, g)).max():.0e}")
    print(f"      formula: M {M:.2f}, window {lo:+.2f} to {hi:+.2f}, pipe {pipe(D, E, l):.2f}; full equations marched at R = -1: |b12| settles at {settles(-1.0, st, pi, g):.3f}, at -1.04 below the end: {settles(lo - 0.04, st, pi, g):.3f}")
print("\n3. T1 over the range of the sources, |b12| up to 0.165, for three readings of 'range'")
a, c = np.meshgrid(np.linspace(src[:, 0].min(), src[:, 0].max(), 401), np.linspace(src[:, 1].min(), src[:, 1].max(), 401), indexing="ij")
D, E = (a - c).ravel(), (a + c).ravel()
B = -src[:, 2].min()
for name, ok in (("b11, b22 and b33 each inside their range", (E >= -b33.max()) & (E <= -b33.min())), ("b11, b22 inside, b33 <= 0 (what the first version did, unsaid)", E >= 0), ("b11, b22 inside, b33 free", 9 * D + 21 * E > 0)):
    d, e = D[ok], E[ok]
    l = line(d, e)
    M, lo, hi = window(d, e, B, l)
    i = np.nanargmax(M)
    print(f"   {name}: largest M {M[i]:.2f} at b11 {(d[i] + e[i]) / 2:+.3f} b22 {(e[i] - d[i]) / 2:+.3f} b33 {-e[i]:+.3f}; lowest end {np.nanmin(lo):+.2f}, highest end {np.nanmax(hi):+.2f}; admissible (g3* >= 0) share {np.mean(constants(d, e, B, l)[2] >= 0):.0%}")
print("\n4. T3 for the same three readings, symmetries dropped: largest pipe share with R = -1 kept, any l")
L = np.linspace(0.8, 60, 1500)
for name, ok in (("all three inside", (E >= -b33.max()) & (E <= -b33.min())), ("b33 <= 0", E >= 0), ("b33 free", D > 0)):
    best = max((pipe(d, e, L[k]).max() for b in (-src[:, 2].max(), B) for d, e in zip(D[ok][::211], E[ok][::211]) for k in [window(d, e, b, L)[0] >= 1] if k.any()), default=np.nan)
    print(f"   {name}: {best:.2f}; largest share for any constants {max(0.655, (0.655 - 60 * np.minimum(D[ok] / 4 + 0.2325 * E[ok], 0)).max()):.3f}; D/4 + 0.2325 E at least {(D[ok] / 4 + 0.2325 * E[ok]).min():.3f}")
print("\n5. How far from the seven sources must b33 go for M = 1? Fixed b11 - b22 and b12 at the mean:")
D0, B0 = (src[:, 0] - src[:, 1]).mean(), -src[:, 2].mean()
es = np.linspace(-0.14, 0.09, 4601)
ok = 9 * D0 + 21 * es > 0.3
M = window(D0, es, B0, line(D0, es))[0]
j = np.flatnonzero(ok & (M >= 1)).max()
print(f"   b33 = {-es[j]:+.3f}, {(-es[j] - b33.mean()) / b33.std(ddof=1):+.1f} sd of b33; largest measured {b33.max():+.3f}")
print("\n6. |b12| needed for R = -1 over the largest a real velocity field allows, all three normal stresses inside their range:")
bs, best = np.linspace(0.1, 2, 9501), np.inf
ok = (E >= -b33.max()) & (E <= -b33.min())
for d, e in zip(D[ok][::53], E[ok][::53]):
    M = window(d, e, bs, line(d, e))[0]
    best = min(best, bs[np.argmax(M >= 1)] / np.sqrt(((d + e) / 2 + 1 / 3) * ((e - d) / 2 + 1 / 3)))
print(f"   at least {best:.2f} times")
from turbmom_v2_class_limit import ends

print("\n7. Against a published closed form: Speziale & Mac Giolla Mhuiris (ICASE 88-27, 1988), Omega/S = -R/2, equilibrium for -0.0904 to 0.3761")
print("   simplified LRR model, C1 1.8, C2 0.6 (here g1 3.6, g3 4 C2/3 = 0.8, g4 = g5 = 2 C2 = 1.2), Ce1 1.45, Ce2 1.90")
p = 0.90 / 0.45
l = (3.6 + 2 * (p - 1)) / p
M, lo, hi = ends(1.2, (2 - 1.2) / (3 * l), 0.0, l)
print(f"   this page's formula: {-hi / 2:.4f} to {-lo / 2:.4f}")
from scipy.optimize import brentq, minimize

print("\n8. The judge's corrections, recomputed")
Mof = lambda b11, b22, b12: float(window(b11 - b22, b11 + b22, -b12, line(b11 - b22, b11 + b22))[0])
Bm = -src[:, 2].mean()
for t in (0.0, -0.020):
    f = lambda D: float(window(D, -t, Bm, line(D, -t))[0]) - 1
    print(f"   mean |b12|, b33 {t:+.3f}: M >= 1 once b11 - b22 <= {brentq(f, 0.06, 0.4):.3f} (sources {(src[:, 0] - src[:, 1]).min():.3f} to {(src[:, 0] - src[:, 1]).max():.3f})")
mu, sd = src[:, :3].mean(0), src[:, :3].std(0, ddof=1)
sd4, mu4 = np.append(sd, b33.std(ddof=1)), np.append(mu, b33.mean())
z = lambda s: (np.array([*s, -s[0] - s[1]]) - mu4) / sd4
best = None
for s0 in ((0.09, -0.08, -0.18), (0.12, -0.12, -0.17), (0.15, -0.2, -0.16)):
    r = minimize(lambda v: v[3], [*s0, 5], constraints=[{"type": "ineq", "fun": lambda v: v[3] - z(v[:3])}, {"type": "ineq", "fun": lambda v: v[3] + z(v[:3])}, {"type": "ineq", "fun": lambda v: Mof(*v[:3]) - 1}], method="SLSQP")
    if r.success and (best is None or r.x[3] < best[3]):
        best = r.x
print(f"   nearest state with M >= 1, largest distance in any of the four components: b11 {best[0]:+.3f} b22 {best[1]:+.3f} b12 {best[2]:+.3f} b33 {-best[0] - best[1]:+.3f}, {best[3]:.1f} sd (scatter between sources, three of the seven from one paper)")
for name, ok in (("b33 in range", (E >= -b33.max()) & (E <= -b33.min())), ("b33 free", 9 * D + 21 * E > 0)):
    d, e = D[ok], E[ok]
    top = np.sqrt(((d + e) / 2 + 1 / 3) * ((e - d) / 2 + 1 / 3))
    print(f"   |b12| at the realisable limit, {name}: largest M {np.nanmax(window(d, e, top, line(d, e))[0]):.2f}")
L = np.concatenate([np.linspace(0.8, 60, 3000), [1e3, 1e6]])
for name, ok in (("b33 in range", (E >= -b33.max()) & (E <= -b33.min())), ("b33 free", D > 0)):
    pos, any_ = -9, -9
    for d, e in zip(D[ok][::97], E[ok][::97]):
        for bb in (B, -src[:, 2].max()):
            h = window(d, e, bb, L)[2]
            any_, pos = max(any_, h.max()), max(pos, h[2 - L * d >= 0].max())
    print(f"   T2 over the range, {name}: upper end at most {pos:+.2f} with g5 >= 0, {any_:+.2f} for any g5")
