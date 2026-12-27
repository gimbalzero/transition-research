"""Checks of sheory.py that use no measured memory. python check_sheory.py DIR (DIR: Dashiell's theory.py and tri.cpp)"""
import sys, time
import numpy as np
from sheory import Sheory
sys.path.insert(0, sys.argv[1]); import theory as D
bad = 0
def ok(name, v, lim):
    global bad; bad += not v <= lim; print("%-88s %.1e  limit %.0e  %s" % (name, v, lim, "pass" if v <= lim else "FAIL"), flush=True)
N, nu, T, nt = 48, 0.0169, 0.36, 13; th = Sheory(N, nu); old = D.Theory(N, nu); k = np.maximum(np.sqrt(np.arange(th.K2 + 1)), 1)
U = np.maximum(k, 1.5)**(-11 / 3) * np.exp(-5.2 * k * nu**.75); U[0] = 0; U *= 2 / (U * th.cnt).sum(); t = np.linspace(0, T, nt)
H = th.rates0(U, t); G1 = th.answers(U, 0.0, t, "1c"); GS = old.memory(U, t)
sh = [(2.5, 5), (5, 8), (8, 12.7), (12.7, 16)]; q = np.arange(th.K2 + 1)
a = [th.singles(G1, U, *s)[:, 0] for s in sh]; b = [((th.cnt * U * 2)[:, None] * GS)[(q >= s[0]**2) & (q < s[1]**2)].sum(0) for s in sh]
ok("no shear: 1c's single answers = Dashiell's program for Kaneda's memory", max(np.abs(x / x[0] - y / y[0]).max() for x, y in zip(a, b)), 3e-3)
g, l = old.tables(U, GS)
for c in "LME":
    x, y = th.trio(c, G1, 0.0, t, U)[:, 0], D.direct(c, g, l)[D.OUT[c]]; ok("no shear: trio answer %s = Dashiell's program, start included" % c, np.abs(x / y[0] - y / y[0]).max(), 5e-3)
# half step in age
S = 0.5; odd = lambda n, way, f: (lambda s, H: (f(th.answers(U, S, s, way, H), S, s) - f(th.answers(U, -S, s, way, H), -S, s)) / 2)(*(lambda s: (s, th.rates0(U, s)))(np.linspace(0, T, n)))
for way in ("1c", "size"):
    f = lambda G, S_, s: np.concatenate([th.singles(G, U, 5, 12.7)[:, 1:3], th.trio("E", G, S_, s, U)[:, 1:3]], 1) / np.array([th.singles(G, U, 5, 12.7)[0, 0]] * 2 + [th.trio("E", G, S_, s, U)[0, 0]] * 2)
    x, y = odd(nt, way, f), odd(2 * nt - 1, way, f)[::2]; ok("%s: first order in S, age step halved, relative to its largest" % way, (np.abs(x - y).max(0) / np.abs(y).max(0)).max(), 2e-2)
# no forgetting, no viscosity: linear motion against the closed solution of a sheared wave
H0 = 0 * H; th.nu = 0.0; G = th.answers(U, S, t, "size", H0)[-1]; k0 = th.kr; kt = th.waves(S, T, k0); z0 = (k0**2).sum(1); z = (kt**2).sum(1); v = G @ np.array([0, 1., 0])[None, :, None]; P0 = th.proj(k0)
ok("linear motion: wall-normal part follows v k^2 = constant", np.abs(G[:, 1, :] * z[:, None] - P0[:, 1, :] * z0[:, None]).max() / z0.max(), 1e-4)
print("ALL PASS" if not bad else "%d FAILED" % bad)
