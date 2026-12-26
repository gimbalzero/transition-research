"""K5: energy.  A made-up state (averages T2s, memory of an eddy viscosity 0.3 y with exact carrying): the exchange summed over all waves, heights and ages must vanish (the flux through heights is the same at every height).
Also K6: gain and loss on different partners must miss.  usage: k5.py d step nt dp far y1 age-step [cut]"""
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


if __name__ == "__main__":
    d, step, nt, dp, far, y1, da = (float(a) for a in sys.argv[1:8])
    cut = float(sys.argv[8]) if len(sys.argv) > 8 else 0.01
    t0 = time.time()
    h = Heights(0.03, y1, d, step)
    P = Pairs(h, int(nt), dp=dp, far=far, plow=cut / 6)
    ages, clock = Ages(0.05, da, 12.0), Ages(0.05, da, 12.0 / h.y[0])
    R, G = state(h, P.tin), memory(h, P.tin, ages, 0.3)
    print(f"heights {h.N}, directions {nt:.0f}, partner sizes {len(P.lp)}, ratios {P.nl}, ages {len(ages.s)}, clock {len(clock.s)}, cut {cut}; set up {time.time()-t0:.0f} s", flush=True)
    for legs in (3, 2):
        X = Exchange(P, ages, clock, cut, legs, workers=2)
        t1 = time.time()
        F, S = X(G, R)
        g, s = X.balance(F, S, G, R)
        tr = lambda a: 2 * np.einsum("t,tmm->t", P.W.wt, a).real
        a, b = tr(g), tr(s)
        I = sum(w * h.stress(r, t) for w, r, t in zip(P.W.wt, R, P.tin))
        print(f"legs in the cut {legs}: gain {a.sum():.6f} loss {b.sum():.6f} left over / gain {(a.sum()+b.sum())/a.sum():+.2e}; moved between directions / gain {abs(a+b).sum()/2/a.sum():.2f}; I of this state {I:.4f};  {time.time()-t1:.0f} s", flush=True)
        if legs == 3:
            keep = P.top.copy()
            c, k = X.tables(G, R)
            other = P.p < 0.3                                            # loss without the partners the gain has below p y = 0.3
            c[:, :, :, :, other] = 0
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(2) as ex:
                Z = list(ex.map(lambda i: X.tick(i, c, k)[1], range(len(clock.s))))
            b = tr(X.balance(F, X.collect(np.array(Z)), G, R)[1]).sum()
            print(f"K6, loss on fewer partners than gain: left over / gain {(a.sum()+b)/a.sum():+.2e}", flush=True)
