"""Time marching of src/turbmom/v2_plane.py after the gate ruling (reports/turbmom_ops/judge/version2_first_channel_gate.md, findings 3 and 4).  Tiny made-up cases, 6 x 6 waves; no channel of interest.
Demands written before the run:
 (a) h settles to 0.1% within 10 repeats, from h = 0 and from 30 times the answer, to the same h (0.5%);
 (b) no driving, laminar shear, the runner's strong start, Re_tau 100 and 300: total energy never rises over 0.2 time units with step 0.02 (the old marching gained energy at 300);
 (c) there, energy after 0.2 with step 0.02 is within 2% (of the energy at the start) of step 0.005;   (d) smooth weak case: error falls by 3 or more per halving (second order)."""
import os
import sys
from multiprocessing import Pool

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", d) for d in ("src", "tools")]
from turbmom.v2_plane import Plane  # noqa: E402
from v2_plane_run import begin  # noqa: E402



def case(re, Nv, ns, nu=None):
    return Plane(6, 6, 2 * np.pi, np.pi, Nv, nu or 1 / re, ns=ns, workers=1, mirror=True)


def settle(_):
    p = case(150.0, 9, 12)
    R = begin(p, "strong-1", 100.0)[0]
    p.settle(R, 1e-6, 40)
    h, off = p.h.copy(), []
    for s in (0, 30):
        p.h = s * h
        p.settle(R, 1e-3, 10)
        off.append((p.lag, np.linalg.norm(p.h - h) / np.linalg.norm(h)))
    return off


def free(a):
    re, dt = a
    p = case(re, 7, 10)
    R, U = begin(p, "strong-1", re)
    U = U * 100 / re
    p.settle(R)
    E = [p.energy(R) + U @ U / 2]
    for _ in range(int(round(0.2 / dt))):
        R, U = p.step(R, U, dt, force=0.0, second=True)
        E.append(p.energy(R) + U @ U / 2)
    return E[-1] / E[0], bool((np.diff(E) < 0).all())


def weak(n):
    p = case(20.0, 5, 10, 0.05)
    R, U = begin(p, "weak-1", 20.0)
    p.settle(R, 1e-8, 60)
    for _ in range(n):
        R, U = p.step(R, U, 0.4 / n, second=True)
    return np.r_[R.ravel(), U / 100]


if __name__ == "__main__":
    with Pool(4) as pool:
        cases = [(re, dt) for re in (100.0, 300.0) for dt in (0.005, 0.01, 0.02)]
        w, f, a = pool.map_async(weak, (64, 16, 8, 4), 1), pool.map_async(free, cases, 1), pool.map_async(settle, (0,), 1)
        w, f, a = w.get(), dict(zip(cases, f.get())), a.get()[0]
    print("(a) h settles to one answer in 10 repeats:", "holds" if max(x for x, _ in a) < 1e-3 and max(b for _, b in a) < 5e-3 else "FAILS", " last change %.0e %.0e, distance %.0e %.0e" % (a[0][0], a[1][0], a[0][1], a[1][1]))
    for re in (100.0, 300.0):
        for dt in (0.02, 0.01, 0.005):
            e, falls = f[re, dt]
            print("(b) Re_tau %3.0f, step %.3f: energy left %.4f, never rises:" % (re, dt, e), "holds" if falls else "FAILS")
        d = abs(f[re, 0.02][0] - f[re, 0.005][0])
        print("(c) step 0.02 against 0.005: %.4f:" % d, "holds" if d < 0.02 else "FAILS")
    d = [np.linalg.norm(t - w[0]) for t in w[:0:-1]]
    print("(d) error falls by %.1f and %.1f per halving:" % (d[0] / d[1], d[1] / d[2]), "holds" if d[0] / d[1] > 3 and d[1] / d[2] > 3 else "FAILS")
