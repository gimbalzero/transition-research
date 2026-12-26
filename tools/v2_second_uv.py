#!/usr/bin/env python3
"""How far the largest <uv> of v2_second_channel.py, read at the 24 (48) points through a polynomial over the program's own Gauss points, is from the value of
the fields themselves there: python tools/v2_second_uv.py STATE_FOLDER.  Starts, and the last state each run saved.  Prints per cent only."""
import glob
import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(ROOT, "src"), os.path.join(ROOT, "tools")]
import numpy as np
from v2_second_channel import CASES

from turbmom.v2_second_form1c import Channel, March

for case, c in CASES.items():
    if not glob.glob(os.path.join(sys.argv[1], f"{case}_dt*.state")):
        continue
    n = c["N"] // 2
    ch = Channel(c["Re_tau"], np.pi, np.pi / 2, c["K"], c["K"], n, n + 1)
    at = np.polynomial.legendre.leggauss(48 if case == "B" else 24)[0]
    ng, top = len(ch.y), 2 * (c["N"] + 3)                   # <uv> is a polynomial of degree `top`
    inv = np.linalg.pinv(np.polynomial.legendre.legvander(ch.y, ng - 1))
    to = np.polynomial.legendre.legvander(at, ng - 1) @ inv
    field = np.linalg.pinv(np.polynomial.legendre.legvander(ch.y, c["N"] + 3))
    lift = np.polynomial.legendre.legvander(at, c["N"] + 3) @ field                     # exact: single fields have degree N + 3

    def miss(R):
        old = np.abs(to @ ch.uv(R)).max()
        u, v = ([np.einsum("py,mya->mpa", lift, ch.e[s][:, i]) for s in (0, 1)] for i in (0, 1))
        new = sum(np.einsum("m,mpa,mab,mpb->p", ch.w, u[s], R[s], v[s].conj(), optimize=True).real for s in (0, 1))
        return 100 * (old / np.abs(new).max() - 1)
    U = ch.phi.T @ (ch.wy * 16 * (1 - ch.y**8))
    print(f"{case}: {ng} own points, <uv> has degree {top}: read exactly {'yes' if top < ng else 'no'}; at the start {miss(ch.stirred(U, 5.0)[0]):+.3f}%")
    for path in sorted(glob.glob(os.path.join(sys.argv[1], f"{case}_dt*.state"))):
        if "wide" in path:
            continue
        m = March.__new__(March)
        m.one = None
        m.load(path)
        print(f"   {os.path.basename(path)[:-6]} at t = {m.t:.3f}: {miss(m.R):+.4f}%")
