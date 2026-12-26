"""Gate for the trio reading in the moving frame with shear (strio.py). python check_strio.py linear|carry N DRAWS SEED [PREFIX [reuse]]
Lines written and pushed before the first run. A class that misses one is dropped, not repaired.
 linear: no flow, viscosity 0.0169, S = 0.5: answers are exact linear motion.  pass: energy length within 3%; direction and tensor c within 0.0010 of the exact value, or within 2 standard errors if these are at most 0.0010
 carry : weak field in a strong large flow (random waves on |k| = 1, energy 1, both hands), no viscosity, S = 0.5: carrying is some ten times faster than any forgetting.
         pass: energy length within 15% of the theory's, its error at most 0.05; tensor c not further than 0.0015 plus 2 standard errors from the interval between 'size' and '1c' of this flow, standard error at most 0.0010
         (0.0015 is 20 to 30% of the gap between the theories in turbulence, 0.0072 for M and 0.0049 for E; what the gate leaves open goes into the widening)
Prints c of made-up weak fields only: no turbulence is run."""
import sys
import numpy as np
from sbox import SBox
from sheory import Sheory
from predict import predict
from strio import window
kind, N, DRAWS, SEED = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); C = ("L", "M", "E"); S, T, NL, DT, WEAK = 0.5, 0.36, 6, 0.01, 1e-3; nu = 0.0 if kind == "carry" else 0.0169; EV = 1.0 if kind == "carry" else 0.0
b = SBox(N, nu); every = int(round(T / NL / DT)); iw = np.rint(b.k20).astype(int).ravel(); odd, base, spec = [], [], 0
REUSE = len(sys.argv) > 6                                                         # judge saved draws again, no new ones
for m in range(0 if REUSE else DRAWS):
    r = np.random.default_rng([SEED, m]); b.setup(0.0, 0, 1); s = b.random(r, lambda k: k**(-5 / 3)); s = (s * (WEAK / np.sqrt(b.energy(s)))).astype(b.ct); V = b.random(r, lambda k: k) * (b.k20 < 1.5); V = (V * np.sqrt(EV / b.energy(V))).astype(b.ct)
    spec = spec + np.bincount(iw, (b.w * b.keep * 0.5 * (np.abs(s)**2).sum(0)).ravel(), N**2)[:int((N / 3)**2 + 1e-9) + 1]; sg = [b.signs(r) for _ in C]; tg = [b.signed(c, s, z) for c, z in zip(C, sg)]; pl = ((0, 1), (1, 2), (2, 0))[m % 3]
    p, q = (window(b, C, V + s, tg, sg, x, pl, None, NL, every, DT, V if EV else None)[0]["F"] for x in (S, -S)); odd.append((p - q)[..., 1:] / 2 / S); base.append((p + q)[..., 0] / 2)
th = Sheory(N, nu)
if REUSE: z = np.load("%s_%s_%d.npz" % (sys.argv[5], kind, SEED)); odd, base, U = z["odd"], z["base"], z["U"]
else: odd, base = np.array(odd), np.array(base); U = spec / DRAWS / np.maximum(th.cnt, 1); U[0] = 0
w = np.full(NL + 1, T / NL); w[[0, -1]] /= 2; t = np.linspace(0, T, NL + 1)
np.savez("%s_%s_%d.npz" % (sys.argv[5], kind, SEED), odd=odd, base=base, U=U) if len(sys.argv) == 6 else None
if EV:
    # strong flow in the rates of forgetting only: theory's rates from U + V, trios from the weak field
    R = U.copy(); R[1] = EV / th.cnt[1]; H = th.rates0(R, t); G = {(k, x): th.answers(R, x, t, k, H) for k in ("1c", "size") for x in (S, -S)}; W = {k: [(th.trio(c, G[k, S], S, t, U), th.trio(c, G[k, -S], -S, t, U)) for c in C] for k in ("1c", "size")}
else: H = np.zeros((NL + 1, th.K2 + 1)); W = {"size": [tuple(th.trio(c, th.answers(U, x, t, "label", H), x, t, U) for x in (S, -S)) for c in C]}; W["1c"] = W["size"]
rng = np.random.default_rng(0); D = [np.arange(DRAWS)] + [rng.integers(0, DRAWS, DRAWS) for _ in range(2000)]; print("%s, N %d, %d draws" % (kind, N, DRAWS))
for j, c in enumerate(C):
    B = np.array([base[i, :, j].mean(0) for i in D]); O = np.array([odd[i, :, j].mean(0) for i in D]); A = B @ w; L = A / B[:, 0]; k = {x: ((W[x][j][0] - W[x][j][1])[:, 1:] / 2 / S, (W[x][j][0] + W[x][j][1])[:, 0] / 2) for x in W}; ref = (k["size"][1] / k["size"][1][0]) @ w; q, e = L[0] / ref, L.std() / ref; ok = abs(q - 1) <= (.15 if EV else .03) and e <= .05; txt = ""
    for v, nm in ((0, "direction"), (1, "tensor")):
        cc = np.einsum("dl,l->d", O[..., v], w) / A; se = cc[1:].std(); x = [(k[y][0][:, v] @ w) / (k[y][1] @ w) for y in ("size", "1c")]; far = max(0, min(x) - cc[0], cc[0] - max(x)); good = (far <= .0015 + 2 * se and se <= .0010) if EV else (far <= .0010 or (far <= 2 * se and se <= .0010)); ok = bool(ok) and bool(good or (EV > 0 and v == 0)); txt += "\n   %-9s c %+.4f +- %.4f; exact or size %+.4f, 1c %+.4f; outside by %.4f %s" % (nm, cc[0], se, *x, far, "" if good else "MISS")
    print("class %s: length / theory %.3f +- %.3f%s\n   -> %s" % (c, q, e, txt, "pass" if ok else "DROPPED"))
