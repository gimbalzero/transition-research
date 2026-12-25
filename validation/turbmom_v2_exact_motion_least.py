"""Exploration, screen-grade, paper only: route 1, form 1b.  No correlation coefficient between now and then above one, met by the map that moves the swirls least in energy.
Page with the test, pushed before the results: reports/turbmom_ops/pieces/exact_motion/page.md (test 2b).   Usage: [all cases] or  --case kind stretch turn step time"""
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_exact_motion_box as X  # noqa: E402

H, I2 = X.H, np.eye(2)


def power(A, p, floor):
    w, v = np.linalg.eigh(A)
    return (v * np.maximum(w, floor)[..., None, :] ** p) @ H(v)


def least(R, S):
    """M >= 0 with M S M = S_c, the allowed survivors; M <= 1.  Where nothing is above one, M = 1"""
    a, b = X.roots(R)
    w, v = np.linalg.eigh(b @ S @ b)
    c = a @ v
    allowed = (c * np.minimum(1, w)[..., None, :]) @ H(c)
    size = np.maximum(np.trace(S, axis1=-2, axis2=-1).real, 1e-300)[..., None, None]
    s, si = (power(S / size, p, 1e-14) for p in (0.5, -0.5))
    M = si @ power(s @ (allowed / size) @ s, 0.5, 0) @ si
    return np.where((w[..., -1] > 1)[..., None, None], M, I2), w.max()


def run(job):
    warnings.simplefilter("ignore")
    X.hold = least
    try:
        return X.run(job)
    except np.linalg.LinAlgError:
        return -np.inf, np.nan, [np.nan], 0


def self_check():
    g = np.random.default_rng(3)
    z = g.normal(size=(2, 50, 122, 2, 2)) + 1j * g.normal(size=(2, 50, 122, 2, 2))
    S, R = z[0] @ H(z[0]), (z[1] @ H(z[1]))[0]
    M = least(R, S)[0]
    top = np.linalg.eigvalsh(R - M @ S @ H(M)).min()
    print("self-check on random states: largest M %.6f, lowest M %.1e, lowest R - M S M %.1e" % (np.linalg.eigvalsh(M).max(), np.linalg.eigvalsh(M).min(), top))


if __name__ == "__main__":
    if "--case" in sys.argv:
        k, a, b, ds, t = sys.argv[sys.argv.index("--case") + 1:][:5]
        print(run((k, float(a), float(b), float(ds), float(t), True)))
    else:
        self_check()
        jobs = X.jobs()
        with ProcessPoolExecutor(4) as ex:
            out = dict(zip(jobs, ex.map(run, jobs)))
        X.report(out)
        for c in X.CASES:
            print("energy error %-14s %3g/%-2g to %d: %.1e %.1e" % (*c, *(out[(*c[:3], ds, c[3], True)][1] for ds in X.STEPS)))
