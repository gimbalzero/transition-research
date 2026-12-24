#!/usr/bin/env python3
"""The two k-epsilon codes on the mixing layers r = 0 and r = 0.6 with the ALTERED model (turbmom_b1d_ke_free_altered.json,
NOT Launder-Sharma): frozen cases, never solved here with the published constants.  Printed: relative differences and
whether each code settled.  A solve that didn't settle has no result: how far it came depends on rounding (r = 0: within 4e-4 of
the first code on one machine, failed from both starts on another of the same class), so that goes to stderr and no difference
is printed for it.  No spreading rate is printed and no target is read."""
import hashlib
import math
import sys
import warnings
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "validation"), str(ROOT / "src")]
from turbmom_b1d_ke_free_common import free, ke  # noqa: E402
from turbmom import b1d_ke_second_shear as second  # noqa: E402

SOURCES = ("src/turbmom/b1d_ke_second_shear.py", "src/turbmom/b1d_ke_free.py", "src/turbmom/b1d_free.py",
           "validation/turbmom_b1d_ke_free_altered.json")


def case(flow):
    np.seterr(all="ignore")
    warnings.simplefilter("ignore")
    a = second.altered()
    ke.CMU, ke.C2 = a["CMU"], a["C2"]
    first = free.two_starts(flow, "ke", lambda s: 1e-3 * abs(s))
    got = second.solve(flow, a)
    lines = [f"{flow} (altered): first code {first['status']}; second code settled {got['settled']}"]
    for mult, start in got["starts"].items():
        if "error" in start:
            print(f"{flow}: second code start x{mult:g}: FAILED {start['error']}", file=sys.stderr, flush=True)
    finest = [v for v in first["finer_grids"][0]["values"] if v is not None]
    d, df = got["S"] / first["value"] - 1, got["S"] / finest[-1] - 1
    agrees = math.isfinite(d) and abs(d) <= 1e-3 and got["settled"]
    text = f"  second/first - 1: {d:+.1e} (accepted grid), {df:+.1e} (finest grid); agrees {agrees}"
    if got["settled"]:
        lines.append(text)
    else:
        print(flow + text, file=sys.stderr, flush=True)
        lines.append("  the second code did not settle: no difference printed; agrees False")
    return lines


def main():
    a = second.altered()
    print(f"Mixing layers r = 0 and 0.6, ALTERED model (CMU {a['CMU']}, C2 {a['C2']}; not Launder-Sharma) ["
          + "; ".join(f"{f} sha256:{hashlib.sha256((ROOT / f).read_bytes()).hexdigest()[:16]}" for f in SOURCES) + "]",
          flush=True)
    with Pool(2) as pool:
        for lines in pool.map(case, ("mixing_r0", "mixing_r06"), chunksize=1):
            print("\n".join(lines), flush=True)


if __name__ == "__main__":
    main()
