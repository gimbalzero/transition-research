"""Readings of the plan with the judge's conditions E1 to E5.  python read_switch.py OUTDIR (holding A/ and B/)   or   --selftest"""
import sys
from pathlib import Path
import numpy as np
from scipy.stats import t as student
from switch_channel import CLASSES, HERE, cheb
RE = 150.0; NBOOT = 2000; LEN = 5; YP = np.exp(np.linspace(np.log(5), np.log(100), 25)); LINE = 0.15          # wall distances read, even in log
LN = np.log(1.3 / 0.7); MARKED = ["all"] + CLASSES


def load(f):
    """blocks of LEN units: mean shear U'+ at YP, both walls joined; and the stress balance."""
    z = np.load(f); B = z["B"][int(z["skip"]):]; y, D, w = cheb(z["B"].shape[2]); yp = (1 - y) * RE; n = len(B) // LEN; h = B.shape[2] // 2 + 1; q = dict(state=str(z["state"]), n=n)
    if q["state"] != "done": return q
    B = B[:n * LEN].reshape(n, LEN, 10, -1).mean(1); U = B[:, 0]; dU = -(U @ D.T) / RE; dU = 0.5 * (dU - dU[:, ::-1]); uv = 0.5 * (B[:, 4] - B[:, 4][:, ::-1])
    q.update(sh=np.array([np.interp(YP, yp[:h], a[:h]) for a in dU]), res=abs((uv + dU - y)[:, :h].mean(0)).max(), U=0.5 * (U + U[:, ::-1])[:, :h], yp=yp[:h], Ub=(U @ w) / 2); q["ok"] = q["res"] <= 0.03
    return q


def correlation(L):
    """E1: neighbouring blocks of ln U', pooled over heights and runs, own average off, plus 1/blocks (the smallest count), at least 0."""
    a = b = 0.0
    for q in L: d = np.log(q); d = d - d.mean(0); a += (d[1:] * d[:-1]).sum(); b += (d * d).sum()
    return max(0.0, a / b + 1 / min(len(q) for q in L))


def widen(q, r):
    n = len(q); m = q.mean(0); return np.maximum(m + (q - m) * np.sqrt((1 + r) / (1 - r)) * student.ppf(.975, n - 1) / 1.96, 1e-4)


def parts(G, S):
    """strength X, shape Q (squared), total R (squared), in units of the response to all classes together."""
    s = (S * S).mean(); x = (G * S).mean() / s; return np.array([x, ((G - x * S) ** 2).mean() / s, (G * G).mean() / s])


def analyse(sh, names, r, seed=0, total=True):
    """sh: run -> blocks of shear.  names: classes or controls, each with _0.7 and _1.3.  Squares have the noise's own share taken off."""
    g = np.random.default_rng(seed); need = [f"{c}_{e}" for c in ["all"] + names for e in ("0.7", "1.3")]; w = {k: widen(sh[k], r) for k in need}
    def stat(m):
        f = lambda c: (np.log(m[f"{c}_1.3"]) - np.log(m[f"{c}_0.7"])) / LN; S = f("all"); G = [f(c) for c in names]
        return np.array([parts(q, S) for q in G] + ([parts(sum(G) - S, S)] if total else [])), S, G
    v, S, G = stat({k: sh[k].mean(0) for k in need}); bo, rs = [], []
    for _ in range(NBOOT): a, s, _g = stat({k: w[k][g.integers(0, len(w[k]), len(w[k]))].mean(0) for k in need}); bo.append(a); rs.append(np.sqrt((s * s).mean()))
    bo = np.array(bo); bias = bo.mean(0) - v; bias[:, 0] = 0; f = lambda a: np.concatenate([a[..., :1], np.sqrt(np.maximum(a[..., 1:], 0))], -1); raw = f(bo - 2 * bias); lo, hi = np.percentile(raw, [2.5, 97.5], axis=0)
    a, b = np.percentile(rs, [2.5, 97.5]); return dict(names=names, best=f(v - bias), lo=lo, hi=hi, raw=raw, S=S, G=G, Srms=np.sqrt((S * S).mean()), Serr=(b - a) / 2 / 1.96)


def word(lo, hi):
    (xl, ql, rl), (xh, qh, rh) = lo, hi
    if ql > LINE: return "shapes"
    if rh < LINE: return "small here"
    if qh < LINE and (xl > LINE or xh < -LINE): return "strength only"
    return "can't tell"


def table(a, words):
    print(f"  {'class':18s} strength X              shape Q               total R               word on this grid")
    for i, c in enumerate(a["names"] + ["sum - all"][:len(a["best"]) - len(a["names"])]): print(f"  {c:18s} " + "  ".join(f"{a['best'][i, j]:+.3f} [{a['lo'][i, j]:+.3f},{a['hi'][i, j]:+.3f}]" for j in range(3)) + f"  {words.get(c, '')}")


def grid(d):
    """all of one grid's marked readings, or why there are none."""
    R = {f.stem: load(f) for f in sorted(d.glob("*.npz")) if f.stem != "spin" and ".tmp" not in f.name}; need = ["base"] + [f"{c}_{e}" for c in MARKED for e in ("0.7", "1.3")]
    print(f"\n== Grid {d.name} =="); open_ = [k for k in need if k not in R or R[k]["state"] == "running"]
    if open_: print(f"no word and no reading: {len(open_)} of {len(need)} marked runs not finished"); return None
    for k, q in R.items():
        if q["state"] != "done" or not q["ok"]: print(f"  {k}: {q['state']}" + ("" if q["state"] != "done" else f", balance off by {q['res']:.3f}"))
    good = lambda k: k in R and R[k]["state"] == "done" and R[k]["ok"]; print("  largest imbalance of a marked run: %.4f (limit 0.03)" % max(R[k].get("res", np.nan) for k in need))
    if not all(good(k) for k in ("base", "all_0.7", "all_1.3")): print("no mark on any class: base or an 'all' run failed (E3)"); return dict(R=R, mark=False, lost=CLASSES)
    lost = [c for c in CLASSES if not (good(f"{c}_0.7") and good(f"{c}_1.3"))]; names = [c for c in CLASSES if c not in lost]; sh = {k: q["sh"] for k, q in R.items() if good(k)}
    r = correlation([sh[k] for k in need if k in sh]); print(f"  correlation of neighbouring blocks r = {r:.2f} (no word above 0.7)")
    if r >= 0.99: print("no word: r at its end"); return dict(R=R, mark=False, lost=CLASSES)
    a = analyse(sh, names, r, total=not lost); mark = r <= 0.7 and a["Srms"] > 0.1 and a["Srms"] >= 5 * a["Serr"]
    print(f"  S: rms {a['Srms']:.3f}, error {a['Serr']:.3f} (needs above 0.1 and 5 times its error): {'fine' if mark else 'NO MARK'}")
    W = {c: word(a["lo"][i], a["hi"][i]) if mark else "no mark" for i, c in enumerate(names)}; W.update({c: "can't tell" for c in lost}); table(a, W)
    print("  d ln U'/d ln weight at y+ " + " ".join(f"{y:6.0f}" for y in YP[::4]))
    for c, g in [("all", a["S"])] + list(zip(names, a["G"])): print(f"  {c:25s} " + " ".join(f"{x:+6.2f}" for x in g[::4]))
    return dict(R=R, a=a, W=W, mark=mark, lost=lost, r=r, sh=sh, good=good)


def controls(A):
    a, base = A["a"], A["sh"]["base"].mean(0); C = [c for c in ("edges_like_long", "edges_far_x", "long_SS", "long_SWx") if all(A["good"](f"{c}_{e}") for e in ("0.7", "1.3"))]
    print("\n== Controls on grid A (S from the short box) ==")
    if C:
        q = analyse(A["sh"], C, A["r"], total=False); W = {c: word(q["lo"][i], q["hi"][i]) if A["mark"] else "no mark" for i, c in enumerate(C)}; table(q, W)
        for c in C: k = c.split("_", 1)[1]; print(f"  {c}: {W[c]}; class on A: {A['W'][k]}" + ("" if W[c] == A["W"][k] else "  -> CHANGES: say 'for these bands'" if c[0] == "e" else "  -> CHANGES: say 'for this box'"))
    print("  not run or not finished:", [c for c in ("edges_like_long", "edges_far_x", "long_SS", "long_SWx") if c not in C])
    print("\n== Weight 0 and removals on grid A: ln(U' / U' of base); not a true flow; no word ==\n  y+                 " + " ".join(f"{y:6.0f}" for y in YP[::4]))
    for k, q in A["R"].items():
        if k.endswith("_0") or k == "cut_fine": print(f"  {k:18s} " + (" ".join(f"{x:+6.2f}" for x in np.log(np.maximum(q["sh"].mean(0), 1e-4) / base)[::4]) + f"  bulk speed {q['Ub'].mean() / A['R']['base']['Ub'].mean():.2f} of base" + ("" if q["ok"] else "  NOT STEADY") if q["state"] == "done" else q["state"]))


def report(out):
    A, B = grid(out / "A"), grid(out / "B"); sys.path.insert(0, str(HERE.parents[3] / "tools")); from b1d_row_guard import RowGuard
    for n, q in (("A", A), ("B", B)):
        if not q or q["R"]["base"]["state"] != "done": continue
        b = q["R"]["base"]; ub = b["Ub"].mean(); g = RowGuard("switch-off base"); print(f"\nbase {n}: row guard with its bulk number:", g.check("plane", Re_tau=RE, Re_b=ub * RE)); g.close()
        print(f"base {n}: U_b+ {ub:.3f}, friction 2/U_b+^2 {2 / ub ** 2:.5f}, U+ at y+ 5 10 20 30 60 100: " + " ".join(f"{np.interp(y, b['yp'], b['U'].mean(0)):.2f}" for y in (5, 10, 20, 30, 60, 100)))
    if A and B:
        u = [np.interp(YP, q["R"]["base"]["yp"], q["R"]["base"]["U"].mean(0)) for q in (A, B)] if all(q["R"]["base"]["state"] == "done" for q in (A, B)) else None; d = abs(u[0] / u[1] - 1).max() if u else np.nan
        ok = A["mark"] and B["mark"] and d <= 0.02; print(f"\n== Both grids ==\nbase U+ differs by at most {100 * d:.2f}% (limit 2%): {'fine' if d <= .02 else 'NO MARK'}")
        if ok:
            both = [c for c in CLASSES if c not in A["lost"] + B["lost"]]; D = {}
            for i in both:
                for j in both:
                    s = []
                    for q in (A, B): n = q["a"]["names"]; x = q["a"]["raw"][:, n.index(i), 1] - q["a"]["raw"][:, n.index(j), 1]; l, h = np.percentile(x, [2.5, 97.5]); s.append(1 if l > 0 else -1 if h < 0 else 0)
                    D[i, j] = s[0] if s[0] == s[1] else 0
            for c in CLASSES:
                w = A["W"][c] if A["W"][c] == B["W"][c] else "can't tell"; first = w == "shapes" and not A["lost"] + B["lost"] and all(D[c, j] == 1 for j in both if j != c)
                print(f"  {c:10s} A: {A['W'][c]:14s} B: {B['W'][c]:14s} -> {w}{', FIRST in shape' if first else ''};  more shape than: {[j for j in both if D.get((c, j)) == 1] or 'none for sure'}")
            if not A["lost"] + B["lost"]: print("  responses not additive on:", [n for n, q in (("A", A), ("B", B)) if q["a"]["lo"][-1, 2] > 0.3] or "neither grid by the plan's line")
    if A and "a" in A: controls(A)


def selftest():
    """made-up shears with known answers, 3% noise per block, 16 blocks, neighbouring blocks correlated by rho."""
    x = np.log(YP / 5) / np.log(20); S = 0.3 + 0.7 * x; sh0 = 1 / (1 + (YP / 11) ** 1.2); par = [(0.4 - 0.07 * i, 0.12 * i * (i % 2)) for i in range(7)]; P = 1 - S * S.mean() / (S * S).mean(); P /= np.sqrt((P * P).mean() / (S * S).mean())
    sh_ = np.stack([x * 0 + 1, np.cos(3 * x), np.sin(5 * x)]) / 1.7; bad = 0
    for rho in (0.0, 0.5):
        g = np.random.default_rng(1); hit = []; rr = []
        def mk(G, e, n=16):
            q = g.normal(size=(n, 3))
            for i in range(1, n): q[i] = rho * q[i - 1] + np.sqrt(1 - rho ** 2) * q[i]
            return sh0 * np.exp(G * np.log(e) + 0.03 * (q @ sh_))
        for t in range(40):
            R = {f"{c}_{e}": mk(G, float(e)) for c, G in [("all", S)] + [(c, a * S + q * P) for c, (a, q) in zip(CLASSES, par)] for e in ("0.7", "1.3")}; r = correlation(list(R.values())); a = analyse(R, CLASSES, r, t); rr.append(r)
            hit += [[a["lo"][i, 0] <= u <= a["hi"][i, 0], a["lo"][i, 1] - 1e-9 <= q <= a["hi"][i, 1], (a["hi"][i, 1] - a["lo"][i, 1]) / 2] for i, (u, q) in enumerate(par)]
        h = np.array(hit, float).mean(0); ok = min(h[:2]) >= 0.87; bad += not ok
        print(f"{'pass' if ok else 'FAIL'}  block correlation {rho}: known X inside {h[0]:.3f}, known Q inside {h[1]:.3f} of {len(hit)} cases (at least 0.87); mean r {np.mean(rr):.2f}, mean half-width of Q {h[2]:.3f}", flush=True)
    sys.exit(bad)


if __name__ == "__main__": selftest() if "--selftest" in sys.argv else report(Path(sys.argv[1]))
