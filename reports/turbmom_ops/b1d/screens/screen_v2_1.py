"""Screen S-V2-1 (screen-grade). Plan and lines: ../../ideas/v2_foundation.md section 6; additions in ../screen_v2_1_plan.md.
S-RDT (ideas/inventor/2026-12-22_stabilised_scripts/rdt.py) with the azimuthal mean shear A = r d(V/r)/dr added.
Axes (1, 2, 3) = (z, r, theta). Times in units of the eddy lifetime T = 0.38 k/eps.

    python screen_v2_1.py          control only: A = 0 against S-RDT's printed values, and the numerical checks at A = 0
    python screen_v2_1.py --run    the screen (only after the judge's ruling)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
from multiprocessing import Pool

import numpy as np

C = 0.38
N = (0.25, 0.5, 1, 2, 4)
OMTAU = (1.0, 1.7, 3.4, 9.5, 22.1)
STAU = (4.4, 4.9, 5.9, 8.4, 9.9)
DATA_F = (0.86, 0.71, 0.51, 0.26, 0.21)
DATA_P = (2.02, 2.02, 1.87, 1.61, 1.38)
SRDT = ((0.969, 0.67, 1.01, 1.04), (0.974, 0.74, 1.10, 1.13), (1.147, 0.88, 1.80, 1.57), (1.655, 1.20, 27.26, 16.47),
        (1.217, 1.39, 851.78, 699.94))                 # rdt.out, c = 0.38: F, uv0/vv0, uv ratio, vv ratio
SETTINGS = {"base": (96, 128, 1.0, 6.0), "fine": (192, 256, 0.5, 6.0), "long": (96, 128, 1.0, 12.0)}
XS = np.arange(-1.0, 3.01, 0.25)                       # A/Omega scanned for roots


def rhs(k1, q2, k3, U, S, Om, A):
    """du/dt of each mode with its exact pressure; q2 is the radial wave number at that instant."""
    p = (2 * (S * k1 + A * k3) * U[1] + 2 * Om * (k3 * U[1] - q2 * U[2])) / (k1**2 + q2**2 + k3**2)
    return np.stack([-S * U[1] + k1 * p, 2 * Om * U[2] + q2 * p, -(2 * Om + A) * U[1] + k3 * p])


def stress(S, Om, A, setting):
    """Lifetime-weighted stress (six components 11, 22, 33, 12, 13, 23) from an isotropic start."""
    nmu, nph, dtf, tmax = SETTINGS[setting]
    mu, w = np.polynomial.legendre.leggauss(nmu)
    ph = (np.arange(nph) + 0.5) * 2 * np.pi / nph
    M, P = np.meshgrid(mu**3, ph, indexing="ij")
    W = np.repeat((3 * w * mu**2)[:, None], nph, 1).ravel()
    W = W / W.sum()
    k1 = M.ravel()
    r = np.sqrt(1 - k1**2)
    k2, k3 = r * np.cos(P.ravel()), r * np.sin(P.ravel())
    K = np.stack([k1, k2, k3])
    a = np.stack([0 * k1, k3, -k2])
    a = a / np.sqrt((a**2).sum(0))
    b = np.cross(K, a, axis=0)
    U = np.stack([a, b], 1)                            # (component, polarisation, direction)
    turn = S * k1 + A * k3

    def f(t, U):
        return rhs(k1, k2 - turn * t, k3, U, S, Om, A)

    def st(U):
        return np.array([(W * (U[i] * U[j]).sum(0)).sum() for i, j in ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))])

    dt = dtf * min(0.04, 0.5 / max(2 * abs(Om), abs(S), abs(A), 1))
    nt = int(np.ceil(tmax / dt))
    dt = tmax / nt
    acc, s = 0.0, st(U)
    for i in range(nt):
        t = i * dt
        g1 = f(t, U)
        g2 = f(t + dt / 2, U + dt / 2 * g1)
        g3 = f(t + dt / 2, U + dt / 2 * g2)
        g4 = f(t + dt, U + dt * g3)
        U = U + dt / 6 * (g1 + 2 * g2 + 2 * g3 + g4)
        sn = st(U)
        acc = acc + dt / 2 * (s * np.exp(-t) + sn * np.exp(-t - dt))
        s = sn
    return acc


def job(a):
    return stress(*a)


def ratios(R, R0):
    return (R[3] / R[1]) / (R0[3] / R0[1]), abs(R[4] / R[3])


def solve_A(a):
    """Roots of <u_r u_theta> = 0 in A/Omega; takes the smallest at which the stress falls as A rises."""
    S, Om, setting, guess = a
    if guess is not None:                              # fine grid: confirm the base root inside +-0.05
        lo, hi = guess - 0.05, guess + 0.05
        if stress(S, Om, lo * Om, setting)[5] > 0 >= stress(S, Om, hi * Om, setting)[5]:
            for _ in range(7):
                m = 0.5 * (lo + hi)
                lo, hi = (m, hi) if stress(S, Om, m * Om, setting)[5] > 0 else (lo, m)
            return [0.5 * (lo + hi)], "near base root", stress(S, Om, 0.5 * (lo + hi) * Om, setting)
    g = [stress(S, Om, x * Om, setting)[5] for x in XS]
    roots = []
    for i in range(len(XS) - 1):
        if g[i] > 0 >= g[i + 1]:
            lo, hi = XS[i], XS[i + 1]
            for _ in range(12):
                m = 0.5 * (lo + hi)
                if stress(S, Om, m * Om, setting)[5] > 0:
                    lo = m
                else:
                    hi = m
            roots.append(0.5 * (lo + hi))
    signs = "".join("+" if v > 0 else "-" for v in g)
    if not roots:
        return None, signs, None
    return roots, signs, stress(S, Om, roots[0] * Om, setting)


def selftest(pool):
    """The A terms, with no pipe number: the mode equation against its matrix form, and two exact equivalences."""
    rng = np.random.default_rng(0)
    worst = 0.0
    for _ in range(200):
        S, Om, A = rng.normal(size=3)
        k, u = rng.normal(size=3), rng.normal(size=3)
        u -= k * (k @ u) / (k @ k)
        G = np.zeros((3, 3))
        G[0, 1], G[2, 1] = S, A
        cor = 2 * Om * np.cross([1.0, 0, 0], u)
        want = -G @ u - cor + k * (k @ (2 * G @ u + cor)) / (k @ k)
        worst = max(worst, abs(rhs(k[0], k[1], k[2], u, S, Om, A) - want).max())
    print("self-test: mode equation against its matrix form, worst difference below 1e-12:", worst < 1e-12)
    R1, R2, R3 = pool.map(job, [(1.25, 0.0, 0.0, "base"), (1.0, 0.0, 0.75, "base"), (0.0, 0.0, 1.25, "base")], 1)
    c, s_ = 0.8, 0.6                                   # shear (1, 0.75) is shear 1.25 along the direction (0.8, 0.6)
    turned = np.array([c * c * R1[0] + s_ * s_ * R1[2], R1[1], s_ * s_ * R1[0] + c * c * R1[2], c * R1[3],
                       c * s_ * (R1[0] - R1[2]), s_ * R1[3]])
    only = np.array([R1[2], R1[1], R1[0], 0, 0, R1[3]])
    print("self-test: two shears equal one turned shear, within 0.1%:", abs(R2 - turned).max() < 1e-3 * R1[0])
    print("self-test: A alone equals S alone, relabelled, within 0.1%:", abs(R3 - only).max() < 1e-3 * R1[0])


def control(pool):
    keys = [(n, s) for s in SETTINGS for n in range(5)]
    R = dict(zip(keys, pool.map(job, [(C * STAU[n], C * OMTAU[n], 0.0, s) for n, s in keys], 1)))
    R0 = dict(zip(keys, pool.map(job, [(C * STAU[n], 0.0, 0.0, s) for n, s in keys], 1)))
    ok = True
    print("control: A = 0 against S-RDT's printed values (F, uv0/vv0, uv ratio, vv ratio)")
    for n in range(5):
        a, a0 = R[n, "base"], R0[n, "base"]
        got = (ratios(a, a0)[0], -a0[3] / a0[1], a[3] / a0[3], a[1] / a0[1])
        same = all(abs(g - w) <= 0.51 * 10.0**-d for g, w, d in zip(got, SRDT[n], (3, 2, 2, 2)))
        ok &= same
        print(f"  N {N[n]:<4} " + " ".join(f"{g:.3f}/{w:g}" for g, w in zip(got, SRDT[n])), "same" if same else "DIFFERENT")
    print("control:", "PASS" if ok else "FAIL")
    print("numerics at A = 0: change of F against base")
    for n in range(5):
        F = {s: ratios(R[n, s], R0[n, s])[0] for s in SETTINGS}
        print(f"  N {N[n]:<4} fine {F['fine'] / F['base'] - 1:+.2%}  long {F['long'] / F['base'] - 1:+.2%}")


def run(pool):
    keys = [(n, s) for s in ("long", "base") for n in range(4, -1, -1)]
    sol = dict(zip(keys, pool.map(solve_A, [(C * STAU[n], C * OMTAU[n], s, None) for n, s in keys], 1)))
    fine = [(n, "fine") for n in range(4, -1, -1)]
    sol.update(zip(fine, pool.map(solve_A, [(C * STAU[n], C * OMTAU[n], "fine", (sol[n, "base"][0] or [None])[0])
                                            for n, _ in fine], 1)))
    keys += fine
    R0 = dict(zip(keys, pool.map(job, [(C * STAU[n], 0.0, 0.0, s) for n, s in keys], 1)))
    res = {}
    for n in range(5):
        for s in SETTINGS:
            roots, signs, R = sol[n, s]
            if roots is None:
                print(f"N {N[n]:<4} {s}: no root; signs of <u_r u_theta> over A/Omega -1..3: {signs}")
                continue
            F, tz = ratios(R, R0[n, s])
            res[n, s] = (1 + roots[0], F, tz)
            print(f"N {N[n]:<4} {s}: p {1 + roots[0]:.3f} (sim {DATA_P[n]})  F {F:.3f} (data {DATA_F[n]}, ratio "
                  f"{F / DATA_F[n]:.2f})  |tz/rz| {tz:.3f}  roots {np.round(roots, 3)}  signs {signs}")

    def status(n, i, good):
        """holds / outside / undecided: undecided if missing, moved by 2% or more and not outside at every setting."""
        v = [res.get((n, s)) for s in SETTINGS]
        if any(x is None for x in v):
            return "no root" if all(x is None for x in v) else "undecided"
        v = [x[i] for x in v]
        if not any(good(x) for x in v):
            return "outside"
        small = max(abs(x - v[0]) for x in v) < 0.02 * abs(v[0])
        return "holds" if small and all(good(x) for x in v) else "undecided"

    L1 = [status(n, 0, lambda p, n=n: abs(p - DATA_P[n]) <= 0.35) for n in range(4)]
    L2 = [status(n, 1, lambda F, n=n: 0.74 <= F / DATA_F[n] <= 1.35) for n in range(5)]
    L3 = [status(n, 2, lambda z: z <= 0.5) for n in (1, 2)]
    print("L1", L1, "\nL2", L2, "\nL3", L3)
    held = L1.count("holds") >= 3 and L2.count("holds") == 5 and L3.count("holds") == 2
    dead = all(L2[n] in ("outside", "no root") for n in (1, 2))
    print("VERDICT:", "all three lines hold" if held else "killed" if dead else "undecided")


if __name__ == "__main__":
    with Pool(4) as pool:
        run(pool) if "--run" in sys.argv else (selftest(pool), control(pool))
