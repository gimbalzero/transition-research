"""D73 Phase B (frozen: reports/turbmom_derivations.md D73 §10 as amended by §11 at 6d59ee18 and §11.1 at 2866ec32; judge
DERIVATION report 4 SOUND WITH LIMITS).  Held-out assumption test of ledger #93 on Coleman, Rumsey & Spalart (2018)
Case B: Q = (dU_M + dU_O)_P - (dU_M + dU_O)_ref, the Principle's middle/outer frozen-stress Delta U (reading B, delta99
edge) against the Re_tau-matched ZPG reference, classified H1 (Q < -b), N0 (|Q| <= b), H2 (Q > +b) with
b = u_num(Q) + u_num(ref) + u_match + u_DL + u_ref + u_stat + u_edge (U+ units, linear sum, every term printed).
Reuses validation/turbmom_d73_phaseA.py's split() and ZPG reference unchanged.
    python validation/turbmom_d73_phaseB.py   -> .log
"""
import io
import contextlib
import importlib.util
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "data" / "separation_bubble_coleman2018"))
import read_crs  # noqa: E402

spec = importlib.util.spec_from_file_location("pa", ROOT / "validation" / "turbmom_d73_phaseA.py")
PA = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(PA)                      # builds PA.ZPG (Phase A's reference) and its prints (discarded)

XSEP = -1.198
S = read_crs.surface("B"); NU = read_crs.nu("B"); COLS = read_crs.columns("B")
DUE = np.gradient(S["Ue"], S["x"], edge_order=2)


def station(xt, dscale=1.0):
    key = min(COLS, key=lambda k: abs(k - xt)); c = COLS[key]; x = float(c["x"][0])
    o = np.argsort(c["y"]); y, U, uv = c["y"][o], c["U"][o], c["uv"][o]
    Ue = float(np.interp(x, S["x"], S["Ue"])); cf = float(np.interp(x, S["x"], S["Cf"]))
    k = np.where(U >= 0.99 * Ue)[0]
    if len(k) == 0 or cf <= 0:
        return dict(x=x, ok=False, why="U never reaches 0.99 U~e" if len(k) == 0 else "C_f <= 0")
    j = int(k[0])
    d99 = float(np.interp(0.99 * Ue, [U[j - 1], U[j]], [y[j - 1], y[j]])) if j > 0 else float(y[0])
    d = d99 * dscale
    ut = np.sqrt(cf / 2.0)
    beta = float(np.interp(x, S["x"], S["dstar"])) * (-Ue * float(np.interp(x, S["x"], DUE))) / (cf / 2.0)
    yp, Up, uvp = PA.wall(y * ut / NU, U / ut, uv / ut ** 2)
    a, un = PA.both(yp, Up, uvp, Ue / ut, d * ut / NU, beta)
    return dict(x=x, ok=True, d99=d99, Ret=d99 * ut / NU, Reth=float(np.interp(x, S["x"], S["Rtheta"])), beta=beta, a=a, un=un)


def mo(r):
    return r["M"] + r["O"]


def ref_at(R, key):
    """Per dataset: linear interpolation in ln R between the bracketing points (sorted by R); returns per-dataset
    (value, |lo - hi|, u_num sum of the two points, monotone flag) for datasets that cover R."""
    out = {}
    for src in ("DNS", "LES"):
        P = sorted((z[key], mo(z["a"]["P"]), z["un"]["P"]["M"] + z["un"]["P"]["O"]) for z in PA.ZPG if z["src"] == src)
        Rs = [p[0] for p in P]
        if not (Rs[0] <= R <= Rs[-1]):
            continue
        i = max(1, int(np.searchsorted(Rs, R)))
        lo, hi = P[i - 1], P[i]
        v = lo[1] + (hi[1] - lo[1]) * (np.log(R) - np.log(lo[0])) / (np.log(hi[0]) - np.log(lo[0]))
        nb = [P[k][1] for k in range(max(0, i - 2), min(len(P), i + 2))]
        dif = np.diff(nb); mono = bool(np.all(dif >= 0) or np.all(dif <= 0))
        out[src] = (v, abs(lo[1] - hi[1]), lo[2] + hi[2], mono)
    return out


def ref(Ret, Reth):
    a = ref_at(Ret, "Ret")
    if not a:
        return None
    vals = [v[0] for v in a.values()]
    r = float(np.mean(vals)); uDL = abs(vals[0] - vals[1]) if len(vals) == 2 else 0.0
    umatch = max(v[1] for v in a.values()); unum = sum(v[2] for v in a.values()); mono = all(v[3] for v in a.values())
    b = ref_at(Reth, "Reth")
    rth = float(np.mean([v[0] for v in b.values()])) if b else r
    return dict(r=r, uDL=uDL, umatch=umatch, unum=unum, mono=mono, uref=abs(r - rth), src="+".join(a), thcov=bool(b))


print("D73 Phase B, Coleman Case B (frozen §10/§11/§11.1). Q, b and terms in U+ units.")
print("ZPG reference: Phase A's pooled DNS/LES set, (dU_M + dU_O) of the Principle, matched on Re_tau.")
rows = []
for xt in (-4.0, -3.5, -3.0, -2.5, -2.0):
    st = station(xt)
    tag = f"x/Y {st['x']:+.4f}"
    if not st["ok"]:
        print(f"  {tag}: UNRESOLVED ({st['why']})"); rows.append((tag, None)); continue
    if XSEP - st["x"] < 2.0 * st["d99"]:
        print(f"  {tag}: excluded (x_sep - x = {XSEP - st['x']:.3f} < 2 delta99 = {2 * st['d99']:.3f})"); continue
    Q = mo(st["a"]["P"])
    rf = ref(st["Ret"], st["Reth"])
    if rf is None:
        print(f"  {tag}: UNRESOLVED (no ZPG dataset covers Re_tau {st['Ret']:.0f})"); rows.append((tag, None)); continue
    Qx = Q - rf["r"]
    unQ = st["un"]["P"]["M"] + st["un"]["P"]["O"]
    nb = [xt + 0.05] if xt <= -3.999 else [xt - 0.05, xt + 0.05]
    qn = []
    for xn in nb:
        sn = station(xn); rn = ref(sn["Ret"], sn["Reth"]) if sn["ok"] else None
        qn.append(mo(sn["a"]["P"]) - rn["r"] if rn else np.nan)
    ustat = abs(qn[0] - Qx) if len(qn) == 1 else abs(qn[1] - qn[0]) / 2.0
    e1, e2 = station(xt, 0.99), station(xt, 1.01)
    uedge = abs(mo(e1["a"]["P"]) - mo(e2["a"]["P"])) / 2.0
    terms = dict(u_num_Q=unQ, u_num_ref=rf["unum"], u_match=rf["umatch"], u_DL=rf["uDL"], u_ref=rf["uref"], u_stat=ustat, u_edge=uedge)
    b = float(sum(terms.values()))
    unres = st["un"]["P"]["W"] > 2.0 or not np.isfinite(b)
    cl = "UNRESOLVED" if unres else ("H1" if Qx < -b else ("H2" if Qx > b else "N0"))
    dom = max(terms, key=terms.get)
    note = ""
    if cl == "N0" and dom in ("u_stat", "u_ref", "u_match"):
        note = f"  [N0 reads 'not resolved': b dominated by {dom}]"
    Q72 = mo(st["a"]["72"]) - rf["r"]
    print(f"  {tag} delta99 {st['d99']:.4f} Re_tau {st['Ret']:6.0f} Re_theta {st['Reth']:6.0f} beta {st['beta']:6.2f} | "
          f"(M+O)_P {Q:+.3f} ref {rf['r']:+.3f} ({rf['src']}; monotone {'yes' if rf['mono'] else 'NO -> u_match an estimate'}; "
          f"Re_theta-covered {rf['thcov']}) | Q {Qx:+.3f} b {b:.3f} margin {abs(Qx) - b:+.3f} | "
          + " ".join(f"{k} {v:.3f}" for k, v in terms.items())
          + f" | u_num(W) {st['un']['P']['W']:.2f} | {cl}{note}")
    print(f"      reported only: W_P {st['a']['P']['W']:+.2f} W_72 {st['a']['72']['W']:+.2f} | inner dU (raw, not an excess) I_P {st['a']['P']['I']:+.3f} "
          f"I_72 {st['a']['72']['I']:+.3f} | D72 rule Q {Q72:+.3f}")
    rows.append((tag, dict(cl=cl if st["beta"] >= 1 else cl + " (beta < 1, not in set)", inset=st["beta"] >= 1 and cl != "UNRESOLVED",
                           c=cl, note=note)))
S_ = [r for _, r in rows if r and r["inset"]]
n = len(S_)
print(f"\nResolved beta >= 1 set: {n} station(s)")
if n < 3:
    print("VERDICT: NO VERDICT (fewer than 3 resolved beta >= 1 stations); ledger #93 stays open; no re-selection (§10 F5)")
else:
    cnt = {k: sum(1 for r in S_ if r["c"] == k) for k in ("H1", "N0", "H2")}
    print("  classes: " + ", ".join(f"{k} {v}" for k, v in cnt.items()))
    win = [k for k, v in cnt.items() if v >= 2 * n / 3]
    v = {"H1": "H1 HOLDS: the middle/outer Delta U excess recurs on Case B (R1 or R4 unseparated); no W-sign inference",
         "N0": "N0 HOLDS: no middle/outer excess beyond the reference on Case B (read 'not resolved' at flagged stations)",
         "H2": "H2 HOLDS: the middle/outer equilibrium gradient is too large on Case B; #93's H1 contradicted there"}
    print("VERDICT: " + (v[win[0]] if win else "NEITHER: per-station classes above; ledger #93 open"))
