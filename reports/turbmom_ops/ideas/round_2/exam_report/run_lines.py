"""usage: run_lines.py CARD   -> constant, calibration check, W1, W2, W6 by two codes and two methods.  Writes out/lines_CARD.json (percentages only)."""
import json
import sys

import numpy as np

from common import *  # noqa: F403

card = int(sys.argv[1])
out = {"card": card, "flows": {}}
name, handed, bracket = laws.CONST[card]
mine = script(card)
Re5, Ub5, _ = lm()
if name:
    c4, c16 = set_constant(card, 4000), set_constant(card, 16000)
    out["constant"] = dict(name=name, handed=handed, set_n4000=c4, set_n16000=c16)
    p = laws.params(card, **{name: c16})
    kw = {"KAPPA" if name == "kappa" else name: c16}
    if "handed" in sys.argv:                 # second reading: the constant exactly as the card hands it in
        p, kw = laws.params(card), {}
else:
    p, kw = laws.params(card), {}
ub_q = quad_ub(card, "channel", p, Re5)
out["err5186_set_quadrature_pct"] = 100 * ((Ub5 / ub_q) ** 2 - 1)
ub_s = solve("channel", Re5, mine.law("channel"), 16000)[3]        # the card's own script with its own constant
out["err5186_script_handed_pct"] = 100 * ((Ub5 / ub_s) ** 2 - 1)


def law_script(geom):
    return mine.law(geom, **kw) if kw else mine.law(geom)


for line, flow, nom, limit in LINE_FLOWS:
    rec = {"line": line, "limit_pct": 100 * limit}
    out["flows"][f"{flow} {nom}"] = rec
    Re_d, Re_b = flow_data(flow, nom)
    term = laws.HAS_PIPE_TERM[card] if flow == "pipe" else ""
    try:
        res = {}
        for n in (4000, 16000):
            r = my_at_bulk(flow, Re_b, Re_d, limit, shear_of(card, flow, p), term, n)
            res[n] = r
        r = res[16000]
        rec["state"] = band_state(limit, r)
        rec["state_n4000"] = band_state(limit, res[4000])
        if r["state"] == "inside":
            rec["error_pct"] = 100 * r["error"]
            rec["grid_change_pct"] = 100 * (r["error"] - res[4000]["error"])
            # second method at the same point: quadrature of my law
            fac = 2 if flow == "pipe" else 1
            ub_q = quad_ub(card, flow, p, r["Re"])
            # error implied by quadrature: one secant step with the bulk slope of the search
            keys = sorted(r["seen"])
            slope = (r["seen"][keys[-1]] - r["seen"][keys[0]]) / (keys[-1] - keys[0])
            Re_q = r["Re"] - (fac * r["Re"] * ub_q - Re_b) / slope
            rec["quadrature_minus_grid_pct"] = 100 * (((Re_q / Re_d) ** 2 - 1) - r["error"])
        elif r["state"] in ("low", "high"):
            fac = 2 if flow == "pipe" else 1
            ends = [float(Re_d * np.sqrt(1 + s * (limit + 0.003))) for s in (-1, 1)]
            q = [fac * e * quad_ub(card, flow, p, e) - Re_b for e in ends]
            rec["quadrature_same_side"] = bool(min(q) > 0 if r["state"] == "low" else max(q) < 0)
        # second code: the card's script law through starter.at_bulk
        s = starter.at_bulk(flow, Re_b, Re_d, limit, law_script(flow), 4000)
        rec["script"] = s["state"] if s["state"] != "inside" else f"inside, {100 * s['friction_error']:+.4f}%"
    except laws.NoSolution as e:
        rec["state"] = f"no solution: {e}"
    except Exception as e:
        rec["state"] = f"FAILED {type(e).__name__}"          # message withheld: it may carry data numbers
    print(card, flow, nom, rec, flush=True)

(HERE / "out").mkdir(exist_ok=True)
(HERE / "out" / f"lines_{card}{'_handed' if 'handed' in sys.argv else ''}.json").write_text(json.dumps(out, indent=1))
