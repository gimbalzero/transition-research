"""Exploration, screen-grade: what does sound do to the shear stress?  Uniform shear S = 1, uniform density, linear inviscid motion of one size |k0| = 1, round solenoidal start, no pressure at the start.
Page with the marks, pushed before this file: reports/turbmom_ops/pieces/heat/sound.md.
With sound (speed c = 1/m):  u' = - u_y e_x - c^2 k q,  q' = k.u,  k_y(t) = k_y0 - k_x t.   Without: the usual projection."""
import numpy as np


def directions(n, na):
    z, w = np.polynomial.legendre.leggauss(n)
    a = 2 * np.pi * (np.arange(na) + 0.5) / na
    Z, A = np.meshgrid(z, a, indexing="ij")
    s = np.sqrt(1 - Z * Z)
    return np.stack([s * np.cos(A), Z, s * np.sin(A)], -1).reshape(-1, 3), (np.repeat(w, na) / (2 * na))


def run(m, n=24, na=48, dt=None, times=(2, 4, 6)):
    k0, w = directions(n, na)
    dt = dt or (0.02 if m == 0 else min(0.02, 0.12 * m))                                # fine against the sound period
    N = int(round(2 / dt)); dt = 2 / N
    X = np.zeros((len(w), 4, 3)); X[:, :3] = np.eye(3) - k0[:, :, None] * k0[:, None, :]    # columns: three unit starts; R = X X^T
    c2 = 0 if m == 0 else 1 / m ** 2

    def f(t, X):
        k = k0.copy(); k[:, 1] -= k[:, 0] * t
        D = np.zeros_like(X)
        D[:, 0] = -X[:, 1]
        if m == 0:
            D[:, :3] += 2 * (k * k[:, :1] / (k * k).sum(1)[:, None])[:, :, None] * X[:, 1:2]
        else:
            D[:, :3] -= c2 * k[:, :, None] * X[:, 3:4]
            D[:, 3] = np.einsum("nk,nkj->nj", k, X[:, :3])
        return D
    out, t = [], 0.0
    for T in times:
        for _ in range(N):
            a = f(t, X); b = f(t + dt / 2, X + dt / 2 * a); c = f(t + dt / 2, X + dt / 2 * b); d = f(t + dt, X + dt * c)
            X = X + dt / 6 * (a + 2 * b + 2 * c + d); t += dt
        R = np.einsum("n,nij,nkj->ik", w, X, X)
        out.append((-R[0, 1], (R[0, 0] + R[1, 1] + R[2, 2]) / 2))
    return np.array(out)


if __name__ == "__main__":
    ref, ref2 = run(0), run(0, 40, 80, 0.01)
    print("without sound: -uv %s, energy %s at St 2, 4, 6; finer directions change them by %.2f%%" % (ref2[:, 0].round(4), ref2[:, 1].round(4), 100 * np.abs(ref / ref2 - 1).max()))
    tiny = run(0.01) / ref - 1
    print("(0) m = 0.01 against none: worst %.3f%%:" % (100 * np.abs(tiny).max()), "holds" if np.abs(tiny).max() < 1e-3 else "FAILS")
    ms, D = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6], []
    for m in ms:
        d = 100 * (run(m) / ref - 1); D.append(d)
        print("m %.2f  change of stress at St 2, 4, 6: %+6.2f %+6.2f %+6.2f %%   of energy: %+6.2f %+6.2f %+6.2f %%" % ((m,) + tuple(d[:, 0]) + tuple(d[:, 1])))
    D = np.array(D)
    p = np.polyfit(np.log(ms[:4]), np.log(np.abs(D[:4, :, 0])), 1)[0]
    print("power of m, 0.05 to 0.2:", p.round(2))
    fine = max(np.abs(run(m, 40, 80, 0.06 * m) / run(0, 40, 80, 0.01) - 1 - D[ms.index(m)] / 100).max() for m in (0.2, 0.5))
    print("finer directions and half the step move the changes by at most %.2f%%" % (100 * fine))
    for name, lo, hi, lim in (("Mach 1.5", 0.1, 0.25, 1.0), ("Mach 3.0", 0.15, 0.5, 2.3)):
        s = np.abs(D[[i for i, m in enumerate(ms) if lo <= m <= hi], :, 0]).max(1)
        print("%s, m %.2f to %.2f: change of stress %.2f to %.2f%%, limit %.1f%%:" % (name, lo, hi, s.min(), s.max(), lim), "may be left out" if s.max() < lim else "open" if s.min() < lim else "too large")
