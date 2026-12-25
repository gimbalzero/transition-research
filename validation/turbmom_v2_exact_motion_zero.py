"""Exploration, screen-grade, paper only: does the correlation between a swirl and its push stay possible in the box?  Form 1c.  Prediction pushed first:
reports/turbmom_ops/pieces/exact_motion/zero.md, part 2."""
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_exact_motion_joint_box import X, paired  # noqa: E402

V, H = X.V, X.H
SOURCE, INTEGRAL = V.source, X.integral


def onto(T):
    """<u phi^H> of every wave, phi the push of its partners, from T (without its Hermitian partner)"""
    return V.total(np.einsum("nabc,ndbc->nad", T, V.P.B) * V.P.W[:, None, None])


def run(job):
    warnings.simplefilter("ignore")
    now, rows = {}, []

    def source(R):
        now["R"] = R
        return SOURCE(R)

    def integral(T, ds):
        R = now["R"]
        C = onto(ds * (T.sum(0) - T[0] / 2 - T[-1] / 2))
        F = onto(2 * np.einsum("nade,nbd,nce->nabc", V.P.B.conj(), R[V.tj], R[V.tl]))
        F = (F + H(F)) / 2
        e, v = np.linalg.eigh(R)
        f, g = v[:, :, 0], v[:, :, 1]
        dot = lambda a, A, b: np.einsum("ka,kab,kb->k", a.conj(), A, b)
        near = abs(dot(g, C, f)) ** 2 / (dot(f, F, f).real * e[:, 1])
        good = e[:, 0] > 1e-13 * e[:, 1]
        a, b = X.roots(R)[1], X.roots(F / np.trace(F, axis1=1, axis2=2).real[:, None, None])[1] / np.sqrt(np.trace(F, axis1=1, axis2=2).real)[:, None, None]
        any_ = np.linalg.norm(a @ C @ b, 2, axis=(1, 2)) ** 2
        thin = e[:, 0] < 1e-3 * e[:, 1]
        rows.append((e[:, 0].min() * X.N, near[thin].max() if thin.any() else 0, near[e[:, 0].argmin()], any_[good].max(), np.mean(any_[good] > 1)))
        return INTEGRAL(T, ds)
    V.source, X.integral, X.hold = source, integral, paired
    X.run(job)
    return np.array(rows)[::2]                                            # every second call is the twin memory without a cap


if __name__ == "__main__":
    cases = [(("nearly largest", 1, 3), 1.5), (("round", 1, 3), 14)]
    jobs = [(*c, ds, t, True) for c, t in cases for ds in (0.05, 0.025)]
    with ProcessPoolExecutor(4) as ex:
        out = dict(zip(jobs, ex.map(run, jobs)))
    for (*c, ds, t, _), r in out.items():
        i = np.argmax(r[:, 0] < 0) if (r[:, 0] < 0).any() else None
        print("%-14s %d/%d to %g, step %.3f: lowest average %.1e; squared coefficient swirl-push: nearly empty motion, largest %.2f; any motion, largest %.2f, above one in up to %.0f%% of the waves"
              % (*c, t, ds, r[:, 0].min(), r[:, 1].max(), r[:, 3].max(), 100 * r[:, 4].max()))
        if i is not None:
            print("      first below zero at t = %.3f; that wave's nearly empty motion in the five steps up to it: %s" % (i * ds, " ".join("%.2f" % x for x in r[max(i - 4, 0):i + 1, 2])))
