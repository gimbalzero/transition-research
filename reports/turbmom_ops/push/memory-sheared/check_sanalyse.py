"""Made-up windows with a known answer, a known clock and the pilot's noise. python check_sanalyse.py DIR
Three cases: chi 0.6 (found, and row by row), chi 1 with the true clock (words 'yes, 1c's way; about right'), 'fresh' (must not give 'yes, the other way')."""
import json, os, subprocess, sys
import numpy as np
from sheory import Sheory
from predict import predict
from sanalyse import NAME, CLOCKS
D, N, nu, T, S = sys.argv[1], 36, 0.0169, 0.48, 0.5; os.makedirs(D + "/th", exist_ok=True); th = Sheory(N, nu); k = np.maximum(np.sqrt(np.arange(th.K2 + 1)), 1); U = np.maximum(k, 1.5)**(-11 / 3) * np.exp(-5.2 * k * nu**.75); U[0] = 0; U *= 2.25 / (U * th.cnt).sum(); P = {}
for c in CLOCKS + (1.2,):
    f = D + "/th/A_1_%.1f.npz" % c
    if not os.path.exists(f): t, o = predict(th, U, S, T, 10, ("1cX", "size", "label", "fresh"), clock=c, npast=5); np.savez(f, t=t, **{w + "_" + a: b for w in o for a, b in o[w].items()})
    P = dict(np.load(f)); [np.savez(D + "/th/%s_%d_%.1f.npz" % (s, q, c), **P) for s in "ABC" for q in (1, 2) if (s, q) != ("A", 1)]
p = P; sd = np.array([.0948, .0179 / 2**.5, .0230 / 3**.5, 0, .0098, .0050, .0034, 0]); bad = 0; json.dump({n: {"largest": 0.0, "resolved": True, "passed": True} for n in NAME}, open(D + "/vary.json", "w")); IX = [0, 1, 2]
for case, chi in (("mix", 0.6), ("1c", 1.0), ("fresh", None)):
    r = np.random.default_rng(1); odd = (p["size_odd"] + chi * (p["1cX_odd"] - p["size_odd"]) if chi is not None else p["fresh_odd"])[..., :2]; odd = np.nan_to_num(odd); base = p["size_base"]
    for s, nw in (("A", 60), ("B", 320), ("C", 40)):
        os.makedirs("%s/%s/%s" % (D, case, s), exist_ok=True)
        for w in range(nw):
            n = r.normal(0, 1, (8, 2)) * sd[:, None]; F, G = {}, {}; amp = (base.sum(1) / 11)[:, None, None] * np.sin(np.pi * np.arange(11) / 10)[None, :, None] * 1.57
            for q, x in (("p", S), ("m", -S), ("0", 0)): a = np.nan_to_num(np.concatenate([base[..., None], x * (odd + n[:, None] * amp)], -1)); F[q] = a[IX].transpose(1, 0, 2); g = np.zeros((11, 4, 7)); g[:, :3][:, :, [1, 2, 3, 5]] = a[4:].transpose(1, 2, 0); G[q] = g if s != "B" else np.zeros((0,))
            np.savez("%s/%s/%s/w_%d_%04d.npz" % (D, case, s, w % 4 + 1, w // 4), cl=np.array(["L", "M", "E"] if s != "C" else []), **{"F" + q: v if s != "C" else np.zeros((11, 0, 3)) for q, v in F.items()}, **{"G" + q: v for q, v in G.items()})
    x = subprocess.run([sys.executable, "sanalyse.py", D + "/" + case, D + "/th", D + "/vary.json", D + "/o.json"], capture_output=True, text=True, env={**os.environ, "MADE_UP": "1"}); print(x.stderr[-600:], end=""); R = json.load(open(D + "/o.json")); n = 0
    for s in "ABC":
        for nm, v in R[s].items():
            lo, hi = v["chi_raw_ci"]; true = chi if chi is not None else (v["fresh"] if nm.startswith("single") else None)
            if true is None: continue
            g = 0.35 * (hi - lo) + 0.02; ok = lo - g <= true <= hi + g; w = v.get("words", ["-", "-"]); n += 1
            if case == "1c" and s != "B" and "words" in v: ok &= w == ["yes, 1c's way", "about right"]
            if case == "fresh": ok &= w[0] != "yes, the other way"
            bad += not ok; print("%-5s %s %-14s chi %+.2f [%+.2f, %+.2f], true %+.2f; clock %.2f, true 1.2; %s; %s %s  %s" % (case, s, nm, v["chi"], lo, hi, true, v["clock"], *w, ",".join(v.get("marks", [])), "ok" if ok else "MISS"))
    print(x.stdout.strip().splitlines()[-1]); bad += n < (9 if chi is not None else 6)
print("known answers found:", "pass" if not bad else "%d MISSED" % bad)
