"""Checks of box.py that print no result about memory. python check_box.py"""
import time
import numpy as np
from box import Box, CLASSES, EPS
ok = lambda name, v, lim: print("%-66s %.1e  limit %.0e  %s" % (name, v, lim, "pass" if v <= lim else "FAIL"))
b = Box(96, 0.02, np.float64); r = np.random.default_rng(1)
sp = lambda k: k**4 / (1 + (k / 3) ** 2) ** (17 / 6 + 0.0) * np.exp(-0.05 * k) * 1e-2
u = b.random(r, sp); u *= 1 / np.sqrt(b.energy(u)); d = b.random(r, sp)
N = b.B(u, u); ok("nonlinear work, whole", abs(b.ip(u, N)) / np.sqrt(b.ip(u, u) * b.ip(N, N)), 1e-12)
ok("divergence", np.abs((b.k * N).sum(0)).max() / np.abs(N).max(), 1e-12)
for c in CLASSES:
    n = b.nudge(c, u); ok("class %s: energy of a nudge, trio by trio kept" % c, abs(b.ip(u, n)) / np.sqrt(b.ip(u, u) * b.ip(n, n)), 1e-12)
    out = "S" if c == "S" else "B"
    ok("class %s: reading = work of the nudge on its shell" % c, abs(b.reading(c, u) / b.ip(b.cut(u, out), n) - 1), 1e-10)
    h = 1e-4; fd = (b.reading(c, u + h * d) - b.reading(c, u - h * d)) / (2 * h)
    ok("class %s: first-order reading against differences" % c, abs(b.reading(c, u, d) / fd - 1), 1e-6)
z = b.signs(r); g = b.spec(b.phys((z * u).astype(b.ct))); ok("signs keep the field real", np.abs(g - z * u).max() / np.abs(u).max(), 1e-12)
for c in CLASSES:
    n = b.signed(c, u, z); ok("class %s signed: energy trio by trio" % c, abs(b.ip(z * u, z * n)) / np.sqrt(b.ip(u, u) * b.ip(n, n)), 1e-12)
v, (t,) = b.step(u, [d], 0.01, None); h = 1e-5
vp, _ = b.step(u + h * d, [], 0.01, None); vm, _ = b.step(u - h * d, [], 0.01, None)
fd = (vp - vm) / (2 * h); ok("tangent step against differences", np.sqrt(b.ip(fd - t, fd - t) / b.ip(t, t)), 1e-7)
e = []
ref = u
for _ in range(32): ref, _x = b.step(ref, [], 0.04 / 32, None)
for n in (2, 4, 8):
    a = u
    for _ in range(n): a, _x = b.step(a, [], 0.04 / n, None)
    e.append(np.sqrt(b.ip(a - ref, a - ref)))
print("order of the step: %.2f %.2f (3 expected)" % (np.log2(e[0] / e[1]), np.log2(e[1] / e[2])))
p = [b.energy(b.noise(r, 1)) for _ in range(300)]
ok("power of the stirring against its expectation (300 draws)", abs(np.mean(p) / b.noise_norm() - 1), 3 * np.std(p) / np.mean(p) / 300**.5)
f = b.noise(r, 1); g = b.spec(b.phys(f)); ok("stirring is a real field", np.abs(f - g).max(), 1e-12)
for N in (96, 128):
    s = Box(N, 0.01); x = s.random(r, sp); T = [x] * 5
    s.step(x, T, .001, r); a = time.time(); s.step(x, T, .001, r); print("N %d: one step, base and 5 nudges, 1 core: %.1f s" % (N, time.time() - a))
