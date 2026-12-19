"""Addendum 13 / near-detachment screen of addendum 11 with the 21 Xiao main bubbles (dense columns over
0 <= xi/L_b <= 0.1, wall line and p_near from derived_near.npz). Screen-grade. Usage: python -I screen11x.py <repo>.
Runs the committed screen11.py unchanged (output checked against screen11.log) and reuses its quantities()."""
import sys, io, contextlib, runpy
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
repo = Path(sys.argv[1]).resolve(); S = repo / "reports/turbmom_ops/ideas/inventor/2026-12-19_separated_growth_rate_screens"
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    g = runpy.run_path(str(S / "screen11.py"), run_name="s11")
same = buf.getvalue() == (S / "screen11.log").read_text()
print(f"screen11.py rerun unchanged; output identical to committed screen11.log: {same}")
F, Q, quantities, gs = g["F"], g["Q"], g["quantities"], g["g"]
station, phx, flows = gs["station"], gs["phx"], gs["flows"]
RX = {o["nm"]: o["ratio_l"] for o in gs["X"]}
per = lambda x, v, Lx: (np.r_[x - Lx, x, x + Lx], np.r_[v, v, v])            # periodic extension of a wall line
XN = []
for nm in phx.cases():
    key = "X " + nm
    if key not in flows or flows[key]["Lb"] < 2 or nm not in RX: continue
    c = phx.case(nm); cn = phx.case_near(nm); xs = c["x_sep"]; Lb = c["x_reat"] - xs; st = []
    for col in cn["near"]:
        xi = float(col["xi"][0]); y, U = col["y"], col["U"]
        if not (0 <= xi / Lb <= 0.1) or len(y) < 20: continue
        m = y <= y[int(np.argmax(U))]
        if m.sum() < 10: continue
        try: st.append((xs + xi, station(y[m], U[m], col["uv"][m], col["uu"][m], col["vv"][m], col["ww"][m])))
        except Exception: pass
    F[key] = dict(ratio=RX[nm], xs=xs, Lb=Lb, st=st, wall=per(c["x"], c["y_wall"], cn["Lx"]), cp=per(c["x"], cn["p_near"], cn["Lx"]), xiao=True)
    Q[key] = quantities(F[key]); XN.append(key)
print("Xiao: flow | ratio_l | stations in [0,0.1] | Q1 | Q2 | Q4 | Q5")
for k in XN:
    q = Q[k]; print(f"  {k:22s} {F[k]['ratio']:.2f} | {q['n_st']:2d} | {q['Q1']:+.3f} | {q['Q2']:+.2f} | {q['Q4']:+.3f} | {q['Q5']:+.2f}")
sign = {"Q1": +1, "Q2": +1, "Q4": -1, "Q5": -1}
prim = [n for n in F if not F[n].get("supp") and not F[n].get("xiao")]
sets = (("WITH Xiao (decision, addendum 13)", prim + XN, True), ("WITHOUT Xiao (= screen11.log)", prim, True),
        ("Xiao alone (reported only)", XN, False), ("WITH Xiao + Coleman (reported only)", list(F), False))
verdicts = {}
print("\nFrozen bar of addendum 11 (unchanged): predicted sign and |rho_s| >= 0.7, n >= 5")
for k in ("Q1", "Q2", "Q4", "Q5"):
    for lab, names, decide in sets:
        v = [(F[n]["ratio"], Q[n][k]) for n in names if not np.isnan(Q[n][k])]
        n = len(v)
        if n < 3: print(f"{k} {lab}: n {n} -> too few"); continue
        s = spearmanr([a for a, _ in v], [b for _, b in v])
        vd = "UNDECIDABLE (n<5)" if n < 5 else ("SURVIVES" if (np.sign(s.statistic) == sign[k] and abs(s.statistic) >= 0.7) else "KILLED")
        print(f"{k} {lab:36s} n {n:2d} Spearman {s.statistic:+.2f} (p {s.pvalue:.2g}) {vd if decide else '(' + vd + ', not a verdict)'}")
        if lab.startswith("WITH Xiao ("): verdicts[k] = (n, round(float(s.statistic), 2), vd)
print("\nVerdicts (addendum 13, with Xiao):", verdicts)
