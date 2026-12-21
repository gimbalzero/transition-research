"""Result 118 counts (R118 §4, Amendment 1): per column, headline never-seen passes / rows, per data set, blind rows,
then interpolation and calibration rows apart.  Reads the five R118 JSON companions (committed with their logs).
In-house interim reading, not of the solver of record; no ranking across columns (each column's rows differ).
    python validation/turbmom_r118_summary.py > validation/turbmom_r118_summary.log
"""
import json
from pathlib import Path

V = Path(__file__).resolve().parent
NAME = {"c1": "principle-c1", "kw": "k-w 2006", "sa": "S-A"}
SETS = ("sillero", "eitelamor", "hrtf", "nagib", "superpipe", "rkein", "cheng", "cpqs", "round_wake")
BLIND = {"c1": {"sillero"}, "kw": {"sillero", "cheng"}, "sa": {"sillero"}}

rows = []
for s in ("zpg", "pipe", "apg", "cp", "wake"):
    rows += json.loads((V / f"turbmom_r118_{s}.json").read_text())


def frac(rs):
    return f"{sum(r['ok'] for r in rs)}/{len(rs)}"


print("R118 summary (in-house interim reading; not the solver of record; no 2-D/3-D; no ranking across columns).")
for c in ("c1", "kw", "sa"):
    R = [r for r in rows if r["col"] == c]
    hd = [r for r in R if r["cls"] == "Hd" and r["calib"] == "ns"]
    print(f"\n{NAME[c]}: headline never-seen {frac(hd)}; blind rows {frac([r for r in hd if r['set'] in BLIND[c]])}")
    print("  data set     headline ns | interpolation | calibration (cal / cal-u) | data set passed")
    for s in SETS:
        h = [r for r in hd if r["set"] == s]
        i = [r for r in R if r["set"] == s and r["cls"] == "Int"]
        k = [r for r in R if r["set"] == s and r["calib"] != "ns" and r["cls"] != "Int"]
        if not (h or i or k):
            print(f"  {s:12s} no path")
            continue
        whole = ("yes" if h and all(r["ok"] for r in h) else "no") if h else "-"
        print(f"  {s:12s} {frac(h) if h else '-':>11s} | {frac(i) if i else '-':>13s} | {frac(k) if k else '-':>25s} | {whole}")
    dsets = [s for s in SETS if any(r["set"] == s for r in hd)]
    print(f"  data sets with every headline row passed: {sum(all(r['ok'] for r in hd if r['set'] == s) for s in dsets)}/{len(dsets)}")
    print("  failure reasons (headline): " + ", ".join(
        f"{k} {sum(r['status'] == k for r in hd)}" for k in sorted({r['status'] for r in hd})))
