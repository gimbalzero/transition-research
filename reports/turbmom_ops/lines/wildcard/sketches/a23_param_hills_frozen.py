"""Audition 23: the frozen seventh test (STATE.md 47893b2; adaptations and preconditions recorded before this run):
dose-response of the a20 statistic (median g_sep/g_wall, (F) at window 0.1; (P) fallback) in K_max across the 29
parameterized periodic hills (Xiao et al. 2020, Re_H 5600)."""
import io, contextlib, importlib.util, sys
import numpy as np
from scipy.interpolate import LinearNDInterpolator
from scipy.stats import spearmanr
spec = importlib.util.spec_from_file_location("a17", "a17_class_i.py"); A = importlib.util.module_from_spec(spec)
src = open("a17_class_i.py").read(); src = src[: src.index("LO, HI = 1 / 1.44, 1.44")]
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src, "a17_class_i.py", "exec"), A.__dict__)
sys.path.insert(0, A.R + "periodic_hills_parameterized_xiao2020"); import read_phx as RP
pre = importlib.util.spec_from_file_location("pre", "a23_precondition.py"); Pm = importlib.util.module_from_spec(pre)
with contextlib.redirect_stdout(io.StringIO()):
    pre.loader.exec_module(Pm)
def curv_theta(r):
    x, yw = r["x"], r["y_wall"]; d1 = np.gradient(yw, x); d2 = np.gradient(d1, x)
    kap = float(np.interp(r["x_sep"], x, d2 / (1 + d1 ** 2) ** 1.5))
    c = r["columns"][0]; km = int(np.argmax(c["U"])); u = c["U"][: km + 1] / c["U"][km]; th = float(np.trapezoid(u * (1 - u), c["y"][: km + 1]))
    return kap * th
for wf in (0.1, 0.05, 0.2):
    W, P = A.load(wf)
    A_ = np.concatenate([w["A"] for w in W.values()]); B_ = np.concatenate([w["B"] for w in W.values()]); S_ = np.concatenate([w["S"] for w in W.values()])
    cv = S_ < 0; G = np.c_[A_[cv], B_[cv]]; sc = G.std(0); f = LinearNDInterpolator(G / sc, np.sqrt(-S_[cv]))
    wp = np.array([w["peak"] for w in W.values() if w["peak"] is not None and w["peak"][1] < 0]); o = np.argsort(wp[:, 0]); bx, gy = wp[o, 0], np.sqrt(-wp[o, 1])
    res = []
    for n in RP.cases():
        r = RP.case(n)
        if "columns" not in r: continue
        cs = []
        for c in r["columns"][1:20]:
            km = int(np.argmax(c["U"])); cs.append(A.sep_set(c["y"][: km + 1], c["U"][: km + 1], c["uv"][: km + 1], 1 / RP.RE, wf))
        rF = []
        for c in cs:
            m = c["S"] < 0; q = f(c["A"][m] / sc[0], c["B"][m] / sc[1]); rr = np.sqrt(-c["S"][m]) / q; rF += list(rr[np.isfinite(rr)])
        rP = [np.sqrt(-c["peak"][1]) / np.interp(c["peak"][0], bx, gy) for c in cs if c["peak"][1] < 0 and bx[0] <= c["peak"][0] <= bx[-1]]
        st = float(np.median(rF)) if len(rF) >= 10 else (float(np.median(rP)) if len(rP) >= 3 else np.nan)
        res.append((n, Pm.kmax(r), st, len(rF), curv_theta(r), r["x_reat"] - r["x_sep"]))
    print(f"\n===== window {wf}{' (primary)' if wf == 0.1 else ''} =====")
    print("case                   K_max      statistic  n(F)   curv*theta   bubble L")
    for n, k, s_, nF, ct, L in sorted(res, key=lambda t: t[1]):
        print(f"{n:20}  {k:9.2e}   {s_:6.2f}   {nF:5d}   {ct:+8.4f}   {L:6.2f}")
    ok = [t for t in res if np.isfinite(t[2])]
    rho = spearmanr([t[1] for t in ok], [t[2] for t in ok]).correlation
    rho_c = spearmanr([t[4] for t in ok], [t[2] for t in ok]).correlation
    lvl = [t for t in ok if t[1] > 1e-6]; low = [t for t in lvl if t[2] <= 1.1]; hi = [t for t in lvl if t[2] >= 1.3]
    print(f"Spearman rho(K_max, statistic) = {rho:+.2f} over {len(ok)} cases;  rho(curvature*theta, statistic) = {rho_c:+.2f} (reported)")
    print(f"level: {len(lvl)} cases with K_max > 1e-6: {len(hi)} have statistic >= 1.3, {len(low)} have <= 1.1")
    if wf == 0.1:
        dose = "SUPPORTED (rho >= 0.8)" if rho >= 0.8 else ("REFUTED (rho <= 0.3)" if rho <= 0.3 else "undecided (0.3 < rho < 0.8)")
        level = "REFUTED" if low else ("SUPPORTED" if len(hi) == len(lvl) else "not refuted, not all >= 1.3")
        print(f"FROZEN-RULE REPORT: dose-response {dose}; level {level} (cases <= 1.1: {[t[0] for t in low]})")
