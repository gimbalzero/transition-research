"""Written from the rejected form of the ASBM page (reading R4: F = Ce (3 fd)^(1/6) with constant C_T, C_P fails the report's fig. 5.1). The model is dropped; no value here is a result.

Second 1-D code of the ASBM column (src/turbmom/b1d_asbm_second.py): its checks and the off-row cases.

No scored row is solved, compared or printed. The cases are reports/turbmom_ops/b1d/asbm_cases.json; a copy of
their inputs is written here because that file lives on the first code's branch, and each is checked against
reports/turbmom_ops/b1d/frozen_inputs.json before it is solved.

A. the constitutive law alone (no flow solved); B. manufactured solutions, observed order; C. every off-row case on
a sequence of meshes; D. a second start on the coarsest mesh.

Run: OMP_NUM_THREADS=1 python validation/turbmom_b1d_asbm_second.py
"""
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np
from scipy.special import i0, i1, k0, k1

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from turbmom import b1d_asbm_second as A2                                                    # noqa: E402

CASES = [
    ("channel", "channel", {"Re_tau": 700}, ["Ub_plus"]),
    ("open_channel", "open_channel", {"Re_b": 25000}, ["Ub_plus"]),
    ("pipe", "pipe", {"Re_b": 60000}, ["lambda"]),
    ("annulus", "annulus_axial", {"alpha": 0.3, "R_b": 8000}, ["Cf_inner", "Cf_outer"]),
    ("couette", "couette", {"Re_c": 15000}, ["Cf"]),
    ("cp_kkh", "cp_kkh", {"Uw_delta_over_nu": 2400, "minus_dP_dx_delta_over_rhoUw2": 0.0025},
     ["Retau_fixed", "Retau_moving"]),
    ("cp_cpqs", "cp_cpqs", {"Re_Uw_h_over_nu": 9000, "P": 0.0035}, ["Retau_fpg"]),
    ("cp_corenflos", "cp_corenflos", {"Re_q": 5500, "Re_w": 5000}, ["Retau_fixed", "Retau_moving"]),
    ("cp_cheng", "cp_cheng", {"Re": 5000}, ["Retau_top"]),
    ("rotating_channel", "rotating_channel", {"Re_b": 20000, "Ro": 0.6}, ["Retau_unstable", "Retau_stable"]),
    ("curved_channel", "curved_channel", {"Re_b": 60000, "r_c_over_H": 8}, ["Cf_convex", "Cf_concave"]),
    ("injection", "injection", {"Re_m": 6000, "v0_over_Um": 0.005}, ["Cf_blown", "Cf_suction"]),
]
LEVELS = (12, 24, 48, 96, 192)          # elements per half layer (per layer where it has one wall), order 4
ROTATING_LEVELS = (12, 24, 48, 96)      # no schedule of march() converged n=192 here
# the rotating channel again on other meshes: (elements, order) sequences, the last one is printed
PATHS = [[(12, 4), (32, 4), (64, 4)], [(12, 4), (40, 4), (80, 4)], [(12, 4), (24, 3), (48, 3)], [(12, 6), (24, 6)]]


# ----------------------------------------------------------------- A. the constitutive law

def constitutive():
    print("A. Constitutive law alone")
    rng = np.random.default_rng(3)
    n = 200
    G = np.zeros((n, 3, 3))
    G[:, 0, 1], G[:, 1, 0] = rng.normal(0, 1, n), rng.normal(0, 1, n)
    S = 0.5 * (G + A2.T(G))
    tau = 10 ** rng.uniform(-2, 3, n)
    lam, V = np.linalg.eigh(S)
    a = A2.strained_axes(lam, V, tau)
    Sa = S @ a
    den = A2.C["a0"] + 2 * np.sqrt(tau**2 * A2.tr(S @ S @ a))
    res = a - A2.I3 / 3 - tau[:, None, None] * (Sa + A2.T(Sa) - 2 / 3 * A2.tr(Sa)[:, None, None] * A2.I3) \
        / den[:, None, None]
    print(f"  eq 3.15, residual of the 3x3 form, {n} random plane states: {np.abs(res).max():.1e}")
    # eq 3.21: rapid limit of plane strain with rotation, Gamma >= |Omega|
    for Om in (0.3, -0.7):
        Gm = np.zeros((1, 3, 3))
        Gm[0, 0, 1], Gm[0, 1, 0] = 0.5 * (1 + Om), 0.5 * (1 - Om)
        ah, _ = A2.homogeneous_axes(0.5 * (Gm + A2.T(Gm)), 0.5 * (Gm - A2.T(Gm)), np.array([1e9]))
        ref = np.array([0.5 * (1 + Om), 0.5 * (1 - Om), 0.5 * np.sqrt(1 - Om**2)])
        got = np.array([ah[0, 0, 0], ah[0, 1, 1], ah[0, 0, 1]])
        print(f"  eq 3.21, Omega/Gamma = {Om:+.1f}: a11 a22 a12 = {got[0]:.5f} {got[1]:.5f} {got[2]:.5f}; "
              f"largest difference from 3.21 {np.abs(got - ref).max():.1e}")
    # log layer: homogeneous shear in a fixed frame, P/eps = -2 r12 s tau
    lo, hi = 0.5, 30.0
    for _ in range(80):
        x = 0.5 * (lo + hi)
        Gm = np.zeros((1, 3, 3))
        Gm[0, 0, 1] = 1.0
        r = A2.structure(Gm, np.zeros(3), np.array([x]), np.zeros(1))[0][0]
        lo, hi = (x, hi) if -2 * r[0, 1] * x < 0.98 else (lo, x)
    print(f"  shear at P/eps = 0.98: s tau = {x:.4f}, r12 = {r[0, 1]:.4f}, r11 r22 r33 = "
          f"{r[0, 0]:.3f} {r[1, 1]:.3f} {r[2, 2]:.3f}   (page R1: -0.147; .51 .20 .29)")
    m = 4000
    G = np.zeros((m, 3, 3))
    G[:, 0, 1] = rng.normal(0, 1, m)
    G[:, 1, 0] = np.where(rng.random(m) < 0.5, 0.0, rng.normal(0, 0.5, m))
    r, d, f, _ = A2.structure(G, np.array([0, 0, 0.6]), 10 ** rng.uniform(-1, 2, m), rng.random(m) * 0.999)
    low = [float(np.linalg.eigvalsh(t).min()) for t in (r, d, f)]
    print(f"  {m} random blocked, rotating states: trace r, d, f - 1 at most "
          f"{max(np.abs(A2.tr(t) - 1).max() for t in (r, d, f)):.1e}; smallest eigenvalue r {low[0]:.3f}, "
          f"d {low[1]:.3f}, f {low[2]:.3f}")


# ----------------------------------------------------------------- B. manufactured solutions

def manufactured(kind, nhalf):
    """Exact fields put into the equations; the integrals against the test functions are the forcing."""
    nu, U, c, z0 = 5e-4, 3.0, 0.004, np.log(3.0)
    base = dict(flow="mms", V=0.0, G=0.004, mean=None, curved=False, nu=nu)
    if kind == "planar":                 # wall at 0, natural at 1, with frame rotation
        s = dict(base, m=0, F=0.3, a=0.0, b=1.0, walls="left", uD={"l": 0.0})
        ut = np.sqrt(nu * 1.2 * U)
        L = A2.C["LP"] * nu / ut

        def ex(x):
            return (U * np.sin(1.2 * x), 1.2 * U * np.cos(1.2 * x), c * (x * (2 - x)) ** 2,
                    4 * c * x * (2 - x) * (1 - x), z0 - x * (2 - x), 2 * x - 2,
                    np.cosh((1 - x) / L) / np.cosh(1 / L), -np.sinh((1 - x) / L) / np.cosh(1 / L) / L)
    else:                                # annulus 1..2, two walls, cylindrical operator
        s = dict(base, m=1, F=0.0, a=1.0, b=2.0, walls="both", uD={"l": 0.0, "r": U * np.sin(1.2)})
        ut = np.sqrt(nu * 1.2 * U * (1 + 2 * abs(np.cos(1.2))) / 3)
        L = A2.C["LP"] * nu / ut
        AB = np.linalg.solve([[i0(1 / L), k0(1 / L)], [i0(2 / L), k0(2 / L)]], [1, 1])

        def ex(x):
            y = x - 1
            return (U * np.sin(1.2 * y), 1.2 * U * np.cos(1.2 * y), 4 * c * (y * (1 - y)) ** 2,
                    8 * c * y * (1 - y) * (1 - 2 * y), z0 - y * (1 - y), 2 * y - 1,
                    AB[0] * i0(x / L) + AB[1] * k0(x / L), (AB[0] * i1(x / L) - AB[1] * k1(x / L)) / L)
    s["ut0"] = ut
    P = A2.Problem(s, nhalf)
    m, nn = P.mesh, P.nn
    xi, w = np.polynomial.legendre.leggauss(30)
    B, D = A2.lagrange(m.ref, xi)
    T = np.zeros(P.N)
    L2 = (A2.C["LP"] * nu / ut) ** 2
    for e in range(m.ne):
        x = m.br[e] + 0.5 * (xi + 1) * m.he[e]
        wt = 0.5 * w * m.he[e] * x ** s["m"]
        u, du, k, dk, z, dz, phi, dphi = ex(x)
        v = P.law(np.array([u, du, k, dk, z, dz, phi]), s["G"], x)[0]
        for eq, (F, Sq) in enumerate([(v[0], v[1]), (v[2], v[3]), (v[4], v[5]), (L2 * dphi, phi)]):
            T[eq * nn + m.conn[e]] += (wt * F) @ (D * 2 / m.he[e]) + (wt * Sq) @ B
    for end, node in P.walls:            # the momentum residual of a wall node is the wall stress
        x = s["a"] if end == "l" else s["b"]
        T[node] -= (-1 if end == "l" else 1) * x ** s["m"] * nu * ex(x)[1]
    P.forcing = T
    u, du, k, dk, z, dz, phi, _ = ex(m.x)
    y = P.march(np.concatenate([u, k, z, phi, [s["G"], ut]]), 1e12, 1.0)[0]
    return (np.abs(y[:nn] - u).max() / np.abs(u).max(), np.abs(y[nn:2 * nn] - k).max() / k.max(),
            np.abs(y[2 * nn:3 * nn] - z).max(), abs(y[-1] / ut - 1))


def manufactured_report():
    print("\nB. Manufactured solutions, order 4 elements: largest nodal errors (u, k relative; ln w2, w2 at the walls "
          "included; u_tau relative) and observed order")
    for kind in ("planar", "annulus"):
        prev = None
        for n in (4, 8, 16, 32):
            e = manufactured(kind, n)
            order = "" if prev is None else "  order " + " ".join(f"{np.log2(a / b):.1f}" for a, b in zip(prev, e[:3]))
            print(f"  {kind:8s} n={n:<3d} u {e[0]:.1e}  k {e[1]:.1e}  ln w2 {e[2]:.1e}  u_tau "
                  f"{'< 1e-12' if e[3] < 1e-12 else format(e[3], '.1e')}{order}")
            prev = e


# ----------------------------------------------------------------- C, D. the off-row cases

def shear_jumps(P, y):
    """Places where the mean shear changes by more than 1 (units u_b/h) between neighbouring quadrature points."""
    s = P.point_inputs(y)[1]
    big = np.abs(np.diff(s)) > 1.0
    inner = (P.mesh.xq.ravel()[1:] > 1.0) & (P.mesh.xq.ravel()[1:] < 1.9)
    return int(np.sum(big & inner))


def run_case(case):
    name, flow, inputs, names = case
    A2.check_not_frozen(flow, inputs)
    setup = A2.flow_setup(flow, inputs)
    lines = [f"  {name}: {json.dumps(inputs)}"]
    prev, values, first = None, [], None
    for n in (ROTATING_LEVELS if flow == "rotating_channel" else LEVELS):
        t0 = time.time()
        P = A2.Problem(setup, n)
        try:
            y = P.solve(P.start()) if prev is None else P.solve(P.transfer(*prev), True)
        except RuntimeError as err:
            lines.append(f"    n={n:<4d} unconverged ({str(err)[:60]})")
            break
        y = y[0]
        prev = (P, y)
        o = P.outputs(y, names)
        values.append([o[k] for k in names])
        if first is None:
            first = values[0]
        extra = f", shear jumps on the stable side {shear_jumps(P, y)}" if flow == "rotating_channel" else ""
        if n == 48:
            many = P.shears_per_stress(y) > 1
            if many.any():
                x = P.mesh.xq.ravel()[many]
                extra += f"  [same stress at more than one shear: {100 * many.mean():.1f} % of points, " \
                    f"{x.min():.2f} <= y <= {x.max():.2f}]"
        lines.append(f"    n={n:<4d} " + "  ".join(f"{k} {o[k]:.7g}" for k in names)
                     + ("" if o["_nut_max"] > 1 else "  LAMINAR") + extra + f"   ({time.time() - t0:.0f} s)")
    last = []
    for i, k in enumerate(names):
        v = [row[i] for row in values]
        change = [100 * abs(v[j] / v[j - 1] - 1) for j in range(1, len(v))]
        spread = 100 * (max(v[-3:]) - min(v[-3:])) / abs(v[-1])
        lines.append(f"    finest {k} = {v[-1]:.7g}, last change {change[-1]:.4f} %, spread of the last three "
                     f"meshes {spread:.4f} %")
        last.append((name, k, v[-1], change[-1], spread))
    # D. a second start: the first factor on the starting nu_t and k that settles
    P = A2.Problem(setup, LEVELS[0])
    note = "no other start settled (factors 10, 0.1, 2, 0.5)"
    for factor in (10.0, 0.1, 2.0, 0.5):
        try:
            y = P.solve(P.start(factor))[0]
        except (RuntimeError, np.linalg.LinAlgError):
            continue
        o = P.outputs(y, names)
        d = max(abs(o[k] / first[i] - 1) for i, k in enumerate(names))
        note = f"start x{factor:g} on n={LEVELS[0]} differs from start x1 by {100 * d:.5f} %" \
            + ("" if o["_nut_max"] > 1 else " (LAMINAR)")
        break
    lines.append("    " + note)
    return lines, last


def run_path(path):
    """The rotating channel on another sequence of meshes; the last mesh is reported."""
    name, flow, inputs, names = next(c for c in CASES if c[0] == "rotating_channel")
    A2.check_not_frozen(flow, inputs)
    setup = A2.flow_setup(flow, inputs)
    prev = None
    for n, p in path:
        P = A2.Problem(setup, n, p)
        try:
            y = (P.solve(P.start()) if prev is None else P.solve(P.transfer(*prev), True))[0]
        except RuntimeError:
            return f"  (n, order) {path}: unconverged at n={n}"
        prev = (P, y)
    o = P.outputs(y, names)
    return f"  (n, order) {path}: " + "  ".join(f"{k} {o[k]:.7g}" for k in names)


def main():
    t0 = time.time()
    print("Written from the rejected form of the ASBM page (reading R4: F = Ce (3 fd)^(1/6) with constant C_T, C_P fails "
          "the report's fig. 5.1). The model is dropped; no value here is a result.")
    print("ASBM yardstick column, second 1-D code. Off-row cases only; no scored row.\n")
    constitutive()
    manufactured_report()
    print("\nC, D. Off-row cases: spectral elements of order 4, n elements per half layer (per layer with one wall)")
    order = sorted(range(len(CASES)), key=lambda i: CASES[i][0] not in ("rotating_channel", "curved_channel", "cp_cpqs"))
    with ProcessPoolExecutor(4) as pool:
        paths = [pool.submit(run_path, path) for path in PATHS]
        done = dict(zip(order, pool.map(run_case, [CASES[i] for i in order])))
        paths = [f.result() for f in paths]
    for i in range(len(CASES)):
        print("\n".join(done[i][0]))
    print("\nRotating channel on other meshes (order 4 unless said)")
    print("\n".join(paths))
    print("\nSummary: finest values")
    for i in range(len(CASES)):
        for name, k, v, ch, spread in done[i][1]:
            print(f"  {name:17s} {k:15s} {v:13.7g}   last change {ch:.4f} %   spread {spread:.4f} %")
    print("\nFrozen-input guard: a frozen channel row's inputs are ", end="")
    try:
        A2.check_not_frozen("channel", {"Re_tau": 546.73907})
        print("ACCEPTED (error)")
    except ValueError:
        print("refused")
    print(f"run time {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
