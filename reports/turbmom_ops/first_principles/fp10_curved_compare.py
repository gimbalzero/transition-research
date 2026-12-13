"""fp10: score the blind table fp9_curved_table.json (committed at 69698a0) against Holloway & Tavoularis (1992),
exactly as frozen in LOOP6_FREEZE.md (0986d87). Owner sandbox, 2026-12-13. Screen-grade. Exits non-zero on FAIL.
"""
import json
import os
import re
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "data", "curved_shear_holloway_tavoularis1992")
table = json.load(open(os.path.join(HERE, "fp9_curved_table.json")))
names = ["uu/q2", "vv/q2", "ww/q2", "|uv|/q2"]


def predict(sc, d):
    rows = sorted([t for t in table if t["d"] == d], key=lambda t: t["Sc"])
    scs = np.array([t["Sc"] for t in rows])
    if sc < scs[0] or sc > scs[-1]:
        return None, True
    i = min(int(np.searchsorted(scs, sc, side="right")) - 1, len(rows) - 2)
    a, b = rows[i], rows[i + 1]
    if not (a["state"] and b["state"]):
        return None, True
    w = (sc - a["Sc"]) / (b["Sc"] - a["Sc"])
    return (1 - w) * np.array(a["ratios"]) + w * np.array(b["ratios"]), a["edge"] or b["edge"]


npass = 0
for c in "ABCDEF":
    lines = open(os.path.join(DATA, f"HOM27{c}.DAT")).read().splitlines()
    A = float(re.search(r"A\s*=\s*(-?\d+)", lines[1]).group(1))
    rows = [ln.split() for ln in lines[3:] if ln.strip() and re.match(r"\s*-?\d", ln)]
    last = np.array([[float(r[0])] + [float(x) for x in r[4:8]] for r in rows[-2:]]).mean(0)
    sc, meas, uv = last[0], np.array([last[1], last[2], last[3], abs(last[4])]), last[4]
    pred, edge = predict(sc, 0.0)
    visc, _ = predict(sc, 0.0293)
    label = f"{c} ({'stabilised' if A > 0 else 'destabilised'}, Sc {sc:+.3f}, total strain {float(rows[-1][2]):.1f})"
    if pred is None:
        print(f"{label}: FAIL (outside the table or no state)")
        continue
    err = pred / meas - 1
    okr = [abs(err[0]) <= 0.25, abs(err[1]) <= 0.25, abs(err[2]) <= 0.25,
           abs(err[3]) <= 0.25 or (meas[3] < 0.05 and abs(pred[3] - meas[3]) <= 0.02)]
    sign = np.sign(uv) == -np.sign(A)
    ok = all(okr) and sign and not edge
    npass += ok
    print(f"{label}: {'PASS' if ok else 'FAIL'}" + (" [s* at an end of the grid]" if edge else "") + ("" if sign else " [sign of uv wrong]"))
    print("     measured  " + ", ".join(f"{n} {v:.3f}" for n, v in zip(names, meas)))
    print("     predicted " + ", ".join(f"{n} {v:.3f} ({e:+.0%})" for n, v, e in zip(names, pred, err)))
    print("     (viscous sensitivity, not scored) " + ", ".join(f"{v:.3f}" for v in visc))
print(f"cases passed: {npass} of 6 (criterion: at least 5)")
print("VERDICT: " + ("PASS" if npass >= 5 else "FAIL"))
sys.exit(0 if npass >= 5 else 1)
