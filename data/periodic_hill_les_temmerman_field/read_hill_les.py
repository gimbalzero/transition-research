"""Loader for hill_les_field.npz (Temmerman/Leschziner periodic-hill LES, Re_h 10595; see README).
load() -> dict of float64 arrays of shape (128, 196) [j wall-normal from the lower wall, i streamwise]."""
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent


def load():
    with np.load(HERE / "hill_les_field.npz") as z:
        return {k: z[k].astype(float) for k in z.files}
