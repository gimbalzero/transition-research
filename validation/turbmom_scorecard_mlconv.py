"""Grid-converged mixing-layer rows on the shared scorecard (src/turbmom/scorecard.py, mode 'full_mlconv'):
each model's three mixing-layer rows at n 2401 and 4801, Richardson-extrapolated with order 1 (the pseudo-time
layer's first-order upwind convection; Result 60/61's n 1201 ... 19201 sequence halves its differences per
doubling), against the published table's rows (mode 'full': n 1201 on path 'r52', n 801 marched otherwise).
The published table (turbmom_scorecard_unified.log, turbmom_unify_r61_scorecard.log) is not changed: this log
reports what the converged rows would do to each model's row count.

    python validation/turbmom_scorecard_mlconv.py -> .log and .json alongside
"""
import json
import re
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard as SC  # noqa: E402

HERE = Path(__file__).resolve()
MODELS = ["principle", "r52", "r53", "r54", "r56", "komega", "r60", "r61", "r63"]
ONLY_MIX = dict(par=(), kkh=(), zpg=False, apg=(), sim=(), wake_march=False, walljet=False)
KEYS = [f"S:mix{r:g}" for r in SC.MIX_R]


def published_totals():
    """rows passed / scored of the published full-mode table, per model (None if not published)."""
    T = {}
    j = json.loads((ROOT / "validation" / "turbmom_scorecard_unified.json").read_text())
    for m in MODELS:
        if SC.LABEL[m] in j:
            T[m] = (j[SC.LABEL[m]]["passed"], j[SC.LABEL[m]]["scored"])
    txt = (ROOT / "validation" / "turbmom_unify_r61_scorecard.log").read_text()
    q = re.search(r"\*\*rows passed\*\* \| \| \| \*\*(\d+)/(\d+)\*\*", txt)
    T["r61"] = (int(q.group(1)), int(q.group(2)))
    return T


if __name__ == "__main__":
    t0 = time.time()
    L = []
    P = lambda s="": (print(s, flush=True), L.append(s))
    base = SC.score_many({m: m for m in MODELS}, mode="full", cfg=ONLY_MIX)
    conv = SC.score_many({m: m for m in MODELS}, mode="full_mlconv", cfg=ONLY_MIX)
    tot = published_totals()
    lo, hi = SC.ROW[KEYS[0]].lo, SC.ROW[KEYS[0]].hi
    P(f"MIXING-LAYER ROWS, grid-converged (mode full_mlconv: n {SC.MIX_CONV['mix_conv'][0]}/{SC.MIX_CONV['mix_conv'][1]},"
      f" Richardson order {SC.MIX_CONV['mix_conv_p']}) vs the published table (full: path r52 n {SC.FULL['r52_ml_n']},"
      f" marched n {SC.FULL['mix_n']}); target S {lo:g}-{hi:g}")
    P("* = a stop test not met on some grid")
    P(f"{'model':10s} {'r':>4s} {'published':>9s} {'n2401':>8s} {'n4801':>8s} {'4801/2401-1':>11s} {'Richardson':>10s}  pass pub -> conv")
    out = {}
    for m in MODELS:
        rb = base[m]["raw"]; rc = conv[m]["raw"]
        dpass = 0; rows = {}
        for r, key in zip(SC.MIX_R, KEYS):
            vb = base[m]["values"].get(key, (np.nan, ""))[0]
            qs = [rc.get(f"mixn|({r}, {n})") for n in SC.MIX_CONV["mix_conv"]]
            x = SC.richardson([q for q in qs if q])
            star = "" if x["conv"] else "*"
            pb = bool(lo <= vb <= hi); pc = bool(lo <= x["S"] <= hi); dpass += int(pc) - int(pb)
            g = [x["S_grids"].get(n, np.nan) for n in SC.MIX_CONV["mix_conv"]]
            rows[f"{r:g}"] = dict(published=vb, grids=g, spread=x["spread"], S=x["S"], conv=x["conv"], pass_pub=pb, pass_conv=pc)
            P(f"{SC.LABEL[m]:10s} {r:4g} {vb:9.4f} {g[0]:8.4f} {g[1]:8.4f} {x['spread']:+11.1e} {x['S']:10.4f}{star:1s} "
              f"{'pass' if pb else 'fail'} -> {'pass' if pc else 'fail'}")
        t = tot.get(m)
        out[m] = dict(rows=rows, delta=dpass, published_total=t, converged_total=(t[0] + dpass, t[1]) if t else None)
    P("")
    P("ROW COUNT with the converged mixing-layer rows (published full-mode table -> converged)")
    for m in MODELS:
        o = out[m]
        t = o["published_total"]
        P(f"  {SC.LABEL[m]:10s} mixing rows {o['delta']:+d}" +
          (f"   rows passed {t[0]}/{t[1]} -> {t[0] + o['delta']}/{t[1]}" if t else "   (no published full-mode total)"))
    un = SC.unconverged(conv)
    P("")
    P("UNCONVERGED SOLVES (min/max of the last iterates of S):" + ("" if un else " none"))
    for l in un:
        P("  " + l)
    print(f"wall time {time.time() - t0:.0f} s")
    HERE.with_suffix(".log").write_text("\n".join(L) + "\n")
    HERE.with_suffix(".json").write_text(json.dumps(out, indent=1, default=float))
