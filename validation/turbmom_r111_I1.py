"""Result 111, configuration I1: as I0 with R1 caps (bl.march picard 400); this is R106's Rn configuration.

Stop rule 2 (R111.md): every I1 value is compared with validation/turbmom_r106_Rn.json at relative 1e-9.

    python validation/turbmom_r111_I1.py [--jobs 4]   -> .log, .json
"""
import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r106_common as C  # noqa: E402
import turbmom_r111_common as Q  # noqa: E402
import turbmom_r106_run_common as RN  # noqa: E402


def stop2(cfg, out):
    Rn = C.load("Rn")["values"][Q.R61]
    vals = RN.values(out)[Q.R61]
    L, bad = ["", "4. Stop rule 2: I1 against validation/turbmom_r106_Rn.json (relative 1e-9)"], []
    for k in Q.R61_KEYS:
        a, b = vals[k][0], Rn[k][0]
        same = (math.isnan(a) and math.isnan(b)) or abs(a - b) <= 1e-9 * max(abs(a), abs(b))
        if not same:
            bad.append(k)
            L.append(f"   DIFFER {k}: I1 {a!r} Rn {b!r}")
    L.append(f"   {len(Q.R61_KEYS) - len(bad)}/{len(Q.R61_KEYS)} cells within 1e-9"
             + ("" if not bad else " -> MACHINE OR DRIFT procedure (R106)"))
    return L, bad


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--jobs", type=int, default=4); a = ap.parse_args()
    cfg, mult, out = Q.run_cfg("I1", lambda c, k, x: c == Q.R61, processes=a.jobs)
    L, bad = stop2(cfg, out)
    Q.write("I1", cfg, mult, out, "Result 61 ZPG/APG, interpolated delta99 in the edge cap, primary grid, caps as R1",
            extra_lines=L, extra_json=dict(stop2_differ=bad))
