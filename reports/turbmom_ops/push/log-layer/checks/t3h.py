"""T3h of ../made_up.md: the fading for given A, and J with h = 0.  No march of h, no repetition, no interpolation in age (the age factor is exact at every height).
usage: t3h.py d step y0 y1 nt dp far fine [nocut] [unprojected]"""
import copy
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

from k7 import CUT, T3, VISC, state, tests  # noqa: E402
from turbmom.loglayer import Heights, Pairs, herm, soft  # noqa: E402

TAU, NAMES = (0.5, 2.0), ("f1", "f2", "f3", "f5")


def slopes_unprojected(P, M, c):
    """<d_i (q u_j) d_m (q u_n)*> with q put on the velocities at both heights and nothing projected afterwards: q u isn't solenoidal"""
    N, p, y = P.h.N, P.p[:, None], P.yp
    q, dq = (lambda x: x**2 / (x**2 + c**2)), (lambda x: 2 * x * c**2 / (x**2 + c**2) ** 2)
    V, O = M[..., :N, :], M[..., N:, :]
    a, b, e = P.left_dv @ V, P.left_w @ O, P.left_v @ V
    left = np.stack([-q(p) * a, 1j * q(p) * e, 1j * q(p) * b, 1j * (q(p) * (P.left_ddv @ V) + dq(p) * a), q(p) * a + dq(p) * e, q(p) * (P.left_wy @ O) + dq(p) * b], -3)
    dv, v, ddv, w, dw = P._halves(left)
    return np.stack([-q(y) * dv, -1j * q(y) * v, -1j * q(y) * w, -1j * (q(y) * ddv + dq(y) * dv), q(y) * dv + dq(y) * v, q(y) * dw + dq(y) * w], -3)


def row(i):
    """kernel of h between slopes, first height y_i of the wave |k| = 1: (i) H, (ii) at both ages"""
    q, k = copy.copy(P), P.h.yr[i]
    q.W = copy.copy(P.W)
    q.W.G, q.W.lk = {s: g[:, i:i + 1] for s, g in P.W.G.items()}, P.W.lk[i:i + 1]
    # partner p at physical age tau / k; int_0^tau exp(-0.6 p r) dr
    factors = [np.full(len(P.p), 1 / k)] + [(1 - np.exp(-0.6 * P.p * t / k)) / (0.6 * P.p) for t in TAU]
    return [q.fading(D * f[:, None])[:, :, :, 0] for f in factors]


if __name__ == "__main__":
    d, step, y0, y1 = (float(a) for a in sys.argv[1:5])
    nt, dp, far, fine = int(sys.argv[5]), *(float(a) for a in sys.argv[6:9])
    cut = "nocut" not in sys.argv
    t0 = time.time()
    h = Heights(y0, y1, d, step)
    P = Pairs(h, nt, dp=dp, far=far, fine=fine, plow=h.yr[0], tout=T3)
    P.gspace = P.pressure_partner()
    Q = np.einsum("cya,y,cyb->ab", h.u.conj(), h.w * soft(h.yf, CUT), h.u, optimize=True) if cut else np.eye(h.n)
    D = P.slopes(Q @ state(h, P.tin, 1.0) @ Q)
    if "unprojected" in sys.argv:                                        # added after the first numbers were in the log, to see what the reading of the cut does
        D = slopes_unprojected(P, state(h, P.tin, 1.0), CUT)
    print(f"net: d {d} step {step} heights {h.N} from {y0} to {y1}; directions {nt}; partner sizes {len(P.lp)} (step {dp}); ratios {P.nl}; cut {CUT if cut else 'none'} (q r q, {'NOT projected' if 'unprojected' in sys.argv else 'then projected on solenoidal fields'})", flush=True)
    with ProcessPoolExecutor(2) as pool:
        rows = list(pool.map(row, range(h.nr)))
    f = [tests(h, t) for t in T3]
    for m, name in enumerate(("(i) A = 1, H", "(ii) h at 0.5", "(ii) h at 2")):
        M = 2 * P.contract(h.DW, np.stack([r[m] for r in rows], 3), "slopes")
        for q, t in enumerate(T3):
            v = [f[q][:, a].conj() @ M[q] @ f[q][:, a] for a in range(4)]
            print(f"{name}, t {t}: " + " ".join(f"<{n}> {x.real:.6f}" for n, x in zip(NAMES, v)) + f"   (largest imaginary part over real {max(abs(x.imag / x.real) for x in v):.0e})", flush=True)
    # J = int_0^tau A q r q A dr with A = exp(-N r / 2), in the eigenvectors of N
    e, V = np.linalg.eigh(VISC * (h.visc + herm(h.visc)) / 2)
    R = Q @ state(h, T3, 1.0) @ Q
    s = (e[:, None] + e) / 2
    for tau in TAU:
        J = V @ (herm(V) @ R @ V * (-np.expm1(-s * tau) / s)) @ herm(V)
        for q, t in enumerate(T3):
            print(f"J, h = 0, age {tau}, t {t}: " + " ".join(f"<{n}> {(f[q][:, a].conj() @ J[q] @ f[q][:, a]).real:.6f}" for a, n in enumerate(NAMES)), flush=True)
    print(f"{time.time() - t0:.0f} s", flush=True)
