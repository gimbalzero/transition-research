"""Loader for convdiv_lower.npz (Laval & Marquillie converging-diverging channel DNS, Re 12600; see README).
load() -> dict of float64 arrays of shape (768, 193): [streamwise column, wall-normal grid index], lower wall at
index 0. stations() -> the source's wall table statistics_streamwise.dat as a dict of 1-D arrays."""
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
NU = 1.0 / 12600.0


def load():
    with np.load(HERE / "convdiv_lower.npz") as z:
        return {k: z[k].astype(float) for k in z.files}


def stations():
    rows = [l.split() for l in (HERE / "statistics_streamwise.dat").read_text().splitlines()
            if l.strip() and l.lstrip()[0] in "0123456789-+."]
    a = np.array(rows, dtype=float)
    return dict(zip(["x", "y0", "Utau0", "Utau1", "Cp0", "Cp1", "Cf0", "Cf1"], a.T))
