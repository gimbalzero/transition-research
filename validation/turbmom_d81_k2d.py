"""D81 K2d decision (reports/turbmom_derivations.md, D81 §10.6): Couette time-step refinement, per seed.

Written and committed before any K2d job is run. Reads the K2c job files data/d81_k2c/ (couette_D81_R2_a, _a_h, _b)
and the K2d job files data/d81_k2d/ (couette_D81_R2_a_q, _b_h, _b_q), all written by the unchanged K2c job code.
Prints "PENDING" for missing jobs and draws no verdict until all six are present.

Quantity x: e, the composite Couette C_f error in per cent (walls' mean frame), averaged over the window as in K2c.
Band [-3, +3] %. For each seed s in {a, b} (they may settle in different roll states; m peak is reported):
    x1, x2, x4 = x at dt0, dt0/2, dt0/4;  d1 = x1 - x2;  d2 = x2 - x4
    r = d1 / d2 (observed ratio; 2 for a first-order error);  x*_s = x4;
    E_s = |d2| max(1, 1 / (r - 1)) (Richardson estimate of the dt0/4 error with the observed ratio, never below |d2|);
    U_s = 2 SE(x4) + E_s
  S1. any of the seed's three jobs bad (K2c bad-job tests, §10.3) -> the seed is NO VERDICT;
  S1a. the z-spectrum peak m differs among the seed's three jobs (the roll state changed with dt, so d1 and d2 would
       mix a state difference with the time error) -> the seed is NO VERDICT (STATE CHANGE);
  S1b. d2 = 0 or r <= 1.2 (time convergence not shown) -> the seed is NO VERDICT;
  S2. x*_s inside the band by more than U_s -> seed PASS; outside by more than U_s -> seed FAIL (with its side);
      otherwise -> seed NO VERDICT (band edge).
Row (Couette): both seeds PASS -> PASS (worded "two roll states" only if the seeds' m peaks differ, else "one roll
state reached from two seeds"); both FAIL on the same side -> FAIL (D81 KILLED); one PASS and one FAIL ->
NO VERDICT, reported as SPLIT (the outcome depends on the roll state); otherwise NO VERDICT.
Readings, no criterion: m peak, a_v, the ratio d1/d2 (2 for a first-order error), the seed spread at each dt.
Grid: carried from K2c at dt0 (grid test +0.030 against tol 0.467), not repeated (stated limit).
Reading job (no criterion): couette_C1_R1_a_q, QCR at R1, dt0/4, beside K2c's couette_C1_R1_a (dt0).
Amended 2026-12-18 after judge report rev12 (UNSOUND narrowly): S1a and the PASS wording added; backend recorded.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
ROOT = HERE.parents[1]
DIRS = {"k2c": ROOT / "data" / "d81_k2c", "k2d": ROOT / "data" / "d81_k2d"}
BAND = (-3.0, 3.0)
SEEDS = {"a": (("k2c", "couette_D81_R2_a"), ("k2c", "couette_D81_R2_a_h"), ("k2d", "couette_D81_R2_a_q")),
         "b": (("k2c", "couette_D81_R2_b"), ("k2d", "couette_D81_R2_b_h"), ("k2d", "couette_D81_R2_b_q"))}


def load(where, name):
    p = DIRS[where] / f"{name}.npz"
    if not p.exists():
        return None
    with np.load(p) as d:
        r = json.loads(str(d["result"]))
        if "Espec" in d.files:
            n = max(int(d["Espec_n"][0]), 1)
            E = d["Espec"] / n
            r["m_peak"] = int(np.argmax(E[1:]) + 1) if E[1:].max() > 0 else 0
    return r


def out_by(x, band=BAND):
    """Positive distance outside the band (negative inside), and the side."""
    lo, hi = band
    if x < lo:
        return lo - x, "below"
    if x > hi:
        return x - hi, "above"
    return -min(x - lo, hi - x), "inside"


def seed_outcome(J):
    """J: three result dicts at dt0, dt0/2, dt0/4. Returns (outcome, side, detail)."""
    bad = [j.get("bad") for j in J if j.get("bad")]
    if bad:
        return "NO VERDICT", None, f"bad job(s): {bad}"
    ms = [j.get("m_peak") for j in J]
    if len(set(ms)) > 1:
        return "NO VERDICT", None, f"STATE CHANGE: m peak {ms} differs among the seed's time steps"
    x1, x2, x4 = (j["x"] for j in J)
    d1, d2 = x1 - x2, x2 - x4
    if d2 == 0 or d1 / d2 <= 1.2:
        return "NO VERDICT", None, f"time convergence not shown: d1 {d1:+.4f}, d2 {d2:+.4f}"
    r = d1 / d2
    E = abs(d2) * max(1.0, 1.0 / (r - 1.0))
    U = 2.0 * J[2]["se"] + E
    o, side = out_by(x4)
    det = f"x* {x4:+.4f}, d1 {d1:+.4f}, d2 {d2:+.4f}, r {r:.3f}, E {E:.4f}, U {U:.4f}, distance {o:+.4f} ({side})"
    if side == "inside" and -o > U:
        return "PASS", side, det
    if side != "inside" and o > U:
        return "FAIL", side, det
    return "NO VERDICT", side, det + " (band edge)"


def row_outcome(S):
    """S: {seed: (outcome, side, detail)}."""
    oa, ob = S["a"], S["b"]
    if oa[0] == "PASS" and ob[0] == "PASS":
        return "PASS"
    if oa[0] == "FAIL" and ob[0] == "FAIL" and oa[1] == ob[1]:
        return "FAIL"
    if {oa[0], ob[0]} == {"PASS", "FAIL"}:
        return "NO VERDICT (SPLIT: the outcome depends on the roll state)"
    return "NO VERDICT"


def pass_text(J):
    ma, mb = J["a"][2].get("m_peak"), J["b"][2].get("m_peak")
    states = f"two roll states (m {ma} and {mb})" if ma != mb else f"one roll state (m {ma}) reached from two seeds"
    return f"K2d Couette PASS: D81 within +-3 % in 2D-3C for {states}; screen-grade"


def main():
    print("D81 K2d decision (validation/turbmom_d81_k2d.py; frozen in D81 §10.6)")
    print("| seed | dt | job | x | SE | a_v | t end | m peak | bad |")
    print("|---|---|---|---|---|---|---|---|---|")
    J, missing = {}, []
    for s, specs in SEEDS.items():
        J[s] = []
        for (where, name), dt in zip(specs, ("dt0", "dt0/2", "dt0/4")):
            r = load(where, name)
            J[s].append(r)
            if r is None:
                missing.append(name)
                print(f"| {s} | {dt} | {name} | PENDING |||||| ")
                continue
            g = lambda k, f: (f.format(r[k]) if isinstance(r.get(k), (int, float)) else "")  # noqa: E731
            print(f"| {s} | {dt} | {name} | {g('x', '{:+.4f}')} | {g('se', '{:.4f}')} | {g('av', '{:.4f}')} | "
                  f"{g('Tend', '{:.0f}')} | {r.get('m_peak', '')} | {r.get('bad', '')} |")
    if missing:
        print(f"PENDING: {len(missing)} job(s) missing: {', '.join(missing)}")
        return 0
    S = {s: seed_outcome(J[s]) for s in SEEDS}
    for s in SEEDS:
        print(f"Seed {s}: {S[s][0]}: {S[s][2]}")
        x = [j["x"] for j in J[s]]
        d1, d2 = x[0] - x[1], x[1] - x[2]
        print(f"   reading: d1/d2 {d1 / d2 if d2 else float('inf'):+.3f} (2 for a first-order error); "
              f"m peak {[j.get('m_peak') for j in J[s]]}; a_v {[round(j['av'], 4) for j in J[s]]}")
    for i, dt in enumerate(("dt0", "dt0/2", "dt0/4")):
        print(f"   reading: seed spread at {dt}: {J['b'][i]['x'] - J['a'][i]['x']:+.4f}")
    for s in SEEDS:
        print(f"   reading: backend per job {[j.get('backend', 'unrecorded') for j in J[s]]}")
    c1 = [load("k2c", "couette_C1_R1_a"), load("k2d", "couette_C1_R1_a_q")]
    print("   reading C1 (QCR, fitted reference, R1): x at dt0, dt0/4: "
          f"{[None if c is None else c.get('x') for c in c1]}")
    v = row_outcome(S)
    print(f"Row couette: {v}")
    print("VERDICT: " + {"PASS": pass_text(J), "FAIL": "KILL (D81 outside the Couette band for both seeds)"}.get(v, v))
    print("Claims limited as in D81 §10.1-§10.6: 2D-3C only; Couette only; grid from K2c at dt0; host constants chosen "
          "(fact 64); no stability, uniqueness, 3D or law claim.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
