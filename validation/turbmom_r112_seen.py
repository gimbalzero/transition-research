"""Result 112, first log: SEEN and BLIND cells of the Result 52 column, by cell key, generated mechanically from the
committed files before any R112 solver run (R112.md, judge GATE condition 8).

Seen (each with its reason):
  (a) the cells whose committed Result 52 value (turbmom_scorecard_unified.json) equals Result 61's committed value
      (turbmom_scorecard_k_r61.json) bit for bit; Result 106's R0, refined values and labels of those Result 61 cells
      are seen (R106 verdict);
  (b) every cell with an r52 entry in validation/turbmom_scorecard_mlconv.json (and its log, which also gives the
      ready-made Result 52 rescoring 43/73 -> 40/73);
  (c) the Result 52 cell named on line 3 of validation/turbmom_unify_entrain_mlgrid.log;
  (d) the starred (*) cells of the committed Result 52 column (unified log per-row table) and any † cell;
  (e) the round jet (R52.md: did not converge, 1.7% cycle);
  (f) a ratio row built from a seen S row (Result 106's conservative rule).
Blind: every other in-scope Result 52 cell with a committed value.

    python validation/turbmom_r112_seen.py   -> .log, .json
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_common as C  # noqa: E402

SC, V = C.SC, C.V
COL = "Result 52"
L = []
P = lambda s="": (print(s), L.append(s))


def main():
    seen = {}
    add = lambda k, why: seen.setdefault(k, []).append(why)
    vals = C.committed()[COL]
    cells = C.committed_cells()[COL]
    R61 = json.loads((V / "turbmom_scorecard_k_r61.json").read_text())["models"]["Result 61"]["values"]
    n_eq = 0
    for k in C.ROWKEYS:
        if k in vals and k in R61 and vals[k] == R61[k]:
            add(k, "(a) committed value equals Result 61's bit for bit (turbmom_scorecard_k_r61.json)"); n_eq += 1
    ML = json.loads((V / "turbmom_scorecard_mlconv.json").read_text())
    for r in ML["r52"]["rows"]:
        add(f"S:mix{float(r):g}", "(b) r52 entry in turbmom_scorecard_mlconv.json / .log")
    ln3 = (V / "turbmom_unify_entrain_mlgrid.log").read_text().splitlines()[2]
    m = re.match(r"r=([0-9.]+) Result 52", ln3)
    if m:
        add(f"S:mix{float(m.group(1)):g}", "(c) turbmom_unify_entrain_mlgrid.log line 3")
    for k in C.ROWKEYS:
        t = cells.get(k, "–")
        if "*" in t:
            add(k, "(d) * in the committed unified column")
        if "†" in t:
            add(k, "(d) † in the committed unified column")
    add("S:round_jet", "(e) R52.md: round jet did not converge (1.7% cycle)")
    for key, a, b in (("ratio:wake_jet", "S:plane_wake", "S:plane_jet"), ("ratio:round_plane", "S:round_jet", "S:plane_jet")):
        if a in seen or b in seen:
            add(key, f"(f) built from seen {a if a in seen else b}")
    P("Result 112: SEEN and BLIND cells of the Result 52 column (written from committed files before any R112 run)")
    P(f"launch base {C.R112_BASE}; in-scope rows {len(C.ROWKEYS)}; Result 52 cells with a committed value {len(vals)}")
    P(f"(a) cells equal to Result 61's committed value: {n_eq}")
    P(f"line 3 of turbmom_unify_entrain_mlgrid.log: {ln3.strip()}")
    P("")
    P("1. Seen cells (reasons)")
    seen_keys = [k for k in C.ROWKEYS if k in seen and k in vals]
    for k in seen_keys:
        P(f"   {k:22s} [{cells.get(k, '-')}] " + "; ".join(dict.fromkeys(seen[k])))
    stray = [k for k in seen if k not in vals]
    if stray:
        P("   (named but with no committed value, not counted: " + ", ".join(stray) + ")")
    blind = [k for k in C.ROWKEYS if k in vals and k not in seen]
    nos = [k for k in C.ROWKEYS if k not in vals]
    P("")
    P(f"2. Blind cells ({len(blind)}): " + ", ".join(blind))
    P(f"   no solver on path r52 ('–'): {', '.join(nos)}")
    P("")
    P(f"total: {len(seen_keys)} seen, {len(blind)} blind (judge's count: 34 and 34)")
    out = {COL: dict(seen={k: list(dict.fromkeys(seen[k])) for k in seen_keys}, blind=blind, no_solver=nos)}
    (V / "turbmom_r112_seen.log").write_text("\n".join(L) + "\n")
    (V / "turbmom_r112_seen.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
