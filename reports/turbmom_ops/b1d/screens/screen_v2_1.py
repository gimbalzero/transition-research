"""Screen S-V2-1 (screen-grade). Plan and lines: ../screen_v2_1_plan.md (they replace section 6 of ../../ideas/v2_foundation.md).

Exact linear theory of homogeneous turbulence with axial shear S = dU_z/dr, azimuthal shear A = r d(V/r)/dr and rotation
Omega = V/r; isotropic start; exponential lifetime T = 0.38 k/eps. Axes (1, 2, 3) = (z, r, theta), times in units of T.
Each mode obeys, exactly, dw/dt = -2 Omega k1 e, de/dt = [(A + 2 Omega) k1 - S k3] w/k^2, with w = k^2 u_r, e = k3 u_z - k1 u_theta
and k2 = k2(0) - (S k1 + A k3) t (validation/turbmom_v2_foundation_identities.py, E8).

    python screen_v2_1.py          self-tests and the A = 0 control
    python screen_v2_1.py --run    the screen (only after the judge has checked the plan)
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
SRDT = (0.969, 0.974, 1.147, 1.655, 1.217)             # rdt.out, c = 0.38, average cut at 6 lifetimes
JUDGE24 = (0.990, 1.040, 1.538, 3.644, 3.015)          # judge/v2_foundation_derivation.md, cut at 24
SETTINGS = {"base": (48, 128, 1.0, 1), "fine": (96, 256, 0.5, 1), "long": (48, 128, 1.0, 2)}
XS = np.arange(-1.0, 3.01, 0.25)
TOL, TCAP = 1e-3, 600.0


def stress(S, Om, A, setting, tcut=None):
    """Lifetime-weighted stress (11, 22, 33, 12, 13, 23) and the horizon used."""
    nmu, nph, dtf, more = SETTINGS[setting]
    G = np.hypot(S, A)
    c, s = (S / G, A / G) if G > 0 else (1.0, 0.0)
    x, w = np.polynomial.legendre.leggauss(2 * nmu)
    x, w = x[nmu:], w[nmu:]                            # k and -k carry the same stress
    ph = (np.arange(nph) + 0.5) * 2 * np.pi / nph
    M, P = np.meshgrid(x**3, ph, indexing="ij")        # polar axis along the mean gradient: resolves the modes that never turn
    W = np.repeat((3 * w * x**2)[:, None], nph, 1).ravel()
    W = W / W.sum()
    kg, r = M.ravel(), np.sqrt(1 - M.ravel()**2)
    k2, kt = r * np.cos(P.ravel()), r * np.sin(P.ravel())
    k1, k3 = c * kg - s * kt, s * kg + c * kt
    h2 = k1**2 + k3**2
    turn, B, D = G * kg, (A + 2 * Om) * k1 - S * k3, -2 * Om * k1
    h = np.sqrt(h2)
    wv, et = np.stack([h, 0 * h]), np.stack([0 * h, h])

    def st(t):
        q2 = k2 - turn * t
        v = wv / (h2 + q2**2)
        u1, u3 = (k3 * et - k1 * q2 * v) / h2, (-k1 * et - k3 * q2 * v) / h2
        return np.array([(W * (a * b).sum(0)).sum() for a, b in ((u1, u1), (v, v), (u3, u3), (u1, v), (u1, u3), (v, u3))])

    dt = dtf * min(0.04, 0.5 / max(2 * abs(Om), abs(S), abs(A), 1))
    acc, st0, t, old = np.zeros(6), st(0.0), 0.0, None
    end = tcut if tcut else 8.0
    while True:
        nt = max(1, int(np.ceil((end - t) / dt - 1e-9)))
        d = (end - t) / nt
        for _ in range(nt):
            i0, im, i1 = (B / (h2 + (k2 - turn * (t + f * d))**2) for f in (0, 0.5, 1))
            a1, b1 = D * et, i0 * wv
            a2, b2 = D * (et + d / 2 * b1), im * (wv + d / 2 * a1)
            a3, b3 = D * (et + d / 2 * b2), im * (wv + d / 2 * a2)
            a4, b4 = D * (et + d * b3), i1 * (wv + d * a3)
            wv, et = wv + d / 6 * (a1 + 2 * a2 + 2 * a3 + a4), et + d / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
            sn = st(t + d)
            acc += d / 2 * (st0 * np.exp(-t) + sn * np.exp(-t - d))
            st0, t = sn, t + d
        if tcut:
            return acc, t
        size = np.sqrt(np.array([acc[0]**2, acc[1]**2, acc[2]**2, acc[0] * acc[1], acc[0] * acc[2], acc[1] * acc[2]]))
        done = old is not None and (abs(acc - old) < TOL * size).all()
        if done or t >= TCAP:
            if more == 1 or not done:
                return acc, (t if done else np.inf)
            tcut, end = more * t, more * t             # "long": go on to twice the horizon that satisfied the test
        else:
            old, end = acc.copy(), 1.5 * t


def job(a):
    return stress(*a)


def ratios(R, R0):
    return (R[3] / R[1]) / (R0[3] / R0[1]), abs(R[4] / R[3])


def bisect(S, Om, lo, hi, setting, n):
    for _ in range(n):
        m = 0.5 * (lo + hi)
        lo, hi = (m, hi) if stress(S, Om, m * Om, setting)[0][5] > 0 else (lo, m)
    return 0.5 * (lo + hi)


def scan(a):
    S, Om, x = a
    return stress(S, Om, x * Om, "base")[0][5]


def refine(a):
    """A root at one setting, inside a bracket; None if the bracket has no falling root there."""
    S, Om, lo, hi, setting, n = a
    if not stress(S, Om, lo * Om, setting)[0][5] > 0 >= stress(S, Om, hi * Om, setting)[0][5]:
        return None
    x = bisect(S, Om, lo, hi, setting, n)
    return (x,) + stress(S, Om, x * Om, setting)


def selftest(pool):
    R1, R2, R3, R4 = pool.map(job, [(1.25, 0.0, 0.0, "base"), (1.0, 0.0, 0.75, "base"), (0.0, 0.0, 1.25, "base"),
                                    (0.0, 1.3, 0.0, "base")], 1)
    R1, R2, R3, R4 = R1[0], R2[0], R3[0], R4[0]
    c, s = 0.8, 0.6
    turned = np.array([c * c * R1[0] + s * s * R1[2], R1[1], s * s * R1[0] + c * c * R1[2], c * R1[3],
                       c * s * (R1[0] - R1[2]), s * R1[3]])
    print("self-test: two shears equal one turned shear:", abs(R2 - turned).max() < 1e-3 * R1[0])
    print("self-test: A alone equals S alone, relabelled:", abs(R3 - R1[[2, 1, 0, 5, 4, 3]]).max() < 1e-3 * R1[0])
    print("self-test: rotation alone leaves isotropic turbulence unchanged:", abs(R4 - [1 / 3, 1 / 3, 1 / 3, 0, 0, 0]).max()
          < 1e-3 * R4[0] * 3 if abs(R4[0] - 2 / 3) > 1e-2 else abs(R4 - np.array([2, 2, 2, 0, 0, 0]) / 3).max() < 1e-3)


def reference(pool, setting):
    return [r[0] for r in pool.map(job, [(C * STAU[n], 0.0, 0.0, setting) for n in range(5)], 1)]


def control(pool):
    keys = [(n, s, t) for n in range(5) for s, t in (("base", 6.0), ("base", 24.0), ("base", None), ("fine", None), ("long", None))]
    keys.sort(key=lambda k: k[1] != "fine")
    A0 = dict(zip(keys, pool.map(job, [(C * STAU[n], C * OMTAU[n], 0.0, s, t) for n, s, t in keys], 1)))
    R0 = dict(zip(keys, pool.map(job, [(C * STAU[n], 0.0, 0.0, s, t) for n, s, t in keys], 1)))
    print("control, A = 0: F at a cut of 6 (S-RDT printed), at 24 (judge), and converged in horizon at three settings; |tz/rz|")
    ok = conv = True
    for n in range(5):
        F = {k[1:]: ratios(A0[k][0], R0[k][0]) for k in keys if k[0] == n}
        v = [F[s, None][0] for s in SETTINGS]
        ok &= abs(F["base", 6.0][0] - SRDT[n]) < 6e-4 and abs(F["base", 24.0][0] - JUDGE24[n]) < 6e-3 * JUDGE24[n]
        c = max(abs(x - v[0]) for x in v) < 0.02 * v[0] and all(np.isfinite(A0[n, s, None][1]) for s in SETTINGS)
        conv &= c
        print(f"  N {N[n]:<4} cut 6: {F['base', 6.0][0]:.3f} ({SRDT[n]})  cut 24: {F['base', 24.0][0]:.3f} ({JUDGE24[n]})  converged: "
              + " ".join(f"{x:.3f}" for x in v) + f"  horizon {A0[n, 'base', None][1]:.0f}  |tz/rz| {F['base', None][1]:.3f}"
              + ("" if c else "  NOT CONVERGED"))
    print("code check against both truncated sets:", "PASS" if ok else "FAIL")
    print("converged within 2% at every N:", conv)


def run(pool):
    pts = [(n, x) for n in range(4, -1, -1) for x in XS]
    g = dict(zip(pts, pool.map(scan, [(C * STAU[n], C * OMTAU[n], x) for n, x in pts], 1)))
    br = [(n, XS[i], XS[i + 1]) for n in range(5) for i in range(len(XS) - 1) if g[n, XS[i]] > 0 >= g[n, XS[i + 1]]]
    base = pool.map(refine, [(C * STAU[n], C * OMTAU[n], a, b, "base", 9) for n, a, b in br], 1)
    keys = [(j, s) for s in ("fine", "long") for j in range(len(br))]
    rest = dict(zip(keys, pool.map(refine, [(C * STAU[br[j][0]], C * OMTAU[br[j][0]], base[j][0] - 0.03, base[j][0] + 0.03, s, 5)
                                            for j, s in keys], 1)))
    R0 = {s: reference(pool, s) for s in SETTINGS}
    A0 = [r[0] for r in pool.map(job, [(C * STAU[n], C * OMTAU[n], 0.0, "base") for n in range(5)], 1)]
    out = {n: [] for n in range(5)}
    for n in range(5):
        print(f"N {N[n]:<4} signs of <u_r u_theta>, A/Omega -1 to 3: " + "".join("+" if g[n, x] > 0 else "-" for x in XS)
              + "   A = 0: F %.3f |tz/rz| %.3f" % ratios(A0[n], R0["base"][n]))
        for j, (m, _, _) in enumerate(br):
            if m != n:
                continue
            row = []
            for s, r in (("base", base[j]), ("fine", rest[j, "fine"]), ("long", rest[j, "long"])):
                if r is None or not np.isfinite(r[2]):
                    row.append(None)
                    print(f"   root {j} {s}: none or no finite horizon")
                    continue
                F, tz = ratios(r[1], R0[s][n])
                row.append((1 + r[0], F, tz))
                print(f"   root {j} {s}: p {1 + r[0]:.3f} (sim {DATA_P[n]})  F {F:.3f} (data {DATA_F[n]}, ratio {F / DATA_F[n]:.2f})  "
                      f"|tz/rz| {tz:.3f}  horizon {r[2]:.0f}")
            out[n].append(row)

    def status(n, i, good):
        """holds, fails or undecided at one N. With several roots it holds only if it holds for each."""
        if not out[n]:
            return "fails"
        res = []
        for row in out[n]:
            if any(x is None for x in row):
                res.append("undecided")
                continue
            v = [x[i] for x in row]
            if not any(good(x) for x in v):
                res.append("fails")
            else:
                res.append("holds" if all(good(x) for x in v) and max(abs(x - v[0]) for x in v) < 0.02 * abs(v[0]) else "undecided")
        return "holds" if all(x == "holds" for x in res) else "fails" if all(x == "fails" for x in res) else "undecided"

    def both(v):
        return "holds" if all(x == "holds" for x in v) else "fails" if "fails" in v else "undecided"

    L1 = [status(n, 0, lambda p, n=n: abs(p - DATA_P[n]) <= 0.15) for n in (1, 2, 3)]
    L2 = [status(n, 1, lambda F, n=n: 0.74 <= F / DATA_F[n] <= 1.35) for n in range(5)]
    L3 = [status(n, 2, lambda z: z <= 0.5) for n in (1, 2)]
    print("L1 (N 0.5, 1, 2):", L1, both(L1), "\nL2 (all N):", L2, both(L2), "\nL3 (N 0.5, 1):", L3, both(L3))
    print("L3 separates from A = 0:", all(ratios(A0[n], R0["base"][n])[1] > 0.5 for n in (1, 2)))


if __name__ == "__main__":
    with Pool(4) as pool:
        run(pool) if "--run" in sys.argv else (selftest(pool), control(pool))
