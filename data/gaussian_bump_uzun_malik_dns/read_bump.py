"""Loader for data/gaussian_bump_uzun_malik_dns (see README). load() -> dict of float64 arrays (991, 340)
[x index, wall-normal index from the bump surface]; wall(name) -> (x/L, value) from SpeedBump-ReL-2M-{Cf,Cp}.dat."""
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
RE_L = 2.0e6


def load():
    with np.load(HERE / "bump2M_subset.npz") as z:
        return {k: z[k].astype(float) for k in z.files}


def wall(name="Cf"):
    rows = [l.split() for l in (HERE / f"SpeedBump-ReL-2M-{name}.dat").read_text().splitlines()
            if l.strip() and l.strip()[0] in "-0123456789."]
    a = np.array([r[:2] for r in rows], dtype=float)
    return a[:, 0], a[:, 1]
