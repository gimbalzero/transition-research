"""Does my trio reading (sbox.reading3, the frozen program of set B) count carrying by large swirls as forgetting? After Dashiell's test (check_carry.py, c395fab): a weak field, waves 5 and up, in one steady large flow V (|k| = 1), no viscosity, no stirring.
Lines, written before the run (Dashiell's): class E length against the theory's, unsheared: within 15% = sound; below 0.67 = counts carrying as forgetting, set B stays stopped.
Printed beside: single swirls along the particles (the reading of sets A and C, untouched by this fault if the length is within 15%)."""
import numpy as np
from sbox import SBox
from sheory import Sheory
import srun
N, T, DT, NL, EV, DRAWS = 64, 0.36, 0.012, 5, 1.0, 3
b = SBox(N, 0.0); g = np.arange(N) * 2 * np.pi / N; z, y, x = np.meshgrid(g, g, g, indexing="ij"); V = b.proj(b.spec(np.stack([np.sin(z) + np.cos(y), np.sin(x) + np.cos(z), np.sin(y) + np.cos(x)]).astype(np.float32))); V = V * b.rt(np.sqrt(EV / b.energy(V)))
kk = np.sqrt(b.k20); sp = lambda k: k**(-5 / 3); every = int(round(T / NL / DT)); F, G, E = [], [], 0
for m in range(DRAWS):
    r = np.random.default_rng([6, m]); w = b.random(r, sp) * (kk >= 5) * b.rt(1e-1); u = V + w * b.rt(np.sqrt(1e-6 / b.energy(w))); d = b.random(r, sp) * (kk >= 5); d = d * b.rt(np.sqrt(1e-6 / b.energy(d))); sg = [b.signs(r)]; tg = [b.signed("E", u, sg[0]), d]
    rec, _ = srun.window(b, ["E"], u, tg, sg, 0.0, (0, 1), None, NL, every, DT); F.append(rec["F"][:, 0, 0]); G.append(rec["G"][:, 0, 2:4]); E = E + np.bincount(np.rint(b.k20).astype(int).ravel(), (b.w * b.keep * 0.5 * (np.abs(w * b.rt(np.sqrt(1e-6 / b.energy(w))))**2).sum(0)).ravel())
th = Sheory(N, 0.0); U = E[:th.K2 + 1] / DRAWS / np.maximum(th.cnt, 1); U[0] = 0; U[1] = EV / th.cnt[1]; t = np.linspace(0, T, NL + 1); h = th.answers(U, 0.0, t, "1c"); W = U.copy(); W[1] = 0
ref = th.trio("E", h, 0.0, t, W)[:, 0]; one = np.stack([th.singles(h, W, *s)[:, 0] for s in ((5, 8), (8, 12.7))], 1); w = np.full(NL + 1, T / NL); w[[0, -1]] /= 2; L = lambda v: (v / v[0]) @ w; F, G = np.mean(F, 0), np.mean(G, 0)
q = L(F) / L(ref); print("trio E, length against the theory's: %.2f -> %s" % (q, "sound" if abs(q - 1) <= .15 else "COUNTS CARRYING AS FORGETTING" if q < .67 else "undecided"))
for i, s in enumerate(("5 to 8", "8 to 12.7")): p = L(G[:, i]) / L(one[:, i]); print("single swirls %s along particles, length against the theory's: %.2f -> %s" % (s, p, "sound" if abs(p - 1) <= .15 else "NOT SOUND"))
