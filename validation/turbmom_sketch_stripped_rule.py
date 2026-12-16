"""SKETCH, SCREEN-GRADE (sketch lane; never evidence, never on the scoreboard): the stripped rule on ladder step 2.

    python validation/turbmom_sketch_stripped_rule.py            # step 2 -> turbmom_sketch_stripped_rule.log
    python validation/turbmom_sketch_stripped_rule.py --step 3   # stdout only (run only if step 2 BEATS)

Note and written prediction, committed before this script ran: reports/turbmom_ops/sketches/stripped_rule.md.

The stripped rule is the Principle's form with every fitted number removed:
    l = kappa D min(d_w, H(b-, b+)),  D = 1 - exp(-d_w+ / A)   (p = 0, q = 0, c = 1, damping exponent s = 0)
with kappa = 0.41 and A = 26 taken from the textbook baseline's registry (constants/baseline_textbook.json) as the two
measured wall inputs.  It is run through the ladder's own functions (validation/turbmom_ladder.py: rows, grids,
two-grid checks, grading, frozen VERDICT_RULE), imported, not copied; the ladder file is not modified.  The fitted
Principle's step-2 numbers are read from the committed ladder log, for scale only.
"""
import argparse
import re
import sys
import warnings
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
import turbmom_ladder as L  # noqa: E402

RULE = "stripped"
SPEC = dict(path="sigma", closure="principle",
            const=dict(kappa=0.41, A=26.0, p=0.0, q=0.0, c=1.0, damp_s=0.0))
FAMILIES = (("channel", "par:channel"), ("pipe", "par:pipe"), ("open channel", "par:open_channel"),
            ("plane Couette", "par:couette"), ("Couette-Poiseuille", "kkh:"))


def family(key):
    for name, pre in FAMILIES:
        if key.startswith(pre):
            return name
    return "other"


def principle_from_log(rows):
    """{row label: (value %, z, passed)} of the 'principle (ladder)' column in the committed step-2 ladder table."""
    txt = (HERE.parent / "turbmom_ladder.log").read_text()
    sec = txt.split("## Step 2:")[1].split("## Step 3:")[0]
    out = {}
    for ln in sec.splitlines():
        if not ln.startswith("| ") or ln.startswith("| Row") or ln.startswith("| Rule"):
            continue
        c = [x.strip() for x in ln.strip("|").split("|")]
        if len(c) < 4:
            continue
        m = re.match(r"([+-]?[\d.]+)%(\S*) z (\S+) (✓|✗)", c[3])
        if m:
            out[c[0]] = (float(m.group(1)), float(m.group(3)), m.group(4) == "✓", m.group(2))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--step", type=int, default=2, choices=(2, 3, 4))
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    warnings.filterwarnings("ignore")
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    L.CANDIDATES[RULE] = SPEC
    step = a.step
    P(f"SKETCH, SCREEN-GRADE. Sketch lane only: never evidence, never on the scoreboard, the README or a result.")
    P(f"Stripped rule on ladder step {step} (validation/turbmom_sketch_stripped_rule.py; note and prediction committed "
      "before the run: reports/turbmom_ops/sketches/stripped_rule.md)")
    P("")
    for ln in L.VERDICT_RULE.splitlines():
        P(ln)
    P("")
    P(f"  {RULE:10s} = {SPEC}")
    P("             l = kappa D min(d_w, H(b-, b+)), D = 1 - exp(-d_w+/A); p = q = 0, c = 1, s = 0; kappa 0.41, A 26 from")
    P("             constants/baseline_textbook.json (registered fitted there; taken here as the measured wall inputs)")
    P(f"  {L.BASE:10s} = {L.TEXTBOOK}")
    P("cell: ladder value; † + direction = that two-grid check differs by more than 2% (no value); * = stop test not met;"
      " z in band half-widths (inf = no value); ✓/✗ = passed/not.")
    P("")
    models = {RULE: L.resolve(RULE), L.BASE: L.SC.resolve(L.TEXTBOOK)}
    labs = list(models)
    P(L.GRID_NOTE[step])
    P("two-grid checks (direction: what is varied):")
    for lab, _, kinds in L.CHECKS[step]:
        P(f"  - {lab}  [{', '.join(kinds)}]")
    P("")
    rows, G = L.score_step(step, models, a.jobs)
    L.table(P, rows, G, labs, None, L.bar_cells())
    L.summary(P, step, labs, RULE, G, None, L.bar_cells(), rows)

    if step == 2:
        PR = principle_from_log(rows)
        P("")
        P("Per family (ladder grids). Principle = the fitted Principle's ladder column of the committed "
          "validation/turbmom_ladder.log (6 fitted constants; scale only). value = median signed drag error "
          "(Re_tau error for Couette-Poiseuille).")
        P("| Family | rows | stripped passed | stripped median z | stripped median value | stripped no value | "
          "textbook passed | textbook median z | textbook median value | textbook no value | Principle passed | "
          "Principle median z | Principle median value |")
        P("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for name, _ in FAMILIES + (("all", ""),):
            rs = [r for r in rows if name == "all" or family(r.key) == name]
            cs = []
            for lab in labs:
                g = [G[lab][r.key] for r in rs]
                vals = [x["v"] for x in g if x["v"] is not None and np.isfinite(x["v"])]
                cs += [f"{sum(x['passed'] for x in g)}/{len(g)}", L.fz(L.med([x["z"] for x in g])),
                       f"{np.median(vals):+.1f}%" if vals else "–", str(sum(not x["has"] for x in g))]
            pr = [PR.get(f"{r.flow}, {r.case}") for r in rs]
            pr = [x for x in pr if x is not None]
            cs += [f"{sum(x[2] for x in pr)}/{len(pr)}", L.fz(L.med([x[1] for x in pr])),
                   f"{np.median([x[0] for x in pr]):+.1f}%" if pr else "–"]
            P(f"| {name} | {len(rs)} | " + " | ".join(cs) + " |")
        P("")
        P("Convergence: a row has a value only when every two-grid check of the row agrees within 2% (rows with no "
          "value are counted per family above).")
        P("SKETCH, SCREEN-GRADE: none of these numbers is evidence.")
    if a.step == 2:
        HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
