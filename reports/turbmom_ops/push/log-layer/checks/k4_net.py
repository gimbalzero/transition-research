"""K4, linear part: a wave packet around height ky with vertical wave number kv, on the net against its formulas: energy the net holds (what a memory acts on) and viscous loss 2 nu S:S with nu = y.
usage: k4_net.py d step y1 ky ..."""
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path.insert(0, __file__.rsplit("/reports/", 1)[0] + "/src")
from turbmom.loglayer import MULT, Heights  # noqa: E402

d, step, y1 = (float(a) for a in sys.argv[1:4])
h = Heights(0.02, y1, d, step)
print(f"net: d {d} step {step} to {y1}, heights {h.N}")


def packet(y, y0, kv, kind):
    """velocity [3, y] and symmetric gradient [6, y] of v = envelope exp(i kv y) (kind 0) or w = the same (kind 1)"""
    b = 0.25 * y0
    a = np.exp(-(((y - y0) / b) ** 2) + 1j * kv * y)
    q = -2 * (y - y0) / b**2 + 1j * kv
    a1, a2 = a * q, a * (q * q - 2 / b**2)
    o = 0 * a
    if kind:
        return np.array([o, o, a]), np.array([o, o, o, o, 0.5j * a, 0.5 * a1])
    return np.array([1j * a1, a, o]), np.array([-a1, a1, o, 0.5j * (a + a2), o, o])


x, w = np.polynomial.legendre.leggauss(4000)
for ky in (float(a) for a in sys.argv[4:]):
    for r in (0.0, 1.0, 2.0):
        o = []
        for kind in (0, 1):
            y, ww = ky + ky * x, ky * w
            u, S = packet(y, ky, r, kind)
            E, V = (ww * abs(u) ** 2).sum(), 2 * (ww * y * MULT[:, None] * abs(S) ** 2).sum()
            c = h.coefficients(packet(h.yf, ky, r, kind)[0][:, :, None])[:, 0]
            o += [(c.conj() @ c).real / E - 1, (c.conj() @ h.visc @ c).real / V - 1]
        print(f"ky {ky:5.1f} vertical/k {r}: v-type energy {o[0]:+.1e} viscous loss {o[1]:+.1e};  w-type energy {o[2]:+.1e} viscous loss {o[3]:+.1e}")
