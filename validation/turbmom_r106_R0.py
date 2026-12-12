"""Result 106, configuration R0: the primary configuration as the scorecard runs it (validation/turbmom_scorecard_k.py
PRIMARY, full mode), on the audit machine, with every loop recorded (recording does not change any arithmetic).

MACHINE OR DRIFT check (R106.md): every R0 value is compared with the committed JSON value (turbmom_scorecard_k.json,
turbmom_scorecard_k_r61.json for Result 61) at a relative 1e-9.  Rows that differ are listed; the base-commit re-run
of those rows is validation/turbmom_r106_machine.py.

    python validation/turbmom_r106_R0.py [--jobs 4]   -> .log, .json   (about 1.5 h on 4 cores)
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r106_common as C  # noqa: E402
import turbmom_r106_run_common as RN  # noqa: E402


def committed():
    JK = json.loads((C.V / "turbmom_scorecard_k.json").read_text())["models"]
    JR = json.loads((C.V / "turbmom_scorecard_k_r61.json").read_text())["models"]
    return {c: (JR if c == "Result 61" else JK)[c]["values"] for c in C.COLS}


def machine_lines(vals):
    J = committed()
    L, diff = [], {}
    L.append("")
    L.append("4. R0 against the committed JSON values (relative 1e-9; MACHINE OR DRIFT procedure, R106.md)")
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
             note="primary configuration (scorecard_k PRIMARY, full mode), every loop recorded")


if __name__ == "__main__":
    main()
