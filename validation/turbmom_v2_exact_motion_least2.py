"""Exploration, screen-grade, paper only: route 1, form 1b, second run.  The same map as turbmom_v2_exact_motion_least.py, written without the inverse of a nearly singular matrix.
Page with the test, pushed before the full run: reports/turbmom_ops/pieces/exact_motion/page.md (test 2b again)."""
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_exact_motion_box as X  # noqa: E402

H, I2, SEEN = X.H, np.eye(2), {}


def least(R, S):
    """M >= 0 with M S M = S_c, the allowed survivors; M <= 1.  Where nothing is above one, M = 1"""
    a, b = X.roots(R)
    w, v = np.linalg.eigh(b @ S @ b)
    w, c = np.maximum(w, 0), a @ v
    allowed = (c * np.minimum(1, w)[..., None, :]) @ H(c)
    det = np.maximum(np.linalg.det(R).real, 1e-300)
    ds, dc = (np.maximum(x.prod(-1) * det, 1e-300) for x in (w, np.minimum(1, w)))
    adj = np.stack([S[..., 1, 1], -S[..., 0, 1], -S[..., 1, 0], S[..., 0, 0]], -1).reshape(S.shape)
    Z = adj / np.sqrt(ds)[..., None, None] + allowed / np.sqrt(dc)[..., None, None]
    dz = 2 + np.einsum("...ab,...ba->...", S, allowed).real / np.sqrt(ds * dc)
    M = np.where((w[..., -1] > 1)[..., None, None], ((dc / ds) ** 0.25 / np.sqrt(dz))[..., None, None] * Z, I2)
    size = np.sqrt((abs(M) ** 2).sum((-1, -2)) / 2 + np.sqrt(np.maximum((abs(M) ** 2).sum((-1, -2)) ** 2 / 4 - abs(np.linalg.det(M)) ** 2, 0)))
    SEEN["M"] = max(SEEN.get("M", 0), size.max())
    return M / np.maximum(size, 1)[..., None, None], w.max()


def integral(T, ds):
    I = ds * (T.sum(0) - T[0] / 2 - T[-1] / 2)
    x = X.V.parts(I)
    SEEN["E"] = max(SEEN.get("E", 0), abs(np.einsum("naa->", x).sum()) / np.sqrt((abs(I) ** 2).sum((1, 2, 3))).sum())
    return x


def run(job):
    warnings.simplefilter("ignore")
    SEEN.clear()
    X.hold, X.integral = least, integral
    try:
        out = X.run(job)
    except np.linalg.LinAlgError:
        out = -np.inf, np.nan, [np.nan], 0
    return (*out, SEEN.get("M", 0), SEEN["E"])


if __name__ == "__main__":
    jobs = X.jobs()
    with ProcessPoolExecutor(4) as ex:
        out = dict(zip(jobs, ex.map(run, jobs)))
    X.report(out)
    for c in X.CASES:
        a, b = (out[(*c[:3], ds, c[3], True)] for ds in X.STEPS)
        print("%-14s %3g/%-2g to %d: energy error of the exchange %.0e %.0e, against the three-swirl correlation %.0e %.0e; largest M before the cap - 1: %.0e %.0e" % (*c, a[1], b[1], a[5], b[5], a[4] - 1, b[4] - 1))
