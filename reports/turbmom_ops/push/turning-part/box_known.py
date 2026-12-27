"""python box_known.py OUT.json : for my own made-up box (N 64, nu 0.02, spectrum of made_box.py): sigma, form ii at early lags, and the cubic rest of the turning under exact linear motion for a round nudge."""
import json, sys
import numpy as np
from made_box import SP, S
from nudge import *
from sbox import SBox
from rivals import curves, Sheory
b = SBox(64, .02); iw = np.rint(b.k20).astype(int); E = 0
for q in range(24): u = b.random(np.random.default_rng([q, 78]), SP); u = u * b.rt(np.sqrt(1.5 / b.energy(u))); E = E + np.bincount(iw.ravel(), (b.w * b.keep * .5 * (np.abs(u)**2).sum(0)).ravel()) / 24
th = Sheory(64, .02); U = E[:th.K2 + 1] / np.maximum(th.cnt, 1); U[0] = 0; t, c = curves(th, U, .02, 2); o, v = expected(E, b, pick(b), S, .02, t)
json.dump({"box": {n: {"sigma": x["sigma"], "ii": x["ii"].tolist()} for n, x in c.items()}, "exp": (o[:, 3] / v[0]).tolist(), "one": [1.0] * 3}, open(sys.argv[1], "w")); print("sigma", [round(x["sigma"], 2) for x in c.values()], "cubic rest at the last lag", (o[-1, 3] / v[0]).round(5))
