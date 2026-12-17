"""D81 kill test K2a (SCREEN-GRADE, owner decision 2026-12-17): do small streamwise-invariant disturbances grow into
rolls under the second-order RDT stress relation, where a known roll-maker (QCR) does?

    python validation/turbmom_d81_k2a.py     # -> turbmom_d81_k2a.log

Frozen in D81 sections 6, 7 and 7.1 (reports/turbmom_derivations.md) before this script was written; judged SOUND
WITH LIMITS (reports/turbmom_ops/judge/D81_derivation_rev4.md). Infrastructure: src/turbmom/rolls.py, checked by
validation/turbmom_rolls_{operator,manufactured,base}_check.py. Never evidence, never on the scoreboard.
"""
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE.parent))
from turbmom import rolls  # noqa: E402
import turbmom_rolls_base_check as BC  # noqa: E402

FLOWS = (("couette", 500.0), ("channel", 2000.0))
MODELS = (("C0", "boussinesq"), ("C1", "qcr"), ("D81", "rdt2"))
GRIDS = {"G1": (150, 0.2), "G2": (300, 0.1), "G3": (600, 0.05)}
SCAN = np.geomspace(0.3, 30.0, 40)
THR = 1e-3            # u_tau/h
SHARE = 1e-3
WIN = (0.4, 25.0)


def growth(pr, q0, Re, bh):
    lam = np.linalg.eigvals(pr.reduced(pr.jacobian(q0, bh / Re))[0])
    return Re * float(np.max(lam.real))


def job(args):
    geo, Re, mname, model, gname = args
    n, y1 = GRIDS[gname]
    try:
        prb, q0, it, hist, ub0 = BC.base(geo, Re, n, y1)
    except RuntimeError as e:
        return dict(void=f"Newton: {e}")
    tw = prb.wall_shear(q0)
    ub = np.trapezoid(q0[0], prb.g.y) / prb.g.y[-1]
    if geo == "couette" and not all(abs(t - 1) <= 0.01 for t in tw):
        return dict(void=f"tau_w {tw}")
    if abs(ub - ub0) > 0.01 * abs(ub0):
        return dict(void=f"bulk {ub} vs {ub0}")
    pr = rolls.Problem(prb.g, model, walls=prb.walls, G=prb.G, closure=BC.CLOS, c_qcr=0.3 if model == "qcr" else None)
    gs = np.array([growth(pr, q0, Re, b) for b in SCAN])
    i = int(np.argmax(gs))
    lo, hi = (SCAN[max(i - 1, 0)], SCAN[min(i + 1, len(SCAN) - 1)])
    if i == 0:
        lo, hi = SCAN[0], SCAN[1]
    if i == len(SCAN) - 1:
        lo, hi = SCAN[-2], SCAN[-1]
    a, b = np.log(lo), np.log(hi); gr = (np.sqrt(5) - 1) / 2
    c, d = b - gr * (b - a), a + gr * (b - a)
    fc, fd = growth(pr, q0, Re, np.exp(c)), growth(pr, q0, Re, np.exp(d))
    for _ in range(15):
        if fc > fd:
            b, d, fd = d, c, fc; c = b - gr * (b - a); fc = growth(pr, q0, Re, np.exp(c))
        else:
            a, c, fc = c, d, fd; d = a + gr * (b - a); fd = growth(pr, q0, Re, np.exp(d))
    cands = [(fc, np.exp(c)), (fd, np.exp(d)), (gs[i], SCAN[i])]
    g, bp = max(cands)
    # step check at the refined peak
    L1 = pr.jacobian(q0, bp / Re); L2 = pr.jacobian(q0, bp / Re, eps_rel=rolls.EPS_REL / 2)
    mat = float(np.max(np.abs(L1 - L2)) / np.max(np.abs(L1)))
    M1, X = pr.reduced(L1); lam, V = np.linalg.eig(M1)
    g1 = Re * float(np.max(lam.real)); g2 = Re * float(np.max(np.linalg.eigvals(pr.reduced(L2)[0]).real))
    if mat >= 1e-6 or abs(g1 - g2) > 1e-4 * max(abs(g1), 1e-3):
        return dict(void=f"step check: matrix {mat:.1e}, g {g1:.6e} vs {g2:.6e}")
    k = int(np.argmax(lam.real))
    qhat = pr.full_vector(V[:, k], X)
    share = pr.roll_share(qhat, bp / Re)
    # realizability reading (base): (15/4)|dU/dy|/om > 2.010
    dU = np.abs(prb.g.Dy @ q0[0]); st = 3.75 * dU / q0[4]
    yplus = np.minimum(prb.g.y, 2 * Re - prb.g.y)
    bad = yplus[st > 2.010]
    real = (f"{bad.size}/{st.size} nodes, y+ {bad.min():.2f}-{bad.max():.2f}" if bad.size else "none")
    return dict(void=None, g=g1, bp=float(bp), share=share, scan=gs.tolist(), tw=tw, ub=ub, mat=mat, real=real,
                imag=float(lam[k].imag) * Re)


def classify(r1, r2):
    """§6/§7/§7.1 classes from two grids' results."""
    if r1.get("void") or r2.get("void"):
        return "VOID"
    g1, g2 = r1["g"], r2["g"]
    agree = abs(g1 - g2) <= 0.02 * abs(g2)
    interior = all(WIN[0] <= r["bp"] <= WIN[1] for r in (r1, r2))
    if g1 > THR and g2 > THR and agree:
        if not interior:
            return "UNRESOLVED"
        return "GROWS" if min(r1["share"], r2["share"]) >= SHARE else "GROWS-NO-ROLL"
    if g1 <= THR and g2 <= THR and abs(g1 - g2) <= max(0.02 * abs(g2), 1e-3):
        return "DECAYS"
    return "UNRESOLVED"


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    P("D81 K2a, SCREEN-GRADE (owner decision 2026-12-17): never evidence, never on the scoreboard.")
    P("Frozen: D81 sections 6, 7, 7.1 (judge/D81_derivation_rev4.md, SOUND WITH LIMITS). Host: pi-only k-omega (fact 64: chosen numbers).")
    P(f"scan beta h: 40 log points in [0.3, 30] + 15 golden-section steps; g = Re_tau max Re lambda (u_tau/h); thresholds g {THR}, roll share {SHARE}, window {WIN}")
    jobs = [(geo, Re, mn, m, gn) for geo, Re in FLOWS for mn, m in MODELS for gn in ("G1", "G2")]
    with Pool(4) as pool:
        res = dict(zip([(j[0], j[2], j[4]) for j in jobs], pool.map(job, jobs)))
    classes = {}
    esc = [(geo, Re, mn, m, "G3") for geo, Re in FLOWS for mn, m in MODELS
           if classify(res[(geo, mn, "G1")], res[(geo, mn, "G2")]) == "UNRESOLVED"]
    if esc:
        with Pool(4) as pool:
            for j, r in zip(esc, pool.map(job, esc)):
                res[(j[0], j[2], "G3")] = r
    P("")
    P("| flow | model | grid | g (u_tau/h) | beta_p h | lambda_z/h | Im lambda h/u_tau | roll share | step check (matrix) | class |")
    P("|---|---|---|---|---|---|---|---|---|---|")
    for geo, Re in FLOWS:
        for mn, m in MODELS:
            c = classify(res[(geo, mn, "G1")], res[(geo, mn, "G2")])
            if c == "UNRESOLVED" and (geo, mn, "G3") in res:
                c3 = classify(res[(geo, mn, "G2")], res[(geo, mn, "G3")])
                c = c3 if c3 != "UNRESOLVED" else "UNRESOLVED"
            classes[(geo, mn)] = c
            for gn in ("G1", "G2", "G3"):
                r = res.get((geo, mn, gn))
                if r is None:
                    continue
                if r.get("void"):
                    P(f"| {geo} {Re:g} | {mn} | {gn} | VOID: {r['void']} | | | | | | {c} |")
                    continue
                P(f"| {geo} {Re:g} | {mn} | {gn} | {r['g']:+.5e} | {r['bp']:.4f} | {2 * np.pi / r['bp']:.3f} | {r['imag']:+.2e} | "
                  f"{r['share']:.3e} | {r['mat']:.1e} | {c} |")
    P("")
    P("Scan g(beta h) on G2 (reading):")
    for geo, Re in FLOWS:
        for mn, m in MODELS:
            r = res[(geo, mn, "G2")]
            if not r.get("void"):
                P(f"  {geo} {mn}: " + " ".join(f"{b:.2f}:{x:+.3e}" for b, x in list(zip(SCAN, r["scan"]))[::4]))
    P("")
    P("Realizability reading (base, G2): nodes with (15/4)|dU/dy|/om > 2.010: "
      + "; ".join(f"{geo}: {res[(geo, 'C0', 'G2')].get('real', 'VOID')}" for geo, _ in FLOWS))
    P("")
    cc = {mn: classes[("couette", mn)] for mn, _ in MODELS}
    if "VOID" in cc.values():
        out = "VOID (a Couette row is VOID)"
    elif cc["C0"] != "DECAYS":
        out = "STOP: C0 does not decay; nothing about D81 is read"
    elif cc["C1"] == "GROWS":
        out = {"DECAYS": "KILL (screen-grade): D81 makes no rolls from small disturbances where QCR does; subcritical rolls not excluded",
               "GROWS-NO-ROLL": "KILL (screen-grade): D81's growing mode carries no roll; subcritical rolls not excluded",
               "GROWS": "SURVIVES to K2b (screen-grade)",
               "UNRESOLVED": "no verdict (D81 unresolved); K2b seeded test with the carried kill"}[cc["D81"]]
    else:
        out = f"UNINFORMATIVE on the comparison (C1 {cc['C1']}); D81 is {cc['D81']}; K2b seeded test with the carried kill"
    P("Couette classes: " + ", ".join(f"{k} {v}" for k, v in cc.items()))
    P("Channel classes (reading, no criterion): " + ", ".join(f"{mn} {classes[('channel', mn)]}" for mn, _ in MODELS))
    P(f"K2a OUTCOME: {out}")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
