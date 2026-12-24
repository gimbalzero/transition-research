"""Would fewer pressure constants help? Made-up shear data only (turbmom_v2_tid_madeup.make); reports/turbmom_ops/b1d/v2_stress_plan.md, point 2.
Each form is fitted to data made with a known law; what counts is how far its answer to rotation, by algebra, is from that law's."""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.optimize import least_squares
import turbmom_v2_tid_common as T
from turbmom_v2_tid_madeup import MID, make

SEEDS = 8
lrr = lambda v: np.array([v[0], 0, 0, 2 * (9 * v[1] + 6) / 11, 2 * (10 - 7 * v[1]) / 11])
FORMS = {"5: all": (lambda v: v, T.LO, T.HI, [T.SSG, T.LRR]),
         "3: g1, g4, g5": (lambda v: np.array([v[0], 0, 0, v[1], v[2]]), T.LO[[0, 3, 4]], T.HI[[0, 3, 4]], [T.SSG[[0, 3, 4]], T.LRR[[0, 3, 4]]]),
         "2: LRR's c1, c2": (lrr, np.array([0, 0.]), np.array([10, 1.4]), [np.array([3.6, .52]), np.array([3., .8])])}
measures = lambda p: T.rotation(p)[[0, 4]]


def one(job):
    law, fast, seed = job
    pb = T.Problem(make(law, seed, 1., fast=fast)).slow()
    out = []
    for form, lo, hi, starts in FORMS.values():
        def fun(v):
            return pb.white(form(v))[0]
        def jac(v):
            d = np.where(v + 1e-5 < hi, 1e-5, -1e-5)
            r = pb.white(np.array([form(v)] + [form(v + d * e) for e in np.eye(len(v))]))
            return ((r[1:] - r[0]) / d[:, None]).T
        s = min((least_squares(fun, np.clip(q, lo + 1e-6, hi - 1e-6), jac, bounds=(lo, hi), ftol=1e-7, xtol=1e-7, max_nfev=60) for q in starts), key=lambda s: s.cost)
        out.append((2 * s.cost / (len(pb.y) - 3 - len(lo)), *(measures(form(s.x)) - measures(law))))
    return out


if __name__ == "__main__":
    laws = (("SSG, linear", T.SSG, None), ("LRR", T.LRR, None), ("between", MID, None))
    with ProcessPoolExecutor(4) as ex:
        R = np.array(list(ex.map(one, [(law, fast, 500 + k) for _, law, fast in laws for k in range(SEEDS)])))
    print(f"Slow runs, steady states and log layer; made-up errors of T-ID's size; {SEEDS} sets each; frozen limit for 'it matters' {T.COUNT}")
    print("true law       form                chi2/dof      error of the window's lower end: mean, rms    error of b12(-1/2)/b12(0): mean, rms, largest")
    for i, (n, *_ ) in enumerate(laws):
        for j, f in enumerate(FORMS):
            r = R[i * SEEDS:(i + 1) * SEEDS, j]
            print(f"{n:14s} {f:18s} {r[:,0].min():.2f} to {r[:,0].max():.2f}        {r[:,1].mean():+.2f}  {np.sqrt((r[:,1]**2).mean()):.2f}                                      {r[:,2].mean():+.2f}  {np.sqrt((r[:,2]**2).mean()):.2f}  {abs(r[:,2]).max():.2f}")
    print("   law's own values (lower end, ratio): " + "; ".join(f"{n} {measures(l)[0]:+.2f}, {measures(l)[1]:.2f}" for n, l, _ in laws))
