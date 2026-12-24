"""Exploration, screen-grade, paper only, no data: does "the pieces of a broken eddy start round" survive rotation?
Page: reports/turbmom_ops/ideas/v2_round_pieces.md.  Earlier work on the same assumption without rotation: first_principles/lineD_theory/REPORT.md.
Exact: every wave in uniform shear S with frame rotation W is stretched, tilted and turned by the linear equations (pressure included).
Assumption, in words: an eddy that breaks up hands its energy to pieces without any preferred direction; all eddies break at one rate s.  Then the stresses are the
linear response to an isotropic start, averaged over ages with the weight exp(-z b), z = (s + growth rate)/S.  z is NOT known: everything is shown for a range of it.
R = -2W/S (0: none; -1/2: strongest help; -1: the turning cancels the shear's own rotation).
Demands written before the run, to hold at EVERY z from 0.2 to 3: (1) no shear: rotation alone leaves a round state round and its energy unchanged (exact).  (2) the energy
balance is met by the numbers (exact).  (3) the stress -uv/q^2 at R = -1/2 is above that at 0.  (4) at R = +1/2 and at -3/2 it is below that at 0.
(3) and (4) are what linear stability says of rotating shear (growth only for -1 < R < 0); a "no" at any z kills the assumption with one rate.
Shown, no demand: R = -1 against 0, and whether the largest stress over z still picks one z when there is rotation."""
import os
from multiprocessing import Pool

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402


def response(S, W, nmu, nph, db, bmax):
    """ages b and the stresses R_ij(b)/q0^2 of an isotropic start; exact Kelvin waves, RK4"""
    mu, wm = np.polynomial.legendre.leggauss(nmu)
    ph = 2 * np.pi * (np.arange(nph) + 0.5) / nph
    mu, ph = (a.ravel() for a in np.meshgrid(mu, ph, indexing="ij"))
    wt = np.repeat(wm, nph) / (2 * nph)
    s = np.sqrt(1 - mu ** 2)
    k0 = np.array([mu, s * np.cos(ph), s * np.sin(ph)])
    a = np.array([-s, mu * np.cos(ph), mu * np.sin(ph)])
    c = np.array([0 * ph, -np.sin(ph), np.cos(ph)])
    u = np.stack([a, c], 1) / np.sqrt(2)

    def f(b, u):
        k = k0.copy()
        k[1] = k0[1] - S * b * k0[0]
        raw = np.array([(2 * W - S) * u[1], -2 * W * u[0], 0 * u[0]])
        return raw + k[:, None] * (S * k[0] * u[1] - (k[:, None] * raw).sum(0)) / (k ** 2).sum(0)

    n = int(round(bmax / db))
    out = np.empty((n + 1, 4))
    for i in range(n + 1):
        out[i] = [(wt * (u[p] * u[q]).sum(0)).sum() for p, q in ((0, 0), (1, 1), (2, 2), (0, 1))]
        b = i * db
        k1 = f(b, u)
        k2 = f(b + db / 2, u + db / 2 * k1)
        k3 = f(b + db / 2, u + db / 2 * k2)
        u = u + db / 6 * (k1 + 2 * k2 + 2 * k3 + f(b + db, u + db * k3))
    return np.arange(n + 1) * db, out


def aged(b, r, z):
    w = np.exp(-z * b)
    w[0] /= 2
    m = (w[:, None] * r).sum(0)
    return m / m[:3].sum()


Z = np.array([0.2, 0.3, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0])
Rs = (1.0, 0.5, 0.0, -0.25, -0.5, -0.75, -1.0, -1.5, -2.0)


def case(R):
    """first run (one window of 40 ages for all, unresolved counted as a miss) corrected: longer window where the growth is slow, exact limit where it is exponential"""
    limit = 2 * np.sqrt(max(-R * (R + 1), 0))
    age = 40 if limit else 90
    grids = [response(1.0, -R / 2, *g) for g in ((40, 40, 0.06, age), (64, 64, 0.04, age))]
    b, r = grids[1]
    q = r[:, :3].sum(1)
    n = int(10 / 0.04)
    bal = np.abs((q[2:] - q[:-2]) / (b[2:] - b[:-2]) + 2 * r[1:-1, 3])[:n].max() / q[:n].max()
    out, err = [], 0
    for z in Z:
        if z <= limit * 1.0001:
            out.append(np.nan)
            continue
        lo, hi, short = aged(*grids[0], z), aged(b, r, z), aged(b[: int(0.8 * len(b))], r[: int(0.8 * len(b))], z)
        err = max(err, np.abs(lo - hi).max(), np.abs(short - hi).max())
        out.append(-hi[3])
    return np.array(out), bal, err


def verdict(c):
    return "holds at every z" if c.all() else "FAILS at z = " + ", ".join("%g" % z for z in Z[~c])


if __name__ == "__main__":
    b, r = response(0.0, 0.7, 24, 24, 0.02, 10)
    print("(1) rotation alone: any stress changes by less than 1e-8:", bool(np.abs(r - r[0]).max() < 1e-8))
    with Pool(4) as pool:
        res = dict(zip(Rs, pool.map(case, Rs, chunksize=1)))
    T = {R: v[0] for R, v in res.items()}
    print("(2) energy balance, largest error: %.4f;  largest change of any stress over q^2 with a finer grid or a shorter window: %.4f" % (max(v[1] for v in res.values()), max(v[2] for v in res.values())))
    print("-uv/q^2;  z =    ", " ".join("%6.2f" % z for z in Z), "   (nan: linear growth outruns the break-up, no steady state)")
    for R in Rs:
        print("   R = %5.2f      " % R, " ".join("%6.3f" % v for v in T[R]))
    up = np.isnan(T[-0.5]) | (T[-0.5] > T[0.0])  # no steady state = grows without limit
    print("(3) more stress at R = -1/2 than at 0:", verdict(up))
    print("(4) less at +1/2:", verdict(T[0.5] < T[0.0]), ";  less at -3/2:", verdict(T[-1.5] < T[0.0]))
    print("shown: R = -1 over R = 0:", " ".join("%5.2f" % v for v in T[-1.0] / T[0.0]))
    print("shown: z with the largest stress:", {R: (float(Z[np.nanargmax(T[R])]), "at the edge" if np.nanargmax(T[R]) in (np.flatnonzero(~np.isnan(T[R]))[0], len(Z) - 1) else "inside") for R in Rs})
