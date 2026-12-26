"""K5: energy.  A made-up state (averages T2s, memory of an eddy viscosity 0.3 y with exact carrying): the exchange summed over all waves, heights and ages must vanish (the flux through heights is the same at every height).
Also K6: gain and loss on different partners must miss.  usage: k5.py d step nt dp far fine y0 y1 age-step cut [fail]"""
import os
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
import scipy.linalg as sl  # noqa: E402

sys.path[:0] = [__file__.rsplit("/reports/", 1)[0] + "/src", __file__.rsplit("/", 1)[0]]
from made_up import fields, shares_s, turn  # noqa: E402
from turbmom.loglayer import Ages, Exchange, Heights, Pairs, herm  # noqa: E402


def state(h, t):
    m = np.ones((4, 3, len(t)))
    m[:, 2] = turn(t)
    f = fields(h.yf)[0]
    c = np.array([[h.coefficients(f[j] * m[j, :, q, None]) for j in range(4)] for q in range(len(t))])                 # [t, j, n]
    return np.einsum("jt,tjm,tjn->tmn", shares_s(t) + 0j, c, c.conj())


def memory(h, t, ages, e):
    out = [np.broadcast_to(np.eye(h.n) + 0j, (len(t), h.n, h.n))]
    L = [h.linear(x, e) for x in t]
    for d in np.diff(ages.s):
        out.append(np.array([sl.expm(d * a) for a in L]) @ out[-1])
    return np.array(out)


def bands(h, P, Y):
    """energy given to the waves, by bands of ky"""
    edges = np.r_[0, np.geomspace(0.05, 12, 9), 1e9]
    on = [np.einsum("cya,y,cyb->ab", h.u.conj(), h.w * ((h.yf >= a) & (h.yf < b)), h.u, optimize=True) for a, b in zip(edges[:-1], edges[1:])]
    return np.array([2 * np.einsum("t,tmn,nm->", P.W.wt, Y, o).real for o in on])


if __name__ == "__main__":
    d, step, nt, dp, far, fine, y0, y1, da, cut = (float(a) for a in sys.argv[1:11])
    t0 = time.time()
    h = Heights(y0, y1, d, step)
    P = Pairs(h, int(nt), dp=dp, far=far, fine=fine, plow=h.yr[0])
    ages, clock = Ages(y0, da, 12.0), Ages(0.05, da, 12.0 / y0)
    R, G = state(h, P.tin), memory(h, P.tin, ages, 0.3)
    print(f"heights {h.N} from {y0} to {y1} (d {d}, step {step}), directions {nt:.0f}, partner sizes {len(P.lp)}, ratios {P.nl}, ages {len(ages.s)}, clock {len(clock.s)}, cut {cut}", flush=True)

    def report(name, X, Z=None):
        t1 = time.time()
        F, S = X(G, R) if Z is None else Z
        g, s = X.balance(F, S, G, R)
        b = bands(h, P, g + s)
        gain, moved = bands(h, P, g).sum(), abs(b).sum() / 2
        print(f"{name}: gain {gain:.4f}, moved between bands of ky {moved:.4f}, left over / moved {b.sum()/moved:+.2e}, left over / gain {b.sum()/gain:+.2e};  by band " + " ".join(f"{a:.2f}" for a in b) + f";  {time.time()-t1:.0f} s", flush=True)
        return F, S
    X = Exchange(P, ages, clock, cut, 3, workers=1)
    F, S = report("trios dropped as a whole", X)
    if "fail" in sys.argv:
        report("K6, wave's own leg not in the cut", Exchange(P, ages, clock, cut, 2, workers=1))
        c, k = X.tables(G, R)
        c[:, :, :, :, P.p < 0.3] = 0                                     # loss without the partners the gain has below p y = 0.3
        report("K6, loss on fewer partners than gain", X, (F, X.run(c, k, (1,))[0]))
