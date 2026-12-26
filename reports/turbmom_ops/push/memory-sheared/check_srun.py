"""python check_srun.py linear : swirls on swirls switched off, every reading at finite shear against sheory.py with no forgetting (exact linear motion)
python check_srun.py twin   : answer along moving particles in shear against two true runs with +-h of the nudge
python check_srun.py resume DIR : stopped after window 0 and resumed = not stopped, bit for bit"""
import subprocess, sys
import numpy as np
from sbox import SBox
from box import CLASSES
import srun
sp = lambda k: k**4 / (1 + (k / 2)**2)**(17 / 6) * np.exp(-0.1 * k); mode = sys.argv[1]
if mode == "twin":
    b = SBox(48, 0.03, np.float64); r = np.random.default_rng(5); u = b.random(r, sp); u *= np.sqrt(1.5 / b.energy(u)); d = b.random(r, sp); d *= np.sqrt(1.5 / b.energy(d)); dt, n = 0.01, 40
    def go(u, d):
        b.setup(0.7, 0, 1); p = srun.Path(b); t = [d]
        for i in range(n + 1):
            if i % 2 == 0: p.advance(u, t[0], 0 if i == n else 2 * dt)
            if i < n: u, t = b.step(u, t, dt, None)
        return p.vel
    h = 1e-4; D = go(u, d)[1]; fd = (go(u + h * d, 0 * d)[0] - go(u - h * d, 0 * d)[0]) / (2 * h); e = np.sqrt(((D - fd)**2).mean() / (fd**2).mean()); print("particle answer in shear against twins, relative error %.1e, limit 2e-2: %s" % (e, "pass" if e < 2e-2 else "FAIL"))
elif mode == "resume":
    D = sys.argv[2]; a = lambda n, o: subprocess.check_call([sys.executable, "srun.py", "48", "0.03", "0.5", "7", str(n), "0.08", "0.01", "4", D + "/" + o, "A", "0.3"], stdout=subprocess.DEVNULL); a(1, "x"); a(2, "x"); a(2, "y"); x, y = (np.load(D + "/%s/w_7_0001.npz" % o) for o in "xy")
    print("resume bit for bit:", "pass" if all(np.array_equal(x[k], y[k]) for k in x.files) else "FAIL")
else:
    from sheory import Sheory
    N, nu, S, dt, nlag, every, nd = 64, 0.03, 0.8, 0.02, 2, 10, int(sys.argv[2]) if len(sys.argv) > 2 else 24; b = SBox(N, nu, nonlinear=False); r = np.random.default_rng(3); th = Sheory(N, nu); E = lambda k: k**-1.0 * np.exp(-0.05 * k)
    k = np.sqrt(np.maximum(np.arange(th.K2 + 1), 1)); U = E(k) / k**2 / N**3; U[0] = 0; t = np.linspace(0, nlag * every * dt, 9); G = {s: th.answers(U, s, t, "label", np.zeros((9, th.K2 + 1))) for s in (S, -S)}
    ref = {s: [th.trio(c, G[s], s, t, U)[::4] for c in CLASSES] for s in G}; one = {s: [th.singles(G[s], U, *srun.ED[j:j + 2])[::4] for j in (2, 3)] for s in G}; got = []; g1 = []; free = srun.Path.advance
    srun.Path.advance = lambda self, u, d, h: free(self, 0 * u, d, 0)                    # no swirl carries a particle here, as linear motion wants
    for i in range(nd):
        plane = ((0, 1), (1, 2), (2, 0))[i % 3]; b.setup(0.0, *plane); u, d = b.random(r, E), b.random(r, E); sg = [b.signs(r) for _ in CLASSES]; b.nonlinear = True; tg = [b.signed(c, u, sg[j]) for j, c in enumerate(CLASSES)] + [d]; b.nonlinear = False
        x, y = (srun.window(b, CLASSES, u, tg, sg, s, plane, None, nlag, every, dt)[0] for s in (S, -S)); got.append([(x["F"] + y["F"]) / 2, (x["F"] - y["F"]) / 2]); g1.append([(x["G"] + y["G"]) / 2, (x["G"] - y["G"]) / 2])
    got, g1 = np.array(got), np.array(g1); bad = tot = 0; lab = ("energy", "direction", "tensor", "turning")
    for j, c in enumerate(CLASSES):
        R = [(ref[S][j] + ref[-S][j]) / 2, (ref[S][j] - ref[-S][j]) / 2]
        for par, v in ((0, 0), (1, 1), (1, 2)):
            for l in ((0, 1, 2) if par == 0 else (1, 2)):
                x = got[:, par, l, j, v] / R[0][0, 0]; T = R[par][l, v] / R[0][0, 0]; m, e = x.mean(), x.std(ddof=1) / nd**.5; z = (m - T) / e; tot += 1; bad += abs(z) > 3; print("trio %s %-9s S t %.2f: box %+.4f +- %.4f, exact linear %+.4f, %+.1f sd" % (c, lab[v], S * l * every * dt, m, e, T, z))
    for i, j in enumerate((2, 3)):
        for v in range(4):
            par = int(v > 0); T = ((one[S][i] + one[-S][i]) / 2, (one[S][i] - one[-S][i]) / 2)[par][2, v] / one[S][i][0, 0]; q = (g1[:, 0, 0, 0, j]).mean(); x = g1[:, par, 2, v, j] / q; m, e = x.mean(), x.std(ddof=1) / nd**.5; tot += 1; z = (m - T) / e; bad += abs(z) > 3; print("single %s to %s %-9s: box %+.4f +- %.4f, exact linear %+.4f, %+.1f sd" % (*srun.ED[j:j + 2], lab[v], m, e, T, z))
    print("%d of %d beyond 3 sd (limit 1): %s" % (bad, tot, "pass" if bad <= 1 else "FAIL"))
