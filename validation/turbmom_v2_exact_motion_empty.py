"""Exploration, screen-grade, paper only: what is left along a nearly empty direction f when the survivors themselves lie nearly in one direction.  Forms 1b and 1c.
Page: reports/turbmom_ops/pieces/exact_motion/page.md (why form 1c goes negative)."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom.v2_capped import least_map  # noqa: E402
from turbmom.v2_joint import joint_map  # noqa: E402

g = np.random.default_rng(4)
print("averages: energy 1 and r (along f); survivors: energy 1 along a random direction, s across it.  Median |M f| over 2000 pairs; root law: sqrt(r)")
for r in (1e-4, 1e-8):
    for s in (1e-1, 1e-4, 1e-8, 1e-12):
        q = np.linalg.qr(g.normal(size=(2, 2000, 2, 2)) + 1j * g.normal(size=(2, 2000, 2, 2)))[0]
        make = lambda q, e: (q * np.array([1.0, e])) @ q.conj().swapaxes(-1, -2)
        R, S, f = make(q[0], r), make(q[1], s), q[0][:, :, 1]
        left = [np.median(np.linalg.norm(np.einsum("nab,nb->na", m(R, S[None], 1e-300)[0][0], f), axis=1)) for m in (least_map, joint_map)]
        print("  r %.0e  s %.0e:  form 1b %.1e   form 1c %.1e   sqrt(r) %.0e" % (r, s, *left, r ** .5))
