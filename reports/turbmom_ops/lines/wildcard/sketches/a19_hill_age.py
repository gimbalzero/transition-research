"""Audition 19 (screen-grade; declared in STATE.md before this run): H3, does the excess g_sep/g_wall grow with layer age
x_s/theta0 within the hill DNS? a17's (F) reading unchanged."""
import io, contextlib, importlib.util, sys
import numpy as np
from scipy.interpolate import LinearNDInterpolator
from scipy.stats import spearmanr
spec = importlib.util.spec_from_file_location("a17", "a17_class_i.py"); A = importlib.util.module_from_spec(spec)
src = open("a17_class_i.py").read(); src = src[: src.index("LO, HI = 1 / 1.44, 1.44")]
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src, "a17_class_i.py", "exec"), A.__dict__)
sys.path.insert(0, A.R + "curvedstep_bentaleb2012_les"); import read_cbfs as RC
XSEP = {5600: 0.17, 10595: 0.20}
def theta_crest(re):
    d = A.RK.station(re, 1); km = int(np.argmax(d["U"])); y = d["y_H"][: km + 1] - d["y_H"][0]; u = d["U"][: km + 1] / d["U"][km]
    return float(np.trapezoid(u * (1 - u), y))
def stat(c, f, sc):
    m = c["S"] < 0; q = f(c["A"][m] / sc[0], c["B"][m] / sc[1]); r = np.sqrt(-c["S"][m]) / q; r = r[np.isfinite(r)]
    return (float(np.median(r)), len(r)) if len(r) >= 10 else (np.nan, len(r))
for wf in (0.1, 0.05, 0.2):
    W, P = A.load(wf)
    A_ = np.concatenate([w["A"] for w in W.values()]); B_ = np.concatenate([w["B"] for w in W.values()]); S_ = np.concatenate([w["S"] for w in W.values()])
    cv = S_ < 0; G = np.c_[A_[cv], B_[cv]]; sc = G.std(0); f = LinearNDInterpolator(G / sc, np.sqrt(-S_[cv]))
    print(f"\n===== window {wf}{' (primary)' if wf == 0.1 else ''} =====")
    ages, vals, per = [], [], {}
    for re in (5600, 10595):
        th = theta_crest(re); xs = [0.5, 1.0, 2.0, 3.0, 4.0]; row = []
        for x, c in zip(xs, P[f"hill {re}"]):
            s_, n = stat(c, f, sc); a = (x - XSEP[re]) / th; row.append((a, s_))
            if np.isfinite(s_): ages.append(a); vals.append(s_)
            print(f"  hill {re}: x/H {x}: age {a:6.1f} (theta0 {th:.4f} H)  g_sep/g_wall {s_:.2f} (n {n})")
        per[re] = row
    rho = spearmanr(ages, vals).correlation if len(vals) >= 3 else np.nan
    yo = [per[re][0][1] >= per[re][-1][1] for re in per if np.isfinite(per[re][0][1]) and np.isfinite(per[re][-1][1])]
    ka = not (rho > 0); kb = len(yo) == 2 and all(yo)
    print(f"  Spearman rho (pooled, n {len(vals)}): {rho:.2f};  youngest >= oldest at both Re: {kb}")
    if wf == 0.1:
        print(f"VERDICT (declared rule): (a) {'KILL' if ka else 'pass'}, (b) {'KILL' if kb else 'pass'} -> H3 {'DIES' if (ka or kb) else 'SURVIVES'} (screen-grade)")
    # reported: hump WRLES and curved step
    C = RC.columns(); w = RC.wall(); thc = float(np.interp(0.812, w["x"], w["theta"]))
    hum = list(zip(np.round(np.arange(0.66, 1.101, 0.02), 2), P["hump WRLES"]))
    print("  reported, hump WRLES (theta0 0.003 c): " + " ".join(f"{(x - 0.665) / 0.003:.0f}:{stat(c, f, sc)[0]:.2f}" for x, c in hum if x > 0.665))
    cs = []
    for x in [x for x in sorted(C) if 0.812 < x < 4.348][::4]:
        cc = C[x]; km = int(np.argmax(cc["U"])); s_ = stat(A.sep_set(cc["y"][: km + 1], cc["U"][: km + 1], cc["uv"][: km + 1], 1 / 13700, wf), f, sc)[0]
        cs.append(f"{(x - 0.812) / thc:.0f}:{s_:.2f}")
    print(f"  reported, curved step (theta0 {thc:.3f} H): " + " ".join(cs))
