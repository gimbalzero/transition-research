"""Checks of the program before any flow is run for its result.  Prints pass/fail and residuals only."""
import sys, time, itertools
import numpy as np, scipy.linalg as sl
from switch_channel import *
bad = []
def say(name, val, lim):
    ok = val < lim; print(f"{'pass' if ok else 'FAIL'}  {name}: {val:.2e} (limit {lim:.0e})", flush=True); bad.extend([] if ok else [name])

# 1. trio sums against a plain double loop over waves, for every class
c = Channel(180, 3.0, 1.7, 5, 6, 33, 1e-3, edges=(250., 130., 80.)); c.noise(1.0, 3, 12.0); u = c.vel(); K = 6
print("groups filled:", np.bincount(c.group[c.group >= 0], minlength=5))
full = {}
for i in range(-5, 6):
    for k in range(-6, 7):
        m = abs(i) * 13 + (k if i >= 0 else -k) + K; full[i, k] = (u[:, m] if i >= 0 else u[:, m].conj(), c.group[m])
direct = {q: np.zeros((3, 3, c.nm, c.N), complex) for q in CLASSES + ["mean"]}
for (i, k), (a, ga) in full.items():
    for (p, q), (b, gb) in full.items():
        I, J = i + p, k + q
        if not (0 <= I <= 5 and abs(J) <= 6): continue
        m = I * 13 + J + K; gc = c.group[m]
        if min(ga, gb, gc) < 0: direct["mean"][:, :, m] += a[None] * b[:, None]
        else: direct[classify(ga, gb, gc)][:, :, m] += a[None] * b[:, None]
c.weights({}); T = c.tensors(1); tot = sum(direct.values()); say("all trios, product by grid against double loop", abs(T - tot).max() / abs(tot).max(), 1e-12)
for q in CLASSES:
    c.weights({"all": 0.0, q: 1.0}); T = c.tensors(0); say(f"class {q}: grid against double loop", abs(T - direct[q]).max() / abs(direct[q]).max(), 1e-12)
c.weights({"SS": .3, "SWx": 1.7, "SWc": .9, "like_long": .2, "like_fine": 1.1, "far_x": 0., "far_c": .5}); T = c.tensors(1)
want = direct["mean"] + sum(e * direct[q] for q, e in zip(CLASSES, (.3, 1.7, .9, .2, 1.1, 0., .5))); say("mixed weights", abs(T - want).max() / abs(want).max(), 1e-12)

# 2. energy class by class: sum over waves of Re u* . force, integrated in height, against the sum of absolute values (more heights: products resolved)
c = Channel(180, 3.0, 1.7, 5, 6, 65, 1e-3, edges=(250., 130., 80.)); c.noise(1.0, 3, 12.0); u = c.vel(); fl = c.group >= 0
for q in CLASSES:
    c.weights({"all": 0.0, q: 1.0}); F = c.force(c.tensors(0)); e = (c.herm[:, None] * (u.conj() * F).real.sum(0) * c.wq)[fl]; say(f"energy kept by class {q}", abs(e.sum()) / abs(e).sum(), 1e-12)
say("divergence", abs(1j * c.kx[:, None] * u[0] + u[1] @ c.D.T + 1j * c.kz[:, None] * u[2])[fl].max() / abs(u[0][fl]).max(), 1e-10)

# 3. growth of a known wave: Orr-Sommerfeld, parabola with centre-speed Reynolds number 10000, kx = 1 (published growth 0.00373967 of the centre speed), and an
#    oblique one by its own eigenvalue.  In wall units the parabola is U = Rt/2 (1 - y^2), Rt^2/2 = 10000: it balances the program's force, so nothing is held.
for kz in (0, 1):
    Rt = np.sqrt(20000.); Uc = Rt / 2; N = 97; dt = 0.02 / Uc; ch = Channel(Rt, 2 * np.pi, 2 * np.pi, 2, 2, N, dt); y, D = ch.y, ch.D; D2 = ch.D2; k2 = 1.0 + kz; I = np.eye(N); U = Uc * (1 - y ** 2)
    A = 1j * (np.diag(U) @ (D2 - k2 * I) + 2 * Uc * I) - (D2 @ D2 - 2 * k2 * D2 + k2 ** 2 * I) / Rt; B = D2 - k2 * I
    for r, row in ((0, I[0]), (N - 1, I[-1]), (1, D[0]), (N - 2, D[-1])): A[r] = row; B[r] = 0
    lam, V = sl.eig(-A, B); ok = np.isfinite(lam) & (abs(lam) < 10 * Uc) & (abs(lam) > 1e-6); j = np.flatnonzero(ok)[np.argmax(lam[ok].real)]; s0 = lam[j]
    if kz == 0: say("Orr-Sommerfeld growth against the published number", abs(s0.real / Uc - 0.00373967) / 0.00373967, 1e-5)
    M = s0 * I + 1j * np.diag(U) + (k2 * I - D2) / Rt; f = np.zeros(N, complex); f[1:-1] = np.linalg.solve(M[1:-1, 1:-1], (-1j * kz * (-2 * Uc * y) * V[:, j])[1:-1])
    sc = 1e-7 / abs(V[:, j]).max(); v = np.zeros((ch.nm, N), complex); g = v.copy(); m = 1 * 5 + 2 + kz; v[m] = sc * V[:, j]; g[m] = sc * f
    ch.from_v_g(v, g, U.copy()); a0 = ch.vel()[1, m]; ch.steps(500); a1 = ch.vel()[1, m]; r = np.log((a1 * a0.conj()).sum() / (abs(a0) ** 2).sum()); want = s0 * 500 * dt
    say(f"wave (1,{kz}) after 500 steps against its eigenvalue", abs(np.exp(r - want) - 1), 1e-3)
    if kz: g1 = ch.get()[2][m]; g1 = g1[0] + 1j * g1[1]; say("omega_y of the oblique wave", abs(g1 - g[m] * np.exp(want)).max() / abs(g[m]).max(), 1e-3)

# 4. order in time, single against double, resume
def run(dt, n, real="double", split=False, w={}):
    c = Channel(180, 3.0, 1.7, 5, 6, 65, dt, shift=9.0, real=real, edges=(250., 130., 80.)); c.weights(w); c.noise(0.3, 5, 14.0)
    if split: c.steps(n // 2); s = c.get(); c = Channel(180, 3.0, 1.7, 5, 6, 65, dt, shift=9.0, real=real, edges=(250., 130., 80.)); c.weights(w); c.set(s); n -= n // 2
    c.steps(n); return c.vel()
W = {"far_x": .3}; a, b, d = run(4e-4, 50, w=W), run(2e-4, 100, w=W), run(1e-4, 200, w=W); say("halving the step: change by less than 1/3.5", abs(b - d).max() / abs(a - b).max(), 1 / 3.5)
f = run(2e-4, 100, "float", w=W); say("single precision against double, 100 steps", abs(f - b).max() / abs(b).max(), 1e-4)
say("resume, bit for bit", float(abs(run(2e-4, 100, "float", True, W) - f).max()), 1e-300)
print("ALL PASS" if not bad else f"FAILED: {bad}"); sys.exit(bool(bad))
