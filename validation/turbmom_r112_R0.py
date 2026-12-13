"""Result 112, configuration R0: Result 106's primary configuration (scorecard_k PRIMARY, full mode) for the Result 52
column (model r52), on the audit machine, with every loop recorded (recording does not change any arithmetic).
Copy of validation/turbmom_r106_R0.py with the R112 harness modules and the committed-value adapter.

Bit-identity check (R112.md conditions 3 and 9; MACHINE OR DRIFT, R106.md): every R0 value is compared with Result
52's committed value in validation/turbmom_scorecard_unified.json at a relative 1e-9 (that log ran FULL; PRIMARY's
extra keys do not reach path r52, condition 3), and reported per solver for the wall rows (rans1d.solve with
unify.closure_parallel; KKH fixed wall: brentq + sigma.parallel).  Rows that differ are listed; their base-commit
re-run is validation/turbmom_r112_machine.py.

    python validation/turbmom_r112_R0.py [--jobs 4]   -> .log, .json
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_common as C  # noqa: E402
import turbmom_r112_run_common as RN  # noqa: E402


def machine_lines(vals):
    J = C.committed()
    L, diff = [], {}
    L.append("")
    L.append("4. R0 against the committed JSON values (turbmom_scorecard_unified.json; relative 1e-9; MACHINE OR DRIFT procedure, R106.md)")
    for col in C.COLS:
        bad, n = [], 0
        for k in C.ROWKEYS:
            if k not in vals[col]:
                continue
            a = vals[col][k][0]
            b = J[col].get(k)
            if b is None:
                bad.append((k, a, None)); continue
            n += 1
            same = (np.isnan(a) and np.isnan(b)) or abs(a - b) <= 1e-9 * max(abs(a), abs(b))
            if not same:
                bad.append((k, a, b))
        diff[col] = [k for k, _, _ in bad]
        L.append(f"   {col}: {n - len([x for x in bad if x[2] is not None])}/{n} rows within 1e-9"
                 + ("" if not bad else "; differ: " + "; ".join(f"{k} R0 {a!r} committed {b!r}" for k, a, b in bad)))
    groups = (("wall rows, rans1d.solve + unify.closure_parallel", lambda k: k.startswith("par:")),
              ("KKH fixed wall, brentq + sigma.parallel (principle)", lambda k: k.startswith("kkh:")))
    for lab, sel in groups:
        ks = [k for k in C.ROWKEYS if sel(k) and k in vals["Result 52"]]
        nd = [k for k in ks if k in diff["Result 52"]]
        L.append(f"   per solver: {lab}: {len(ks) - len(nd)}/{len(ks)} within 1e-9")
    return L, diff


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    cfg, mult = C.config("R0")
    jobs, alias = RN.plan("R0", cfg)
    out, _ = RN.run("R0", jobs, alias, cfg, mult, processes=a.jobs)
    vals = RN.values(out)
    lines, diff = machine_lines(vals)
    RN.write("R0", cfg, mult, out, extra_lines=lines, extra_json=dict(machine_diff=diff),
             note="primary configuration (scorecard_k PRIMARY, full mode), every loop recorded, Result 52 column")


if __name__ == "__main__":
    main()
