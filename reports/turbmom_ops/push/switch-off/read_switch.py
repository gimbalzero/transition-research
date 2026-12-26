"""Readings of the plan.  python read_switch.py OUTDIR [--selftest]"""
import sys
from pathlib import Path
import numpy as np
from switch_channel import CLASSES, cheb
RE = 180.0; NBOOT = 2000; LEN = 5; YP = np.exp(np.linspace(np.log(5), np.log(100), 25))          # wall distances read, even in log
LN = np.log(1.3 / 0.7)


def load(f):
    """blocks of LEN units: mean shear U'+ at YP, both walls joined; and the stress balance."""
    z = np.load(f); B = z["B"][int(z["skip"]):]; y, D, w = cheb(B.shape[2]); yp = (1 - y) * RE; n = len(B) // LEN; h = B.shape[2] // 2 + 1
    B = B[:n * LEN].reshape(n, LEN, 10, -1).mean(1); U = B[:, 0]; dU = -(U @ D.T) / RE; dU = 0.5 * (dU - dU[:, ::-1])              # U'+ from the upper wall down
    uv = 0.5 * (B[:, 4] - B[:, 4][:, ::-1]); sh = np.array([np.interp(YP, yp[:h], q[:h]) for q in dU])
    return dict(state=str(z["state"]), sh=sh, U=0.5 * (U + U[:, ::-1]), res=(uv + dU - y)[:, :h].mean(0), yp=yp[:h], n=n, Ub=(U @ w) / 2, B=B)


def parts(G, S):
    """strength X, shape Q (squared), total R (squared), in units of the response to all classes together."""
    s = (S * S).mean(); x = (G * S).mean() / s; return np.array([x, ((G - x * S) ** 2).mean() / s, (G * G).mean() / s])


def analyse(R, seed=0):
    """R: name -> dict with blocks sh.  Bootstrap over blocks; squares have the noise's own share taken off."""
    r = np.random.default_rng(seed); names = [c for c in CLASSES if f"{c}_0.7" in R and f"{c}_1.3" in R]
    def lin(pick):
        g = lambda k: np.log(pick(k)); S = (g("all_1.3") - g("all_0.7")) / LN; G = [(g(f"{c}_1.3") - g(f"{c}_0.7")) / LN for c in names]; return S, G
    def stat(pick):
        S, G = lin(pick); return np.array([parts(q, S) for q in G] + [parts(sum(G) - S, S)]), S, G
    v, S, G = stat(lambda k: R[k]["sh"].mean(0)); bo = []
    for _ in range(NBOOT):
        d = {}
        def pick(k):
            if k not in d: b = R[k]["sh"]; d[k] = b[r.integers(0, len(b), len(b))].mean(0) * 1.0
            return d[k]
        bo.append(stat(pick)[0])
    bo = np.array(bo); bias = bo.mean(0) - v; bias[:, 0] = 0; f = lambda a: np.concatenate([a[..., :1], np.sqrt(np.maximum(a[..., 1:], 0))], -1)
    infl = np.sqrt(len(R["all_1.3"]["sh"]) / (len(R["all_1.3"]["sh"]) - 1)); best = f(v - bias); raw = f(bo - 2 * bias); lo, hi = np.percentile(raw, [2.5, 97.5], axis=0)
    return names, best, best - (best - lo) * infl, best + (hi - best) * infl, raw, S, G


def report(out):
    R = {f.stem: load(f) for f in sorted(Path(out).glob("*.npz")) if f.stem != "spin" and ".tmp" not in f.name}; done = {k: q for k, q in R.items() if q["state"] == "done"}
    print("states:", ", ".join(f"{k}={q['state']}" for k, q in R.items() if q["state"] != "done") or "all done")
    for k, q in done.items(): e = abs(q["res"]).max(); print(f"balance {k}: {e:.3f} {'ok' if e < 0.03 else 'NOT STEADY'}")
    n, b, lo, hi, raw, S, G = analyse(done); print(f"{'class':10s} strength X            shape Q             total R")
    for i, c in enumerate(n + ["sum - all"]): print(f"{c:10s} " + "  ".join(f"{b[i, j]:+.3f} [{lo[i, j]:+.3f},{hi[i, j]:+.3f}]" for j in range(3)))
    print("shape, difference of pairs (95%):")
    for i in range(len(n)):
        for j in range(i): d = raw[:, i, 1] - raw[:, j, 1]; a, z = np.percentile(d, [2.5, 97.5]); print(f"  {n[i]} - {n[j]}: [{a:+.3f},{z:+.3f}] {'told apart' if a * z > 0 else ''}")
    print("response d ln U' / d ln weight at y+ =", YP[::4].round(0)); print("all       ", S[::4].round(3))
    for c, g in zip(n, G): print(f"{c:10s}", g[::4].round(3))
    base = done["base"]["sh"].mean(0)
    print("ln(U' without / U' base):")
    for k, q in done.items():
        if k.endswith("_0") or k == "cut_fine": print(f"{k:12s} blocks {q['n']}", np.log(q["sh"].mean(0) / base)[::4].round(3))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        # made-up shears with known answers and noise 3% per block, correlated in height
        r = np.random.default_rng(1); x = np.log(YP / 5) / np.log(20); S = 0.3 + 0.7 * x; sh0 = 1 / (1 + (YP / 11) ** 1.2); par = {c: (0.4 - 0.07 * i, 0.12 * i * (i % 2)) for i, c in enumerate(CLASSES)}
        P = 1 - S * (S * 1).mean() / (S * S).mean(); P /= np.sqrt((P * P).mean() / (S * S).mean()); hit = []
        for t in range(12):
            R = {}
            def mk(G, e): q = r.normal(size=(12, 3)); return dict(sh=sh0 * np.exp(G * np.log(e)) * np.exp(0.03 * (q @ np.stack([x * 0 + 1, np.cos(3 * x), np.sin(5 * x)])) / 1.7))
            for e in (0.7, 1.3):
                R[f"all_{e}"] = mk(S, e)
                for c, (a, q) in par.items(): R[f"{c}_{e}"] = mk(a * S + q * P, e)
            n, b, lo, hi, *_ = analyse(R, t); hit += [[lo[i, 0] <= a <= hi[i, 0], lo[i, 1] - 1e-9 <= q <= hi[i, 1], (hi[i, 1] - lo[i, 1]) / 2] for i, (a, q) in enumerate(par.values())]
        h = np.array(hit, float).mean(0); print(f"made-up data: known X inside its interval {h[0]:.2f}, known Q {h[1]:.2f} (wanted near 0.95), mean half-width of Q {h[2]:.3f}"); sys.exit(not (h[0] > .87 and h[1] > .87))
    report(sys.argv[1])
