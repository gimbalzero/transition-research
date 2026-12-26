"""K2(a): gain, loss and fading of the program for the made-up averages of ../made_up.md, T2s (T2 with the word `jump` last), all heights of a wave |k| = 1.
usage: k2a.py d step nt dp far y0 y1 [jump] [nofading]   (2 processes)"""
import copy
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path[:0] = [__file__.rsplit("/reports/", 1)[0] + "/src", __file__.rsplit("/", 1)[0]]
from made_up import cut, fade, fields, shares, shares_s, turn  # noqa: E402
from turbmom.loglayer import Heights, Pairs  # noqa: E402

T3 = np.array([0.3, 0.9, 1.4])
PAIRS = [(0, 0), (1, 1), (2, 2), (0, 2), (1, 2)]
TAU = (0.5, 2.0)
SMOOTH, FADING = "jump" not in sys.argv, "nofading" not in sys.argv


def parts(t):
    """[j, component, direction]: factors on (u_a, v, w)"""
    o = np.ones((4, 3, len(t)))
    o[:, 2] = turn(t, SMOOTH)
    return o


def partners(P, i, tau):
    """averages of all partners at height 1 and y', wave k = y_i, age tau / k, as formulas"""
    p, eta = P.p, P.h.yr[i]
    f, d = fields(p)
    g, e = (a.reshape(4, 3, len(p), P.nl) for a in fields(P.yp.ravel()))
    sh, c, m = (shares_s if SMOOTH else shares)(P.tin), cut(p / eta), parts(P.tin)
    C = np.einsum("jt,jat,jap,jct,jcpl,p->tacpl", sh, m, f, m, g.conj(), fade(p * tau / eta) * c / p**2, optimize=True)
    slope = lambda f, d: np.stack([1j * f[:, 0], 1j * f[:, 1], 1j * f[:, 2], d[:, 0], d[:, 1], d[:, 2]], 1)
    J = (1 - np.exp(-0.6 * p * tau / eta)) / (0.6 * p)
    D = np.einsum("jt,jat,jap,jct,jcpl,p->tacpl", sh, m[:, [0, 1, 2] * 2], slope(f, d), m[:, [0, 1, 2] * 2], slope(g, e).conj(), J, optimize=True)
    return C, D


def row(i):
    """computed once: saved under SAVE, read again after a stop"""
    name = os.path.join(SAVE, f"{i}.npz")
    if not os.path.exists(name):
        out = compute(i)
        np.savez(name + ".tmp.npz", *[a for o in out for a in o])
        os.replace(name + ".tmp.npz", name)
    return name


def compute(i):
    """tensors of the shell at the height y_i: gain, loss, fading for both ages"""
    q = copy.copy(P)
    q.W = copy.copy(P.W)
    q.W.G = {s: g[:, i:i + 1] for s, g in P.W.G.items()}
    q.W.lk = P.W.lk[i:i + 1]
    k, out = P.h.yr[i], []
    for tau in TAU:
        C, D = partners(P, i, tau)
        F, S = q.trios(C, K0 * (P.p**2 * fade(P.p * tau / k) * P.top)[:, None])
        H = q.fading(D) if FADING else np.zeros((6, 6, 3, 1, P.nl))
        out.append((F[:, :, :3, 0] * k**2, S[:, :, :3, 0] / k**2, H[:, :, :3, 0]))
    return out


def numbers(P, F, S, H, tau):
    """<a, X b>: gain part, loss part; <a, h b>"""
    h, out = P.h, np.zeros((3, 5, 3), complex)
    carried = np.exp(-1j * tau * np.cos(T3)[:, None] * h.xr)[:, :, None]                         # the first height's carrying, left out by the sums at (1, y')
    F, S = F * carried, S * carried
    m, share = parts(T3), (shares_s if SMOOTH else shares)(T3)
    A, B, E = P.contract(h.GamW, F, "flux"), P.contract(h.GamW, S, "velocity"), P.contract(h.DW, H, "slopes")
    for q, t in enumerate(T3):
        f = np.moveaxis(fields(h.yf)[0] * m[:, :, q, None], 0, -1)
        base = h.coefficients(f)
        Gf = fade(tau) * h.coefficients(f * np.exp(1j * np.cos(t) * tau * h.lny)[:, None])       # G^H f = projector (conj phase f) fade
        RG = np.einsum("aj,j,bj,bm->am", base, share[:, q] + 0j, base.conj(), Gf, optimize=True)
        g, s, e = base.conj().T @ A[q] @ Gf, base.conj().T @ B[q] @ RG, 2 * base.conj().T @ E[q] @ base
        for r, (a, b) in enumerate(PAIRS):
            out[q, r] = g[a, b] + g[b, a].conj(), s[a, b] + s[b, a].conj(), e[a, b]
    return out


if __name__ == "__main__":
    d, step, nt, dp, far = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
    y0, y1 = (float(a) for a in sys.argv[6:8])
    t0 = time.time()
    h = Heights(y0, y1, d, step)
    P = Pairs(h, nt, dp=dp, far=far, tout=T3, mirror=SMOOTH, plow=y0 * 0.03 / 5)
    K0 = P.answer(np.broadcast_to(np.eye(h.n) + 0j, (len(P.tin), h.n, h.n)))
    P.gspace = P.pressure_partner()
    print(f"{'T2s' if SMOOTH else 'T2'}, net: d {d} step {step} heights {h.N} from {y0} to {h.y[-1]:.1f}; directions {nt} a quarter; partner sizes {len(P.lp)} (step {dp}); ratios of heights {P.nl}; distances {len(P.W.lr)}", flush=True)
    SAVE = os.path.join(os.environ.get("K2A_SAVE", "/tmp/k2a"), "_".join(sys.argv[1:]))
    os.makedirs(SAVE, exist_ok=True)
    with ProcessPoolExecutor(2) as pool:                                 # stops with an error if a process is killed
        names = list(pool.map(row, range(h.nr)))
    for a, tau in enumerate(TAU):
        F, S, H = (np.stack([np.load(r)[f"arr_{3 * a + m}"] for r in names], 3) for m in range(3))
        X = numbers(P, F, S, H, tau)
        for q, t in enumerate(T3):
            for r, (i, j) in enumerate(PAIRS):
                g, s, e = X[q, r]
                print(f"tau {tau} t {t} ({i+1},{j+1})  gain {g:+.5f}  loss {s:+.5f}  net {g+s:+.5f}  h {e:+.5f}", flush=True)
    print(f"{time.time() - t0:.0f} s")
