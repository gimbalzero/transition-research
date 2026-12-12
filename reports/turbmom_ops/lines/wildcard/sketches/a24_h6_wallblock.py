"""Audition 24: the frozen H6 (wall blocking) test (STATE.md 0dc586c; preconditions and disclosed adaptations recorded before
this run; a24_precondition.log). Part 1 (blind): wall-free flows read by the unchanged a17/a20/a23 statistic against the same
attached surface. Part 2 (semi-blind): per-station statistic against d_wall/delta_omega at the stress peak over the 37
separated cases scored before; within-case trend on the hills."""
import numpy as np
from scipy.interpolate import LinearNDInterpolator
from scipy.stats import spearmanr
import a24_common as C
A = C.A


def reference(wf):
    W, _ = A.load(wf)
    A_ = np.concatenate([w["A"] for w in W.values()]); B_ = np.concatenate([w["B"] for w in W.values()]); S_ = np.concatenate([w["S"] for w in W.values()])
    cv = S_ < 0; G = np.c_[A_[cv], B_[cv]]; sc = G.std(0); f = LinearNDInterpolator(G / sc, np.sqrt(-S_[cv]))
    wp = np.array([w["peak"] for w in W.values() if w["peak"] is not None and w["peak"][1] < 0]); o = np.argsort(wp[:, 0])
    return f, sc, wp[o, 0], np.sqrt(-wp[o, 1])


def ratios(c, ref):
    f, sc, bx, gy = ref
    m = c["S"] < 0; q = f(c["A"][m] / sc[0], c["B"][m] / sc[1]); r = np.sqrt(-c["S"][m]) / q; rF = list(r[np.isfinite(r)])
    rP = [np.sqrt(-c["peak"][1]) / np.interp(c["peak"][0], bx, gy)] if (c["peak"][1] < 0 and bx[0] <= c["peak"][0] <= bx[-1]) else []
    return rF, rP


def flow_stat(cs, ref):
    rF, rP = [], []
    for c in cs:
        a, b = ratios(c, ref); rF += a; rP += b
    if len(rF) >= 10: return float(np.median(rF)), len(rF), "F"
    if len(rP) >= 3: return float(np.median(rP)), len(rP), "P"
    return np.nan, len(rF), "-"


F = C.free_shear(); Wc = C.wall_cases()
P1 = {}; P2 = {}
for wf in (0.1, 0.05, 0.2):
    ref = reference(wf)
    print(f"\n==================== window {wf}{' (primary)' if wf == 0.1 else ''} ====================")
    print("PART 1 (blind): wall-free flows; statistic = (F) median if >= 10 matched points, else (P) median if >= 3 peaks")
    for name, fl in F.items():
        out = {}
        for sel in ("primary", "all"):
            idx = fl["primary"] if sel == "primary" else range(len(fl["stations"]))
            cs = []
            for i in idx:
                s = fl["stations"][i]; y, U, uv = C.orient(s["y"], s["U"], s["uv"], fl["kind"], +1)
                if C.raw_points_in_window(y, U, uv)[0] < 8: continue
                cs.append(A.sep_set(y, U, uv, s["nu"], wf))
            out[sel] = flow_stat(cs, ref) + (len(cs),)
        P1[(name, wf)] = out["primary"][0]
        (sp, npt, how, ns), (sa, npa, hwa, nsa) = out["primary"], out["all"]
        print(f"  {name:26} tier {fl['tier']:7} primary: {sp:5.2f} ({how}, {npt} pts, {ns} stations)   all stations: {sa:5.2f} ({hwa}, {npa} pts, {nsa} stations)")
    # PART 2
    rows = []
    for case, sts in Wc.items():
        for st in sts:
            c = A.sep_set(st["y"], st["U"], st["uv"], st["nu"], wf)
            rF, rP = ratios(c, ref)
            s_ = float(np.median(rF)) if len(rF) >= 5 else (rP[0] if rP else np.nan)
            if not np.isfinite(s_): continue
            d0, dw, ypk = C.d_wall(st); d1 = C.d_wall(st, reader_wall=True)[0]
            rows.append((case, st["x"], d0 / dw, d1 / dw, s_))
    P2[wf] = rows
    xs = np.array([r[2] for r in rows]); xr = np.array([r[3] for r in rows]); ss = np.array([r[4] for r in rows])
    rho = spearmanr(xs, ss).correlation; rho_r = spearmanr(xr, ss).correlation
    q = np.quantile(xs, np.linspace(0, 1, 6)); bins = np.clip(np.searchsorted(q, xs, side="right") - 1, 0, 4)
    med = [float(np.median(ss[bins == k])) for k in range(5)]; edges = [f"{q[k]:.2f}-{q[k + 1]:.2f}" for k in range(5)]
    mono = all(med[k + 1] >= med[k] - 0.05 for k in range(4))
    cases = sorted(set(r[0] for r in rows)); loo = []
    for cz in cases:
        mm = np.array([r[0] != cz for r in rows]); loo.append(spearmanr(xs[mm], ss[mm]).correlation)
    print(f"PART 2 (semi-blind): {len(rows)} scored stations in {len(cases)} cases")
    print(f"  pooled Spearman rho(d_wall/delta_omega, statistic) = {rho:+.2f}  (fork, reader wall: {rho_r:+.2f}); leave-one-case-out range {min(loo):+.2f}..{max(loo):+.2f}")
    print("  5 equal-count bins of d_wall/delta_omega: " + "; ".join(f"[{e}] median {m:.2f}" for e, m in zip(edges, med)) + f"  -> monotone (tol 0.05): {mono}")
    for case in cases:
        if case.startswith("Xiao"): continue
        r_ = [r for r in rows if r[0] == case]
        print(f"  {case:14}: {len(r_):3d} stations  d_wall/delta_omega {np.median([r[2] for r in r_]):5.2f} (median)  statistic {np.median([r[4] for r in r_]):.2f} (median)")
    xi = [r for r in rows if r[0].startswith("Xiao")]
    print(f"  Xiao (29 cases pooled): {len(xi)} stations  d_wall/delta_omega median {np.median([r[2] for r in xi]):.2f}  statistic median {np.median([r[4] for r in xi]):.2f}")
    wc = []
    for case in cases:
        if not (case.startswith("Xiao") or case.startswith("hill")): continue
        r_ = [r for r in rows if r[0] == case]
        if len(r_) >= 5: wc.append((case, spearmanr([r[2] for r in r_], [r[4] for r in r_]).correlation, len(r_)))
    pos = [w for w in wc if w[1] > 0]; nonpos = [w for w in wc if not (w[1] > 0)]
    print(f"  within-case (hills with >= 5 scored stations): {len(wc)} cases; rho > 0 in {len(pos)}, rho <= 0 in {len(nonpos)}; median rho {np.median([w[1] for w in wc]):+.2f}")
    print("    " + ", ".join(f"{c.replace('Xiao ', '')} {r:+.2f}" for c, r, n in wc))
    if wf == 0.1:
        P2["verdict"] = (rho, mono, len(pos), len(nonpos), len(wc))

# ---------------------------------------------------------------- frozen-rule report (window 0.1)
print("\n==================== FROZEN-RULE REPORT (window 0.1) ====================")
A_plane = [n for n, f in F.items() if f["tier"] == "A" and f["plane"]]
sc = {n: P1[(n, 0.1)] for n in A_plane if np.isfinite(P1[(n, 0.1)])}
B_ref = [n for n, f in F.items() if f["tier"] == "B" and all(np.isfinite(P1[(n, w)]) and P1[(n, w)] <= 1.1 for w in (0.1, 0.05, 0.2))]
low = [n for n, v in sc.items() if v <= 1.1]
if not sc: p1 = "INCONCLUSIVE (no Tier-A plane flow scorable)"
elif low or B_ref: p1 = f"H6 REFUTED by {low + B_ref}"
elif all(v >= 1.4 for v in sc.values()): p1 = "H6 SUPPORTED (every scorable Tier-A plane flow >= 1.4)"
else: p1 = "neither supported nor refuted (some Tier-A plane flow in 1.1-1.4)"
print(f"Part 1: scorable Tier-A plane flows {len(sc)} of {len(A_plane)}: " + ", ".join(f"{k} {v:.2f}" for k, v in sc.items()) + f"  -> {p1}")
print("        round jet (separate): " + f"{P1[('HCG94 round jet', 0.1)]:.2f}; Tier B: " + ", ".join(f"{n} {P1[(n, 0.1)]:.2f}" for n, f in F.items() if f["tier"] == "B"))
rho, mono, npos, nnon, nwc = P2["verdict"]
p2 = "SUPPORTED (rho >= +0.6 and monotone)" if (rho >= 0.6 and mono) else ("REFUTED (rho <= +0.2)" if rho <= 0.2 else "neither (rho in (0.2, 0.6) or bins not monotone)")
wcv = "SUPPORTED (positive in >= 2/3)" if npos >= 2 / 3 * nwc else ("REFUTED (majority rho <= 0)" if nnon > nwc / 2 else "neither")
print(f"Part 2 pooled: rho {rho:+.2f}, monotone {mono} -> {p2}")
print(f"Part 2 within-case: {npos} of {nwc} positive -> {wcv}")
