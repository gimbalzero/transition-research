"""Addendum 13 / screen of addendum 9 with the 21 Xiao main bubbles (upstream columns from derived_near.npz).
Screen-grade. Usage: python -I screen10x.py <repo>. Runs the committed screen10.py unchanged (its output is checked
against screen10.log), then adds Xiao at the k = 1 upstream column (x_sep - 0.05 L_b); k = 2 supplementary."""
import sys, io, contextlib, runpy
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
repo = Path(sys.argv[1]).resolve(); S = repo / "reports/turbmom_ops/ideas/inventor/2026-12-19_separated_growth_rate_screens"
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path(str(S / "screen10.py"), run_name="s10")
same = buf.getvalue() == (S / "screen10.log").read_text()
print(f"screen10.py rerun unchanged; output identical to committed screen10.log: {same}")
rows0, up, flows, phx = g["rows"], g["up"], g["flows"], g["phx"]
R = {"X " + o["nm"]: o["ratio_l"] for o in g["g"]["X"]}   # Xiao ratio_l as screens.py logged it (its res dict predates Xiao)
def xiao_rows(k):
    out, drop = [], []
    for nm in phx.cases():
        key = "X " + nm
        if key not in flows or flows[key]["Lb"] < 2: continue
        if R.get(key) is None: drop.append(key + " (no ratio_l)"); continue
        cn = phx.case_near(nm); col = cn["up"][k - 1]
        assert col["tag"][0] == k and col["xi"][0] < 0
        r, t, h = up(col["y"], col["U"], col["uv"], col["uu"], col["vv"])
        out.append((key, R[key], r, t, float(col["xi"][0] / flows[key]["Lb"])))
    return out, drop
def sp(rows, lab):
    A = np.array([r[1:4] for r in rows], float); s1 = spearmanr(A[:, 0], A[:, 1]); s2 = spearmanr(A[:, 0], A[:, 2])
    v = "INHERITED" if max(s1.statistic, s2.statistic) >= 0.5 else "SET EARLY IN THE LAYER"
    print(f"  {lab:34s} n {len(A):2d}: Spearman(ratio_l, rho_up) {s1.statistic:+.2f} (p {s1.pvalue:.2g}); "
          f"(ratio_l, tau*_up) {s2.statistic:+.2f} (p {s2.pvalue:.2g}) -> {v}")
    return v
X1, d1 = xiao_rows(1)
print("Xiao main bubbles at k = 1 (xi/L_b = -0.05): flow | ratio_l | rho_uv up | tau* up")
for r in X1: print(f"  {r[0]:22s} {r[1]:.2f} {r[2]:.3f} {r[3]:.5f}   (xi/L_b {r[4]:+.3f})")
print(f"Xiao dropped: {len(d1)} {d1}")
print("Frozen bar of addendum 9 (unchanged), primary station k = 1:")
v_with = sp(rows0 + X1, "WITH Xiao (decision, addendum 13)")
sp(rows0, "WITHOUT Xiao (= screen10.log)")
sp(X1, "Xiao alone (reported only)")
X2, _ = xiao_rows(2)
print("Supplementary, k = 2 (xi/L_b = -0.10), no verdict:")
sp(rows0 + X2, "WITH Xiao, k = 2"); sp(X2, "Xiao alone, k = 2")
print("Verdict (addendum 13, with Xiao):", v_with)
