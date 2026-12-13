"""Loader for caseC_field.npz (Coleman, Rumsey & Spalart 2018, Case C; see README).
load() -> dict of float64 arrays of shape (985, 205) [x index, y index]; units U_inf, Y; nu = 1/80000."""
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
NU = 1.0 / 80000.0


def load():
    with np.load(HERE / "caseC_field.npz") as z:
        return {k: z[k].astype(float) for k in z.files}
