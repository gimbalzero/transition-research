"""Does the cut of slow partners make the loss act on a uniform slip of the wave itself?  Loss int dtau S q a on a wide slip a (u along, w across; falls off above ky = 1), as rate at height y times y, for the cut on all legs (3), on the partners only (2) and no cut.
A slip must feel nothing at ky << 1.  Beside it the same for the slope ln y.  T3's state, rough net.   usage: cut_and_slip.py y0 d step"""
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path[:0] = [__file__.rsplit("/reports/", 1)[0] + "/src", __file__.rsplit("/", 1)[0]]
from k7 import state  # noqa: E402
from turbmom.loglayer import Ages, Exchange, Heights, Memory, Pairs  # noqa: E402

y0, d, step = (float(a) for a in sys.argv[1:4])
np.set_printoptions(precision=2, suppress=True, linewidth=170)
h = Heights(y0, 20, d, step)
P = Pairs(h, 3, dp=0.1, far=0.8 * d, plow=h.yr[0])
r = state(h, P.tin, 1.0)
ages, clock = Ages(y0, 0.35, 8), Ages(0.05, 0.35, 8 / y0)
y = h.yf
at = np.array([0.02, 0.04, 0.08, 0.16, 0.32])
base = None
for cut, legs in ((0.09, 3), (0.09, 2), (None, 2)):
    X = Exchange(P, ages, clock, cut, legs, workers=1)
    M = Memory(X, 0.05, False, 1e-6, 2)
    if base is not None:
        M.h = base
    M.settle(r, 2e-2, 6)
    base = M.h
    G = M.march(r)
    F, S = X(G, r)
    L = np.einsum("a,atmn->tmn", ages.w, S)
    if legs == 3:
        L = L @ X.D
    print(f"cut {cut} on {legs} legs", flush=True)
    for name, u in (("slip", 1 / (1 + (y / 1.0) ** 4)), ("slope", np.log(y) / (1 + (y / 1.0) ** 4))):
        for c in (0, 2):
            a = h.coefficients(np.stack([u if i == c else 0 * u for i in range(3)]))
            for t in range(3):
                b = L[t] @ a
                out = []
                for Y in at:                                             # weighed with a bump at Y
                    g = np.exp(-(np.log(y / Y) / 0.4) ** 2)
                    v = h.coefficients(np.stack([g if i == c else 0 * g for i in range(3)]))
                    out.append((v.conj() @ b).real / (h.w * g / y).sum())
                print(f"  {name:5s} {'u' if c == 0 else 'w'} direction {P.tin[t]:.2f}: force times y at ky = {at}: {np.array(out)}", flush=True)
