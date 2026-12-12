"""Audition 31 (frozen at cad08d0): class-level test of 2-D S,Omega algebraic closures via the stress-strain principal-axis
misalignment Delta on the 29 Xiao hills, in the torque tool's cells and regions (tool imported unchanged). DNS stresses
are read through the tool's prepare(..., allow_dns_stresses=True) with a NULL closure: a data reading, not a closure."""
import importlib.util, os, sys, contextlib, io
import numpy as np
import scipy
print(f"python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}")
print("label: DNS stresses read via prepare(allow_dns_stresses=True) with a null closure -- a DATA READING, not an oracle closure.")
print("label: Re_t in recirculation cells cannot be checked (Xiao dissipation undefined at source).")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../../.."))
def load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
TS = load("ts", os.path.join(ROOT, "reports/turbmom_ops/lines/cleanslate/torque_score/torque_score.py"))
with contextlib.redirect_stdout(io.StringIO()):
    CV = load("cv", os.path.join(HERE, "a31_curves.py"))
sys.path.insert(0, os.path.join(ROOT, "data/periodic_hills_parameterized_xiao2020")); import read_phx as RP
RMAX = 1.5588
def ang(N, R12, s, t):
    d = np.arctan2(R12, N / 2) - np.arctan2(-t, -s); return (d + np.pi) % (2 * np.pi) - np.pi
# ---- attached reference: Lee-Moser channel outer layer
ref = []
for re_ in (1000, 5200):
    pre = os.path.join(ROOT, f"data/wall_budget_dns/channel_lee_moser/LM_Channel_{re_}_")
    m = np.loadtxt(pre + "mean_prof.dat", comments="%"); f = np.loadtxt(pre + "vel_fluc_prof.dat", comments="%")
    sel = (m[:, 0] >= 0.2) & (m[:, 0] <= 0.8); Uy = m[sel, 3]; N = f[sel, 2] - f[sel, 3]; R12 = f[sel, 5]
    d2 = ang(N, R12, np.zeros_like(Uy), Uy / 2); w = Uy / 2
    ref.append(dict(re=re_, t2=np.median(np.tan(d2)), sgn=np.sign(d2 * w), NR=np.median(N / -R12)))
    print(f"channel Lee-Moser {re_} (y/delta 0.2-0.8, r = 1): median tan2Delta {ref[-1]['t2']:.3f}, N/(-R12) {ref[-1]['NR']:.2f}, "
          f"sign(Delta*w) = +1 in {np.mean(ref[-1]['sgn'] > 0):.2f} of points")
sig_ref = 1.0 if np.mean(np.concatenate([r["sgn"] for r in ref]) > 0) >= 0.5 else -1.0
print(f"sigma_ref = {sig_ref:+.0f};  baselines at r = 1: F2 {CV.wj(1.0)[1]:.3f}, QCR {CV.qcr(1.0):.3f}")
# ---- cells
def cl(name):
    a = float(name.split("-")[0].replace("alph", "").replace("075", "0.75").replace("125", "1.25").replace("05", "0.5").replace("10", "1.0").replace("15", "1.5")) if False else name.split("-")[0]
    return {"alph05": "a0.5", "alph075": "a0.75-1.0", "alph10": "a0.75-1.0", "alph125": "a1.25-1.5", "alph15": "a1.25-1.5"}[a]
rows = []; ntool = {"shear": 0, "recirc": 0}
null = lambda ctx: {"N": np.full_like(ctx["y"], np.nan), "R12": np.full_like(ctx["y"], np.nan)}
for name in RP.cases():
    r = RP.case(name)
    if "columns" not in r: continue
    P = TS.prepare(r["columns"], null, allow_dns_stresses=True)
    for c in TS.cells(P):
        ntool[c["reg"]] += 1
        col = P[c["j"] + 1]; ym = 0.5 * (c["y1"] + c["y2"])
        v = {f: float(np.interp(ym, col["y"], col[f])) for f in ("U_x", "U_y", "V_x", "uu", "vv", "uv")}
        s, t, w = v["U_x"], 0.5 * (v["U_y"] + v["V_x"]), 0.5 * (v["U_y"] - v["V_x"])
        S = 2 * np.hypot(s, t); Om = 2 * abs(w); N = v["uu"] - v["vv"]; R12 = v["uv"]; amag = np.hypot(N / 2, R12)
        if not all(np.isfinite([s, t, w, N, R12])) or S < 0.1 or amag < 0.001: continue
        d2 = ang(N, R12, s, t); rr = Om / S
        rows.append(dict(case=name, geo="-".join(name.split("-")[:2]), cl=cl(name), reg=c["reg"], r=rr, d=d2 / 2, t2=np.tan(d2), sw=np.sign(d2 * w),
                         gwj=CV.wj(rr)[1] if rr < RMAX else np.nan, gq=CV.qcr(rr), NR=N / -R12 if R12 != 0 else np.nan))
print(f"tool cells: shear {ntool['shear']}, recirc {ntool['recirc']}; reliable: shear {sum(x['reg'] == 'shear' for x in rows)}, recirc {sum(x['reg'] == 'recirc' for x in rows)}"
      f"  (coverage shear {sum(x['reg'] == 'shear' for x in rows) / max(ntool['shear'], 1):.2f}, recirc {sum(x['reg'] == 'recirc' for x in rows) / max(ntool['recirc'], 1):.2f})")
CL = ("a0.5", "a0.75-1.0", "a1.25-1.5")
def rule(sel, fn, test, label):
    pooled = fn(sel); per = {}
    for c in CL:
        sub = [x for x in sel if x["cl"] == c]; per[c] = fn(sub) if len(sub) >= 10 else None
    q = [c for c in CL if per[c] is not None]
    if len(q) < 2: verdict = "NOT EVALUATED (fewer than 2 qualifying clusters)"
    else:
        hits = [c for c in q if test(per[c])]; verdict = ("KILL" if (test(pooled) and len(hits) >= 2) else "no kill") + f" (pooled {'meets' if test(pooled) else 'does not meet'} the kill condition; clusters meeting it: {hits})"
    print(f"{label}: pooled {pooled:.3f} (n {len(sel)}); " + ", ".join(f"{c} {per[c]:.3f} (n {sum(x['cl'] == c for x in sel)})" if per[c] is not None else f"{c} n {sum(x['cl'] == c for x in sel)} (<10)" for c in CL) + f"  -> {verdict}")
    return verdict
for reg in ("recirc", "shear"):
    R = [x for x in rows if x["reg"] == reg]
    print(f"\n=== region {reg} ({'DECISIVE' if reg == 'recirc' else 'reported'}) ===")
    print(f"   r = |Omega|/|S|: median {np.median([x['r'] for x in R]):.2f}, IQR {np.percentile([x['r'] for x in R], 25):.2f}-{np.percentile([x['r'] for x in R], 75):.2f}; "
          f"N/(-R12) median {np.nanmedian([x['NR'] for x in R]):.2f}; tan2Delta median {np.median([x['t2'] for x in R]):.3f}")
    k1 = rule(R, lambda S: float(np.mean([x["sw"] == sig_ref for x in S])) if S else np.nan, lambda v: v < 0.5, "   K1 fraction sign(Delta*w) = sigma_ref")
    sub = [x for x in R if x["r"] < RMAX]; frac_out = 1 - len(sub) / max(len(R), 1)
    print(f"   fraction of cells with r >= r_max (F2 undefined): {frac_out:.2f}")
    kf2 = rule(sub, lambda S: float(np.median([x["t2"] / x["gwj"] for x in S])) if S else np.nan, lambda v: not (1 / 1.5 <= v <= 1.5), "   K-F2 median tan2Delta_DNS / G_WJ(r)")
    kq = rule(R, lambda S: float(np.median([x["t2"] / x["gq"] for x in S])) if S else np.nan, lambda v: not (1 / 1.5 <= v <= 1.5), "   QCR (baseline) median tan2Delta_DNS / G_QCR(r)")
    if reg == "recirc":
        V = dict(K1=k1, KF2=kf2, F2undef=frac_out > 0.5, QCR=kq)
P2 = [x for x in rows if x["r"] < 0.2]
print("\n=== K2 (both regions, r < 0.2) ===")
k2 = rule(P2, lambda S: float(np.degrees(np.median([abs(x["d"]) for x in S]))) if S else np.nan, lambda v: v >= 15, "   K2 median |Delta| in degrees")
print("\nper-geometry recirc medians (geometry: n, fraction sign = sigma_ref, median tan2Delta/G_WJ, median r):")
for g in sorted(set(x["geo"] for x in rows)):
    G = [x for x in rows if x["geo"] == g and x["reg"] == "recirc"]
    if not G: continue
    gw = [x["t2"] / x["gwj"] for x in G if np.isfinite(x["gwj"])]
    print(f"   {g:18} n {len(G):3d}  sign {np.mean([x['sw'] == sig_ref for x in G]):.2f}  WJ ratio {np.median(gw) if gw else np.nan:6.2f}  r {np.median([x['r'] for x in G]):.2f}")
cls_kill = V["K1"].startswith("KILL") or k2.startswith("KILL")
f2_kill = V["KF2"].startswith("KILL") or V["F2undef"]
print(f"\nFROZEN-RULE REPORT: class (all 2-D S,Omega algebraic closures): {'KILLED' if cls_kill else 'not killed'} (K1: {V['K1']}; K2: {k2});  "
      f"F2: {'KILLED' if f2_kill else 'not killed'} (K-F2: {V['KF2']}; undefined over recirc: {V['F2undef']});  QCR baseline: {V['QCR']}")
