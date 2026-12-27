"""python rivals.py [OUT.json] : what every rival gives for the turning reading, on the box's own spectra (sets A, C), at the clock already matched in the judged reading. Opens `spec` only; no answer of the box.
Reading: area over ages 0 to 0.48 of the first-order (y - x), over the area of the unsheared trace, per unit shear S = 0.5 (cubic rest of a finite S included).
zero ways   1c, size, label: straight from the judged programs' files (memory-sheared/theory), third column of *_odd.
first order (K + C)/6, K = t g (no divergence), g = unsheared answer = exp(-nu k^2 t - X), X = int h0, h0 = judged unsheared rate:
  fresh     C = -int g(t-s) g(s) ds. As coded in sheory.fresh its piece isn't kept perpendicular to the moved wave, which adds exactly what makes the turning zero: both are printed
  term (ii) dC/dt = -h0 C + (-1 + 2X) g  ->  turning = g int X / 3        (form 2a; each partner shell enters C with its unsheared weight, kernels.log)
  bounded   2X replaced by 1 - exp(-2X)                                   (form 2c)
start       sigma t^3 / 18 for (y - x)/trace(0), sigma = dh0/dt at 0; next orders not exact"""
import json, os, sys
import numpy as np
M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "memory-sheared"); sys.path.insert(0, M)
from sheory import Sheory
BANDS = ((2.5, 5.0), (5.0, 8.0), (8.0, 12.7)); NU = {"A": 0.0169, "C": 0.0118}; NAMES = ("2.5-5", "5-8", "8-12.7")
CLOCK = {s: [json.load(open(M + "/reading.json"))[s]["single " + n]["clock"] for n in NAMES] for s in "AC"}
cum = lambda f, dt: np.concatenate([[0 * f[0]], np.cumsum((f[1:] + f[:-1]) / 2 * dt, 0)])


def curves(th, U, nu, sub, clock=1.0, T=0.48, nlag=10):
    t = np.linspace(0, T, nlag * sub + 1); dt = t[1]; H = th.rates0(U * clock**2, t); X = cum(H, dt); k2 = np.arange(th.K2 + 1); v = np.exp(-nu * k2 * t[:, None]); e = np.exp(-X)
    conv = np.array([(np.r_[.5, np.ones(j - 1), .5][:, None] * e[:j + 1] * e[j::-1]).sum(0) * dt if j else 0 * e[0] for j in range(len(t))])
    r = {"fresh": v * (t[:, None] * e - conv) / 6, "ii": v * e * cum(X, dt) / 3, "ii bounded": v * e * cum(1 - np.exp(-2 * X), dt) / 6}
    out = {}
    for n, (a, b) in zip(NAMES, BANDS):
        o = (k2 >= a * a - 1e-9) & (k2 < b * b); w = (U * th.cnt)[o]; w = w / w.sum(); out[n] = {q: (x[:, o] @ w)[::sub] for q, x in r.items()}; out[n]["g"] = ((v * e)[:, o] @ w)[::sub]; out[n]["sigma"] = float((H[1] / dt)[o] @ w)
    return t[::sub], out


if __name__ == "__main__":
    J = {}
    for s in "AC":
        z = np.load("%s/set%s.npz" % (M, s)); th = Sheory(96, NU[s]); U = z["spec"].mean(0)[:th.K2 + 1] / np.maximum(th.cnt, 1); U[0] = 0; J[s] = {}
        C = {(sub, c): curves(th, U.astype(float), NU[s], sub, c)[1] for sub in (2, 4) for c in CLOCK[s]}; t = np.linspace(0, .48, 11); w = np.full(11, .048); w[[0, -1]] /= 2
        for i, n in enumerate(NAMES):
            c = CLOCK[s][i]; h = {k: np.load("%s/theory/%s_%d_1.0.npz" % (M, s, k)) for k in (1, 2)}; r = {}
            for q in ("1cX", "size", "label", "fresh"): v = [float(h[k][q + "_odd"][4 + i, :, 2] @ w / (h[k][q + "_base"][4 + i] @ w)) for k in (1, 2)]; r["1c" if q == "1cX" else q + (" (as coded)" if q == "fresh" else "")] = (v[1], abs(v[1] - v[0]))
            for q in ("fresh", "ii", "ii bounded"): v = [float(C[k, c][n][q] @ w / (C[k, c][n]["g"] @ w)) + r["size"][0] for k in (2, 4)]; r[q] = (v[1], abs(v[1] - v[0]))
            f = C[4, c][n]; J[s][n] = {"clock": c, "sigma": f["sigma"], "values": r, "curve": {q: f[q].tolist() for q in ("fresh", "ii", "ii bounded", "g")}}
            print("%s %-7s clock %.2f sigma %.1f | " % (s, n, c, f["sigma"]) + " | ".join("%s %+.4f (%.0e)" % (q, *v) for q, v in r.items()))
            print("          lag 1..10, 1e-4:  ii " + " ".join("%5.1f" % (1e4 * x) for x in f["ii"][1:]) + "\n                       start " + " ".join("%5.1f" % (1e4 * f["sigma"] * x**3 / 18) for x in t[1:]) + "\n                       fresh " + " ".join("%5.1f" % (1e4 * x) for x in f["fresh"][1:]))
    if len(sys.argv) > 1: json.dump(J, open(sys.argv[1], "w"), indent=1)
