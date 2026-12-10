"""Derivation D25 (reports/turbmom_derivations.md): can the high-Reynolds boundary layer tell the equal-length pair
(0.707T, 0.707T) of D24 from the duct-style pair (fT, 2fT) of D7?  Result 95 solver and targets, to-wall treatment,
grid A (n 320, step 0.02; Result 95 showed grids agree to 0.09%).  Post hoc scan of f, no value adopted."""
import sys
from multiprocessing import Pool
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "validation"))
import numpy as np
import turbmom_r95_common as M


def job(f):
    return f, M.march(f, None, 320, 0.02, M.YMAX)


if __name__ == "__main__":
    fs = [0.5, 0.55, 0.6]
    with Pool(3) as pool:
        out = dict(pool.map(job, fs))
    rts = np.array(M.STATIONS, float); cf_t, H_t, _ = M.targets()
    print("pair (fT, 2fT): error % against the oil-film C_f fit and the measured-profile H relation")
    print("   Re_theta      " + " ".join(f"{int(r):7d}" for r in rts))
    for f in fs:
        a = M.at(out[f], rts)
        print(f"   f {f:.2f}  C_f  " + " ".join(f"{v:+7.2f}" for v in 100 * (a["cf"] / cf_t - 1)))
        print(f"   f {f:.2f}  H    " + " ".join(f"{v:+7.2f}" for v in 100 * (a["H"] / H_t - 1)))
