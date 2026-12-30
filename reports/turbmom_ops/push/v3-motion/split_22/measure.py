"""Memory on fluid paths by size of wave, for the split of version 2.2's step (../split_22.md).   python measure.py SEED V OUT [N q dt end stride ride exchange]
Needs version 10's flow_D.py.txt (645b27782) as flowD.py on the path: same flow, same seeds.  Prints no value.
At every start time r (0, .1, ..) particles sit on a grid (every stride-th point); they follow the flow (Heun, cubic splines).  At the reading times t:
  C(k;t,r) = ring mean of  u_k(r)* . FT_a[ u(X(a,t;r), t) ]      named at the earlier time, read at the later: Kaneda's average.   E(k,t) by rings at every step."""
import os
import pickle
import sys
import time

import flowD
import numpy as np
import scipy.fft as sf
from scipy.ndimage import map_coordinates, spline_filter


def main():
    a = sys.argv
    d = ["256", "0.16666666666666666", ".02", "1.2", "2", "0", "1"]
    d[: len(a) - 4] = a[4:]
    seed, V, N, q, dt, end, st, ride, ex = int(a[1]), float(a[2]), int(d[0]), *map(float, d[1:4]), int(d[4]), float(d[5]), d[6] == "1"
    f = flowD.Flow(N, q, True)
    u = f.start(seed, V)
    n, M, h = round(end / dt), N // st, 2 * np.pi / q / N
    every, read = round(0.1 / dt), {round(t / dt): t for t in (0.2, 0.4, 0.8, 1.2) if t <= end + 1e-9}
    kx = np.fft.fftfreq(M, 1 / M)
    n2 = (kx[:, None, None] ** 2 + kx[None, :, None] ** 2 + np.arange(M // 2 + 1.0)[None, None] ** 2).round().astype(int)
    w = np.where((np.arange(M // 2 + 1) == 0) | (np.arange(M // 2 + 1) == M // 2), 1.0, 2.0) * np.ones(n2.shape)
    top = (M // 2) ** 2
    ring = np.minimum(n2, top)
    rings = lambda x: np.bincount(ring.ravel(), (w * x).ravel(), top + 1)[:top]
    grid = np.stack(np.meshgrid(*(np.arange(M, dtype=np.float32) * st,) * 3, indexing="ij")).reshape(3, -1)[::-1]  # x, y, z in grid steps; the arrays run z, y, x
    idx = np.r_[0 : M // 2, N - M // 2 : N]
    small = lambda y: np.stack([y[i][np.ix_(idx, idx, np.arange(M // 2 + 1))] for i in range(3)])
    spl = lambda y: [spline_filter(b, order=3, mode="grid-wrap", output=np.float32) for b in f.phys(y)]

    def at(s, X):
        o = np.stack([map_coordinates(b, X[::-1], order=3, mode="grid-wrap", prefilter=False) for b in s])
        o[0] += ride
        return o

    def rhs(y):
        return f.rhs(y, ride) if ex else -flowD.NU * f.k2 * y * f.m

    starts, E, out, i0, ck, last = [], [], [], 0, a[3] + ".ck", time.time()
    if os.path.exists(ck):                                           # goes on, bit for bit, from the last save
        with open(ck, "rb") as h_:
            i0, u, starts, E, out = pickle.load(h_)
        print("resumed at step", i0, flush=True)
    s = spl(u)
    for i in range(i0, n + 1):
        if i > i0 and (time.time() - last > float(os.environ.get("CKSEC", 600)) or os.environ.get("STOPAT") == str(i)):
            with open(ck + ".new", "wb") as h_:
                pickle.dump((i, u, starts, E, out), h_, protocol=4)
            os.replace(ck + ".new", ck)
            last = time.time()
            if os.environ.get("STOPAT") == str(i):
                sys.exit(9)
        E.append(f.rings((np.abs(u) ** 2).sum(0) / 2))
        if i % every == 0 and i < n:
            starts.append(dict(r=i, u=small(u), X=grid.copy(), v=at(s, grid)))
        if i in read:
            for p in starts:
                if p["r"] < i:
                    uL = np.stack([sf.rfftn((b - (ride if j == 0 else 0)).reshape(M, M, M), norm="forward") for j, b in enumerate(p["v"])])
                    out.append((read[i], p["r"] * dt, rings((np.conj(p["u"]) * uL).real.sum(0) / 2), rings((np.abs(p["u"]) ** 2).sum(0) / 2)))
        if i == n:
            break
        k1 = rhs(u)
        y = u + f.R(dt / 6) * k1
        for g, c in ((dt / 2, dt / 3), (dt / 2, dt / 3), (dt, dt / 6)):
            k1 = rhs(u + f.R(g) * k1)
            y += f.R(c) * k1
        u = y
        s = spl(u)
        for p in starts:
            v1 = at(s, p["X"] + p["v"] * f.R(dt / h))
            p["X"] += (p["v"] + v1) * f.R(dt / 2 / h)
            p["v"] = at(s, p["X"])
    np.savez(a[3], E=np.array(E), t=np.array([o[0] for o in out]), r=np.array([o[1] for o in out]), C=np.array([o[2] for o in out]), E0=np.array([o[3] for o in out]), q=q, N=N, M=M, dt=dt, V=V, seed=seed)

    if os.path.exists(ck):
        os.remove(ck)


if __name__ == "__main__":
    main()
