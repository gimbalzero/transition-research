"""The finite-volume rows of ../pipe_operator.md: stresses of the operator in screen_v2_3.py (superseded) on a made-up flow, axial shear plus solid
rotation, at r = R/2 over the energy, minus homogeneous theory at the local gradients. No pipe data, no lines, no verdict.

    python pipe_fv_rows.py J CELLS NKZ     one octave of eddies about K R = 2^J
"""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

import screen_v2_1 as h
import screen_v2_3 as s

T, AX, OM = 0.05, -40.0, 15.0


def mean():
    return (lambda p: AX * p**2, lambda p: 2 * AX * p, lambda p: OM * p, lambda p: OM * np.ones_like(p), lambda p: T * np.ones_like(p), 1e-9)


def row(j, n, nk):
    kmax = 2**(j + 1)
    g = s.Grid(n)
    w = [np.full(3 * n - 1, 1.0 if q == j else 0.0) for q in s.octaves(kmax)]
    tot = 0
    with s.make_pool([mean()], [w]) as p:
        for o, _ in p.imap_unordered(s.call, [(k[0], k[1], k[2], n, kmax) for k in s.modes(nk, kmax, 2)], 4):
            tot = tot + o
    i = np.argmin(abs(g.c - .5))
    R = tot[0, 0][:, i]
    R = R / R[:3].sum()
    H = h.stress(2 * AX * g.c[i] * T, OM * T, 0, "base")[0]
    H = np.array([H[1], H[2], H[0], H[3], H[5], H[4]]) / H[:3].sum()
    print(f"finite volume, K R {2**j:<3} cells {n:<4} difference (rr tt zz rz rt tz) " + " ".join(f"{v:+.4f}" for v in R - H), flush=True)


if __name__ == "__main__":
    row(*(int(x) for x in sys.argv[1:4]))
