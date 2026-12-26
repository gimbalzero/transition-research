"""Checks of sbox.py; they print no result about memory. python check_sbox.py"""
import time
import numpy as np
from sbox import SBox
from box import CLASSES
from scipy.integrate import solve_ivp
bad = 0
def ok(name, v, lim):
    global bad; bad += not v <= lim; print("%-78s %.1e  limit %.0e  %s" % (name, v, lim, "pass" if v <= lim else "FAIL"))
N = 48; b = SBox(N, 0.03, np.float64); r = np.random.default_rng(1); sp = lambda k: k**4 / (1 + (k / 2)**2)**(17 / 6) * np.exp(-0.1 * k)
u = b.random(r, sp); u *= np.sqrt(1.5 / b.energy(u)); d = b.random(r, sp); nrm = lambda x: np.sqrt(b.ip(x, x)); cp = lambda x: x.copy()
# 1 linear motion against an independent high-order solution, wave by wave, three planes
lin = SBox(N, 0.03, np.float64, nonlinear=False)
for (p, q) in ((0, 1), (1, 2), (2, 0)):
    lin.setup(0.7, p, q); v, t = cp(u), [cp(d)]
    for _ in range(40): v, t = lin.step(v, t, 0.02, None)
    e = 0
    for j in np.random.default_rng(2).choice(np.nonzero(b.keep.ravel())[0], 12, replace=False):
        i = np.unravel_index(j, b.keep.shape); k0 = lin.k0[(slice(None),) + i].astype(float); w = np.zeros(3); w[q] = k0[p]
        def f(t_, y):
            k = k0 - 0.7 * t_ * w; k2 = k @ k; o = 2 * k * k[p] * 0.7 * y[q] / k2 - 0.03 * k2 * y; o[p] -= 0.7 * y[q]; return o
        for x, y in ((u, v), (d, t[0])):
            s = solve_ivp(f, (0, 0.8), x[(slice(None),) + i].astype(complex), rtol=1e-11, atol=1e-16).y[:, -1]; e = max(e, np.abs(s - y[(slice(None),) + i]).max() / np.abs(s).max())
    ok("exact linear motion, plane %d%d, 12 waves, base and nudge, S t = 0.56" % (p, q), e, 1e-6)
# 2 shear off = Dashiell's step
from box import Box
o = Box(N, 0.03, np.float64); b.setup(0.0, 0, 1); x, (y,) = b.step(u, [d], 0.01, None); X, (Y,) = o.step(u, [d], 0.01, None)
ok("shear off: same numbers as the box without shear", max(np.abs(x - X).max(), np.abs(y - Y).max()), 0)
# 3 tangent against differences, order in time, divergence, energy of trios at a sheared moment
b.setup(0.7, 0, 1); h = 1e-5
def go(x, tang, n, T): 
    b.at_time(0.0)
    for _ in range(n): x, tang = b.step(x, tang, T / n, None)
    return x, tang
D = go(u, [d], 10, 0.2)[1][0]; fd = (go(u + h * d, [], 10, 0.2)[0] - go(u - h * d, [], 10, 0.2)[0]) / (2 * h); ok("tangent over 10 sheared steps against differences", nrm(fd - D) / nrm(D), 1e-7)
ref = go(u, [], 128, 0.4)[0]; e = [nrm(go(u, [], n, 0.4)[0] - ref) for n in (8, 16, 32)]; print("order of the sheared step: %.2f %.2f (3 expected)" % (np.log2(e[0] / e[1]), np.log2(e[1] / e[2]))); bad += np.log2(e[1] / e[2]) < 2.7
x = go(u, [], 20, 0.4)[0]; ok("divergence against the present waves", np.abs((b.k * x).sum(0)).max() / np.abs(b.k2**.5 * np.abs(x).max(0)).max(), 1e-12)
b = SBox(64, 0.03, np.float64); u = b.random(r, sp); u *= np.sqrt(1.5 / b.energy(u)); d = b.random(r, sp); b.setup(0.7, 0, 1); x = go(u, [], 20, 0.4)[0]      # class S needs waves of 16 and more
for c in CLASSES:
    n = b.nudge(c, x); ok("class %s at S t = 0.28: exchange keeps energy trio by trio" % c, abs(b.ip(x, n)) / (nrm(x) * nrm(n)), 1e-12)
    f = (b.reading3(c, x + h * d) - b.reading3(c, x - h * d)) / (2 * h); g = b.reading3(c, x, d); ok("class %s: three readings, first order against differences" % c, np.abs(g - f).max() / np.abs(f).max(), 1e-6)
    ok("class %s: plain reading = Dashiell's" % c, abs(b.reading(c, x, d) / g[0] - 1), 1e-12)
b = SBox(N, 0.03, np.float64); u = b.random(r, sp); u *= np.sqrt(1.5 / b.energy(u))
# 4 -S on the mirrored field = mirror of +S on the field (reflection x_a -> -x_a), the symmetry that makes first order odd in S
def mirror(q):
    i = [(-np.arange(N)) % N] * 2; p = b.phys(q); p = np.roll(p[:, :, ::-1, :], 1, axis=2); p[1] = -p[1]; return b.spec(p)
def run(x, S):
    b.setup(S, 1, 2); 
    for _ in range(10): x = b.step(x, [], 0.02, None)[0]
    return x
A = mirror(run(u, 0.7)); B = run(mirror(u), -0.7); ok("mirror image: +S and -S", nrm(A - B) / nrm(A), 1e-12)
s = SBox(96, 0.0169); x = s.random(r, sp); s.setup(0.5, 0, 1); T = [x] * 4; s.step(x, T, .001, s.draw(r)); a = time.time(); s.step(x, T, .001, s.draw(r)); print("N 96, one sheared step, base and 4 nudges, 1 core: %.1f s" % (time.time() - a))
print("ALL PASS" if not bad else "%d FAILED" % bad)
