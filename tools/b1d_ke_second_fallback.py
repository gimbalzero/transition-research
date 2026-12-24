#!/usr/bin/env python3
"""Did the second code's level-0 fallback (added by the first code's author, in the code at 181ddad7) act on a row that
was compared?  A value-free replay of the comparison's solves: the same source with one marker on the fallback's line.

    python tools/b1d_ke_second_fallback.py --sealed SEALED                    # trial: the off-row mixing layer r = 0.3
    python tools/b1d_ke_second_fallback.py --sealed SEALED --run-rows         # the four compared rows

SEALED is the folder of tools/b1d_ke_second_compare.py.  With --run-rows frozen cases are solved with the published
constants again: only with the permission of a launch naming this checkout, its commit, "ke" and SEALED, and only when
the coordinator and the judge want it.  Printed per row: whether the fallback acted, and whether the replay gave the
sealed number bit for bit (on the same machine it should).  No value, difference or status; nothing is written."""
from __future__ import annotations

import argparse
import json
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]
import b1d_ke_rows as T  # noqa: E402
import b1d_ke_second_compare as C  # noqa: E402

SOURCE = ROOT / "src/turbmom/b1d_ke_second_shear.py"
ACTS = "                    half = was\n                    break\n"            # the fallback's two lines
GOES = """                if it > 0 and moved < 0.02:
                    half = was
                    break
"""


def load(remove=False):
    """the second code with USED counting each time the fallback acts, or (remove) without the fallback."""
    text = SOURCE.read_text(encoding="utf-8")
    old, new = (GOES, "") if remove else (ACTS, "                    USED.append(1)\n" + ACTS)
    if text.count(old) != 1:
        raise SystemExit("refused: the fallback is not in this source as expected")
    module = types.ModuleType("turbmom.b1d_ke_second_shear_" + ("without" if remove else "marked"))
    module.__file__, module.USED = str(SOURCE), []
    exec(compile(text.replace(old, new), str(SOURCE), "exec"), module.__dict__)
    return module


def replay(flow, module):
    """(acted, the value or None); nothing reaches the screen."""
    import numpy as np
    del module.USED[:]
    try:
        with C.silent(), np.errstate(all="ignore"):
            value = float(module.solve(flow, dict(module.PUBLISHED))["S"])
    except Exception:                                      # its message may hold numbers
        value = None
    return bool(module.USED), value


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sealed", required=True)
    ap.add_argument("--run-rows", action="store_true")
    args = ap.parse_args(argv)
    rows = T.free_rows(args.run_rows)
    if args.run_rows:
        args.out = args.sealed
        T.R.require_permission(args, [T.MODEL], list(rows), rows)
        T.R.committed(ROOT, "src/turbmom/b1d_ke_second_shear.py")
    module = load()
    module.SEALED = args.run_rows
    clean = True
    for rid in rows:
        flow = "mixing_r03" if rid.startswith("trial.") else rid.split(".")[-1]
        path = Path(args.sealed) / f"second_{flow}.json"
        if not path.exists():
            print(f"{rid}: no sealed file")
            clean = False
            continue
        kept = json.loads(path.read_text(encoding="utf-8"))
        if not kept["verdict"]["compared"]:
            print(f"{rid}: was not compared")
            continue
        acted, value = replay(flow, module)
        same = value is not None and value == kept["value"]
        clean &= same and not acted
        print(f"{rid}: fallback acted: {'yes' if acted else 'no'} | same number as sealed, bit for bit: "
              f"{'yes' if same else 'no'}", flush=True)
    return 0 if clean else 1


if __name__ == "__main__":
    sys.exit(main())
