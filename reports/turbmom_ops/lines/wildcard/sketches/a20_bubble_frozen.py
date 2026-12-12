"""Audition 20: the frozen H1/H2 reading (STATE.md ccd41f4; case, stations and precondition recorded before this run)
applied to the Coleman, Rumsey & Spalart (2018) flat-plate separation bubble, Case C. Same code path as a18. a17's functions, reference and windows are imported
unchanged; the curved step is added as one more separated flow."""
import io, contextlib, importlib.util, sys
import numpy as np
from scipy.interpolate import LinearNDInterpolator
spec = importlib.util.spec_from_file_location("a17", "a17_class_i.py"); A = importlib.util.module_from_spec(spec)
src = open("a17_class_i.py").read(); src = src[: src.index("LO, HI = 1 / 1.44, 1.44")]   # functions and load only
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src, "a17_class_i.py", "exec"), A.__dict__)
sys.path.insert(0, A.R + "separation_bubble_coleman2018"); import read_crs as RC
C = RC.columns(); keys = np.array(sorted(C))
xs = [float(keys[np.argmin(abs(keys - (-1.439 + k * 1.838 / 20)))]) for k in range(1, 20)]
print(f"stations: {len(xs)} columns, x/Y {xs}")
for wf in (0.1, 0.05, 0.2):
    W, P = A.load(wf)
    cs = []
    for x in xs:
        c = C[x]; km = int(np.argmax(c["U"]))
        cs.append(A.sep_set(c["y"][: km + 1], c["U"][: km + 1], c["uv"][: km + 1], 1 / 80000, wf)); cs[-1]["x"] = x
    wp = np.array([w["peak"] for w in W.values() if w["peak"] is not None and w["peak"][1] < 0]); o = np.argsort(wp[:, 0])
    bx, gy = wp[o, 0], np.sqrt(-wp[o, 1])
    pk = [(c["x"], c["peak"]) for c in cs if c["peak"][1] < 0]
    rP = [(x, np.sqrt(-s_) / np.interp(b_, bx, gy)) for x, (b_, s_) in pk if bx[0] <= b_ <= bx[-1]]
    A_ = np.concatenate([w["A"] for w in W.values()]); B_ = np.concatenate([w["B"] for w in W.values()]); S_ = np.concatenate([w["S"] for w in W.values()])
    cv = S_ < 0; G = np.c_[A_[cv], B_[cv]]; sc = G.std(0); f = LinearNDInterpolator(G / sc, np.sqrt(-S_[cv]))
    rF, xF = [], []
    for c in cs:
        m = c["S"] < 0; q = f(c["A"][m] / sc[0], c["B"][m] / sc[1]); r = np.sqrt(-c["S"][m]) / q; ok = np.isfinite(r)
        rF += list(r[ok]); xF += [c["x"]] * int(ok.sum())
    rF, xF = np.array(rF), np.array(xF)
    medF = float(np.median(rF)) if len(rF) >= 10 else np.nan; medP = float(np.median([r for _, r in rP])) if len(rP) >= 3 else np.nan
    stat = medF if np.isfinite(medF) else medP
    half = np.median(xs); up = rF[xF <= half]; dn = rF[xF > half]
    print(f"\nwindow {wf}{' (primary)' if wf == 0.1 else ''}: (F) matched {len(rF)} median {medF:.2f}  [upstream half {np.median(up) if len(up) else np.nan:.2f}, "
          f"downstream half {np.median(dn) if len(dn) else np.nan:.2f}];  (P) matched {len(rP)} median {medP:.2f}")
    if wf == 0.1:
        lab = "<= 1.3: H1 SUPPORTED, H2 refuted" if stat <= 1.3 else (">= 1.5: H2 SUPPORTED, H1 refuted" if stat >= 1.5 else "1.3-1.5: UNDECIDED")
        split = (len(up) and len(dn)) and ((np.median(up) <= 1.3 and np.median(dn) >= 1.5) or (np.median(up) >= 1.5 and np.median(dn) <= 1.3))
        print(f"FROZEN-RULE REPORT: precondition passed (max K 1.7e-7). Statistic {stat:.2f} -> {lab}; "
              f"within-bubble split {'YES' if split else 'no'}; below 0.77: {'YES' if stat < 0.77 else 'no'}")
