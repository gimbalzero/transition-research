"""The standard held-out set as a module (src/turbmom/heldout.py) run on scorecard model 'r61', checked against
Result 61's own numbers (validation/turbmom_unify_r61.json): every held-out S, profile number, mixing-layer r_m
and pass flag must agree (verify_logs' tolerance: relative 1e-2 or absolute 1e-3 for values below 0.1).

    python validation/turbmom_heldout_r61.py -> .log and .json alongside (about 25 min on 4 cores, bound by the
    round-jet g2 solve; UNIFY_FRESH=1 is implied by verify_logs; TURBMOM_ROW_CACHE=1 reuses unchanged solves)
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import heldout  # noqa: E402

HERE = Path(__file__).resolve()


def close(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        return bool(a) == bool(b)
    return abs(a - b) <= max(1e-3 * min(1.0, 10 * max(abs(a), abs(b))), 1e-2 * max(abs(a), abs(b))) + 1e-12


def flat(x, pre=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, f"{pre}.{k}" if pre else str(k))
    elif isinstance(x, (list, tuple)):
        for i, v in enumerate(x):
            yield from flat(v, f"{pre}[{i}]")
    else:
        yield pre, x


if __name__ == "__main__":
    t0 = time.time()
    out = heldout.run("r61")
    L = list(out["lines"])
    ref = json.loads((ROOT / "validation" / "turbmom_unify_r61.json").read_text())
    # the numbers Result 61 published for the held-out set
    pairs = []
    for lab in ("round jet", "plane wake", "round wake"):
        pairs.append((f"S[{lab}]", out["S"][lab], ref["S"][lab]))
        for k, v in flat(out["prof"][lab]):
            pairs.append((f"prof[{lab}].{k}", v, dict(flat(ref["prof"][lab]))[k]))
    for k, v in out["ml"].items():
        for f in ("S", "rm", "dm_D", "dw_dm"):
            pairs.append((f"ml[{k}].{f}", v[f], ref["ml"][k][f]))
    for k, v in out["flags"].items():
        pairs.append((f"flag {k}", v, ref["held_out"][k]))
    bad = [(k, a, b) for k, a, b in pairs if not close(a, b)]
    L += ["", f"REPRODUCTION of turbmom_unify_r61.json (Result 61): {len(pairs) - len(bad)}/{len(pairs)} held-out numbers"
          f" and flags agree (relative 1e-2, or absolute 1e-3 below 0.1)"]
    for k, a, b in bad:
        L.append(f"  DIFFERS {k}: heldout {a}, Result 61 {b}")
    print("\n".join(L), flush=True)
    print(f"wall time {time.time() - t0:.0f} s; solves {out['timing']}")
    HERE.with_suffix(".log").write_text("\n".join(L) + "\n")
    HERE.with_suffix(".json").write_text(json.dumps(dict(flags=out["flags"], S=out["S"], prof=out["prof"], ml=out["ml"],
                                                         sym=out["sym"], richardson={str(k): v for k, v in out["richardson"].items()},
                                                         compared=len(pairs), differ=[list(b) for b in bad]),
                                                    indent=1, default=float))
