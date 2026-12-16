"""SKETCH, SCREEN-GRADE (sketch lane; never evidence, never on the scoreboard): Baumert's pi-only closure, step 2.

    python validation/turbmom_sketch_baumert.py            # step 2 -> turbmom_sketch_baumert.log

Note and written prediction, committed before this script ran: reports/turbmom_ops/sketches/baumert_closure.md.

The rule (Baumert, arXiv:0907.0223 and arXiv:1203.5042, in k-omega variables with omega = pi Omega):
    nu_t = k/omega;  alpha = 1/2, beta = beta* = 1/pi^2, sigma = sigma* = 1; no cross diffusion, no limiter;
    molecular viscosity added to every diffusivity and the stress (chosen, not in the source);
    wall: k = 0, omega -> 6 nu / (beta y^2).
No fitted and no measured number.  The constants dictionaries komega.W06 and sigma.KW06 are overridden inside this
process only (src/ is not modified, defaults untouched); the scorecard model "komega" then runs through the ladder's
own step-2 functions (validation/turbmom_ladder.py), imported, not copied.  The textbook baseline runs in the same
pool as the control (sigma.py length rule; the override does not reach it).
"""
import argparse
import sys
import warnings
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import turbmom_ladder as L  # noqa: E402
from turbmom import komega, sigma as SG, rans1d  # noqa: E402

PI = np.pi
KAPPA = 1.0 / np.sqrt(2.0 * PI)
RULE = "baumert"
FAMILIES = (("channel", "par:channel"), ("pipe", "par:pipe"), ("open channel", "par:open_channel"),
            ("plane Couette", "par:couette"), ("Couette-Poiseuille", "kkh:"))


def override():
    """Process-local constants (workers are forked after this call and inherit it)."""
    komega.W06.update(a=0.5, b=1.0 / PI**2, bs=1.0 / PI**2, s=1.0, ss=1.0, sd=0.0)
    SG.KW06.update(alpha=0.5, beta0=1.0 / PI**2, bstar=1.0 / PI**2, sk=1.0, sw=1.0, sd=0.0, clim=0.0)


def family(key):
    for name, pre in FAMILIES:
        if key.startswith(pre):
            return name
    return "other"


def reading(P):
    """Intercept B and peak k+ at channel Re_tau 5200 on the two ladder grids (definition fixed in the note)."""
    P("")
    P("Reading (not part of the verdict): channel Re_tau 5200, B = mean of U+ - ln(y+)/kappa, kappa = 1/sqrt(2 pi), "
      "over 100 <= y+ <= 0.1 Re_tau; k+ at its peak and at y+ = 0.05 Re_tau (theory: pi in the log layer).")
    for n, y1 in ((600, 0.05), (1200, 0.025)):
        yp = rans1d.grid(5200.0, n=n, yp_first=y1)
        r = komega.solve("channel", 5200.0, model="2006", yp=yp)
        y, U, k = r["yp"], r["U"], r["k"]
        m = (y >= 100) & (y <= 520)
        B = float(np.mean(U[m] - np.log(y[m]) / KAPPA))
        P(f"  n {n}, first y+ {y1}: B = {B:.3f}, spread over the window {float(np.ptp(U[m] - np.log(y[m]) / KAPPA)):.3f}, "
          f"k+ peak {float(k.max()):.3f} at y+ {float(y[np.argmax(k)]):.1f}, k+ at y+ 260 = "
          f"{float(np.interp(260.0, y, k)):.3f}, iterations {r['iters']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    warnings.filterwarnings("ignore")
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    override()
    step = 2
    P("SKETCH, SCREEN-GRADE. Sketch lane only: never evidence, never on the scoreboard, the README or a result.")
    P("Baumert's pi-only closure on ladder step 2 (validation/turbmom_sketch_baumert.py; note and prediction "
      "committed before the run: reports/turbmom_ops/sketches/baumert_closure.md)")
    P("")
    for ln in L.VERDICT_RULE.splitlines():
        P(ln)
    P("")
    P(f"  {RULE:10s} = scorecard path 'komega' with komega.W06 = {komega.W06}")
    P(f"             and sigma.KW06 = {SG.KW06}")
    P(f"             kappa = 1/sqrt(2 pi) = {KAPPA:.6f} (exact consequence, not an input)")
    P(f"  {L.BASE:10s} = {L.TEXTBOOK}")
    P("cell: ladder value; † + direction = that two-grid check differs by more than 2% (no value); * = stop test not met;"
      " z in band half-widths (inf = no value); ✓/✗ = passed/not.")
    P("")
    models = {RULE: L.SC.resolve("komega"), L.BASE: L.SC.resolve(L.TEXTBOOK)}
    labs = list(models)
    P(L.GRID_NOTE[step])
    P("two-grid checks (direction: what is varied):")
    for lab, _, kinds in L.CHECKS[step]:
        P(f"  - {lab}  [{', '.join(kinds)}]")
    P("")
    rows, G = L.score_step(step, models, a.jobs)
    L.table(P, rows, G, labs, None, L.bar_cells())
    L.summary(P, step, labs, RULE, G, None, L.bar_cells(), rows)

    P("")
    P("Per family (ladder grids). value = median signed drag error (Re_tau error for Couette-Poiseuille).")
    P("| Family | rows | baumert passed | baumert median z | baumert median value | baumert no value | "
      "textbook passed | textbook median z | textbook median value | textbook no value |")
    P("|---|---|---|---|---|---|---|---|---|---|")
    for name, _ in FAMILIES + (("all", ""),):
        rs = [r for r in rows if name == "all" or family(r.key) == name]
        cs = []
        for lab in labs:
            g = [G[lab][r.key] for r in rs]
            vals = [x["v"] for x in g if x["v"] is not None and np.isfinite(x["v"])]
            cs += [f"{sum(x['passed'] for x in g)}/{len(g)}", L.fz(L.med([x["z"] for x in g])),
                   f"{np.median(vals):+.1f}%" if vals else "–", str(sum(not x["has"] for x in g))]
        P(f"| {name} | {len(rs)} | " + " | ".join(cs) + " |")
    reading(P)
    P("")
    P("SKETCH, SCREEN-GRADE: none of these numbers is evidence.")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
