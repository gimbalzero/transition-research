#!/usr/bin/env python3
"""The second k-epsilon code with and without the level-0 fallback of 181ddad7, off the rows: jets, wake and the mixing
layer r = 0.6 with the ALTERED model (turbmom_b1d_ke_free_altered.json; not Launder-Sharma).  Printed: whether the
fallback acted, and the relative difference of the two spreading rates.  No spreading rate is printed."""
import hashlib
import sys
import warnings
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]
import b1d_ke_second_fallback as F  # noqa: E402

FLOWS = ("plane_jet", "round_jet", "plane_wake", "mixing_r06")


def case(flow):
    warnings.simplefilter("ignore")
    np.seterr(all="ignore")
    marked, without = F.load(), F.load(remove=True)
    a = marked.solve(flow, marked.altered())
    b = without.solve(flow, without.altered())
    return flow, bool(marked.USED), a["S"], b["S"], a["settled"], b["settled"]


def main():
    print("Second code with and without the level-0 fallback, ALTERED model, off the rows ["
          + f"src/turbmom/b1d_ke_second_shear.py sha256:{hashlib.sha256(F.SOURCE.read_bytes()).hexdigest()[:16]}]",
          flush=True)
    worst = 0.0
    with Pool(4) as pool:
        for flow, acted, a, b, sa, sb in pool.map(case, FLOWS, chunksize=1):
            d = abs(a / b - 1)
            worst = max(worst, d) if np.isfinite(d) else np.inf
            print(f"{flow:11s} fallback acted {acted} | settled with {sa}, without {sb} | relative difference {d:.1e}"
                  f" | bit for bit {a == b}", flush=True)
    print(f"largest relative difference {worst:.1e}")


if __name__ == "__main__":
    main()
