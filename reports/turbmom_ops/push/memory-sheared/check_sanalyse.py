"""Made-up windows with a known chi and a known clock, plus noise of the pilot's size: does sanalyse.py find them? python check_sanalyse.py DIR"""
import json, os, subprocess, sys
import numpy as np
from sheory import Sheory
from predict import predict
from sanalyse import NAME, CLOCKS
D, N, nu, T, S = sys.argv[1], 36, 0.0169, 0.48, 0.5; os.makedirs(D, exist_ok=True); th = Sheory(N, nu); k = np.maximum(np.sqrt(np.arange(th.K2 + 1)), 1); U = np.maximum(k, 1.5)**(-11 / 3) * np.exp(-5.2 * k * nu**.75); U[0] = 0; U *= 2.25 / (U * th.cnt).sum(); P = {}
for c in CLOCKS + (1.2,):
    if os.path.exists(D + "/th_%.1f.npz" % c): P[c] = dict(np.load(D + "/th_%.1f.npz" % c)); t = P[c]["t"]; continue
    t, o = predict(th, U, S, T, 10, ("1cX", "size", "label"), clock=c, npast=5); P[c] = {w + "_" + a: b for w in o for a, b in o[w].items()}; np.savez(D + "/th_%.1f.npz" % c, t=t, **P[c])
p = P[1.2]; r = np.random.default_rng(1); chi = 0.6; odd = (p["size_odd"] + chi * (p["1cX_odd"] - p["size_odd"]))[..., :2]; base = p["size_base"]; cl = ["L", "M", "E"]; ix = [0, 1, 2]; sd = np.array([.02, .005, .005, 0, .002, .001, .001, 0]) * 2
for w in range(48):
    n = r.normal(0, 1, (8, 11, 2)) * sd[:, None, None]; F, G = {}, {}
    for q, s in (("p", S), ("m", -S), ("0", 0)): a = np.concatenate([base[..., None] * (1 + 0.05 * r.normal() * 0), s * (odd + n)], -1); F[q] = a[ix].transpose(1, 0, 2); g = np.zeros((11, 4, 7)); g[:, :3][:, :, [1, 2, 3, 5]] = a[4:].transpose(1, 2, 0); G[q] = g
    np.savez(D + "/w_%d_%04d.npz" % (w % 4 + 1, w // 4), cl=np.array(cl), **{"F" + q: v for q, v in F.items()}, **{"G" + q: v for q, v in G.items()})
x = subprocess.run([sys.executable, "sanalyse.py", D + "/o.json", D + "/th_", str(S), D + "/w_*.npz"], capture_output=True, text=True); print(x.stderr[-500:], end=""); R = json.load(open(D + "/o.json")); bad = 0
for nm, v in R.items():
    if nm == "single 16-": continue
    lo, hi = v["tensor"]["chi_ci"]; g = 0.3 * (hi - lo); ok = lo - g <= chi <= hi + g; bad += not ok; print("%-14s chi %.2f [%.2f, %.2f], true %.1f at clock 1.2; without matching %.2f  %s" % (nm, v["tensor"]["chi"], lo, hi, chi, v["tensor"]["chi_unmatched"], "ok" if ok else "MISS"))
print("known answer found:", "pass" if bad == 0 and len(R) == 6 else "FAIL")
