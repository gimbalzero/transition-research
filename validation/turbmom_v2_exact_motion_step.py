"""Exploration, screen-grade, paper only: does the cap of form 1b depend on how often it is applied?  Test 2c, pushed before the results:
reports/turbmom_ops/pieces/exact_motion/page.md."""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.linalg import expm

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "validation")]
import turbmom_v2_exact_motion_box as X  # noqa: E402
from turbmom.v2_capped import least_map  # noqa: E402

MIR = X.V.P.MIRROR
FIRST = np.minimum(np.arange(X.N), MIR)
FLIP = FIRST != np.arange(X.N)


def paired(R, S):
    M, c, _ = least_map(R, S, X.FLOOR / X.N)
    M = M[:, FIRST]
    M[:, FLIP] = M[:, FLIP].conj()
    return M, c


def one_memory(dip, steps, time=4.0):
    """R(t) and L given; motion between caps exact; returns G at the end and how often the cap acted"""
    r = np.random.default_rng(11)
    A = r.normal(size=(2, 2)) + 1j * r.normal(size=(2, 2))
    L = 0.8 * (A - np.trace(A) / 2 * np.eye(2)) - 0.1 * np.eye(2)
    dt, G, acted = time / steps, np.eye(2, dtype=complex), 0

    def R(t):
        U = expm(1j * np.array([[0.3, 0.5 - 0.2j], [0.5 + 0.2j, -0.3]]) * t)
        small = 0.5 * (1 - (1 - dip) * np.sin(np.pi * t / time) ** 2)
        return U @ np.diag([1.0, small]) @ U.conj().T

    E, R0 = expm(L * dt), R(0)
    for n in range(1, steps + 1):
        G = E @ G
        M, c, _ = least_map(R(n * dt)[None], (G @ R0 @ G.conj().T)[None, None], 1e-15)
        G, acted = M[0, 0] @ G, acted + (c > 1 + 1e-12)
    return G, acted / steps


def box(job):
    X.hold = paired
    return X.run(job)


if __name__ == "__main__":
    ok = [True, True]
    for dip in (0.2, 2e-4):
        fine, _ = one_memory(dip, 12800)
        err = []
        for n in (100, 200, 400, 800):
            G, acted = one_memory(dip, n); err.append(abs(G - fine).max() / abs(fine).max())
        ratio = [a / b for a, b in zip(err, err[1:])]
        ok[0] &= all(1.7 < q < 2.3 for q in ratio)
        print("one memory, smaller energy falls to %.0e: cap at work in %.0f%% of the steps; error at steps 0.04, 0.02, 0.01, 0.005: %s; ratios %s"
              % (dip / 2, 100 * acted, " ".join("%.1e" % e for e in err), " ".join("%.2f" % q for q in ratio)))
    cases = [("one-component", 0, 10), ("one-component", 3, 10), ("nearly largest", 1, 3)]
    jobs = [(*c, ds, 5, True) for ds in (0.025, 0.05) for c in cases]
    with ProcessPoolExecutor(3) as ex:
        out = dict(zip(jobs, ex.map(box, jobs)))
    for c in cases:
        a, b = (out[(*c, ds, 5, True)] for ds in (0.05, 0.025))
        print("%-14s %d/%-2d to 5: lowest %8.1e %8.1e   share %5.1f%% %5.1f%%   energy error %.0e %.0e" % (*c, a[0], b[0], a[2][0], b[2][0], a[1], b[1]))
        ok[1] &= min(a[0], b[0]) > -1e-9 and abs(a[2][0] - b[2][0]) <= 0.2 * max(a[2][0], b[2][0])
    print("(c1) error halves with the step:", "holds" if ok[0] else "FAILS")
    print("(c2) the three coarse-step cases stay non-negative, shares agree:", "holds" if ok[1] else "FAILS")
