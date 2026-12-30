"""CLOSED to Marit, Ermengild, Hallveig. One exact draw of the exam's flow; prints no value of it.   python draws.py SEED CASE OUT [N q f]
CASE: letters of L, M, S.  Box 2 pi/q, waves cut at q N/3.  f divides the step: with S .004 to t = .3, then 1/150; without S .01.  Uses version 10's class Flow (flow_D.py.txt at 645b27782, copied beside as flowD.py).
Each group: independent Gaussian waves, E ~ sin²(pi (k-a)/(b-a)), its energy set exactly to 1.5 V² in every draw; its seed belongs to the group, so M is the same M in all four cases."""
import sys

import numpy as np

import flowD

flowD.NU = .03
GROUPS = dict(L=(.3, 1., 1., 1), M=(2., 4., 1., 2), S=(7., 12., 3., 3))


def start(f, seed, case):
    u = 0
    for c in case:
        a, b, V, j = GROUPS[c]
        amp = lambda m: np.where((m * f.q**2 > a * a) & (m * f.q**2 < b * b), np.abs(np.sin(np.pi * (np.sqrt(m) * f.q - a) / (b - a))) / np.sqrt(np.maximum(m, 1)), 0)
        x = f.put(int(b / f.q), 10 * seed + j, amp)
        u = u + x * f.R((3 * V * V / (f.w * (np.abs(x) ** 2).sum(0)).sum()) ** .5)
    return u * f.m


def main(seed, case, out, N=256, q=1 / 3, fine=1.):
    f = flowD.Flow(N, q)
    u = start(f, seed, case)
    ring = lambda v: f.rings((np.abs(v) ** 2).sum(0) / 2)
    E, t, keep = [ring(u)], [0.], ring(u).sum()
    dts = [.004 / fine] * round(75 * fine) + [1 / 150 / fine] * round(105 * fine) if "S" in case else [.01 / fine] * round(100 * fine)
    for dt in dts:
        a = f.rhs(u, 0.)
        y = u + f.R(dt / 6) * a
        for g, w in ((dt / 2, dt / 3), (dt / 2, dt / 3), (dt, dt / 6)):
            a = f.rhs(u + f.R(g) * a, 0.)
            y += f.R(w) * a
        u = y
        del y, a
        E.append(ring(u))
        t.append(t[-1] + dt)
        if not np.isfinite(E[-1].sum()) or E[-1].sum() >= keep:
            sys.exit("FAILED BY ITS NUMBERS: energy not finite, or it rose")
        keep = E[-1].sum()
    i = [0, int(np.argmin(np.abs(np.array(t) - .5))), len(t) - 1]
    assert np.allclose(np.array(t)[i], (0, .5, 1), atol=1e-9)
    np.savez(out, E=np.array(E)[i], t=np.array(t)[i], q=q, N=N, fine=fine, seed=seed, case=case)


if __name__ == "__main__":
    a = sys.argv
    main(int(a[1]), a[2], a[3], *(int(a[4]), eval(a[5]), float(a[6])) if len(a) > 4 else ())
