"""fpD2: invasion test of the maximum-growth rule for the coupling form, as frozen in LOOPD2_FREEZE.md (c764efd).
Line D, owner sandbox, 2026-12-13. Screen-grade. Exits non-zero if statement T FAILS or a self-check fails.

fp7_handover_selfconsistent.py runs and exits at import, so its functions (trajectories, renewal, trap) are loaded
by executing its source up to the line `ok = True`; nothing in it is changed.
"""
import os
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "..", "fp7_handover_selfconsistent.py")).read().split("\nok = True")[0]
ns = {"__file__": os.path.join(HERE, "..", "fp7_handover_selfconsistent.py"), "__name__": "fp7_functions"}
exec(compile(src, "fp7_handover_selfconsistent.py", "exec"), ns)
trajectories, renewal, SS = ns["trajectories"], ns["renewal"], ns["SS"]
SP = np.round(np.arange(0.05, 4.0001, 0.01), 4)                      # invader grid, as frozen


def fixed_point(s, Rhat, traj):
    for it in range(300):
        out = renewal(s, Rhat, *traj)
        if out is None:
            return None
        done = np.max(np.abs(out[1] - Rhat)) < 1e-6
        Rhat = 0.5 * Rhat + 0.5 * out[1]
        if done:
            return out[0], Rhat
    return None


def best_response(Rhat, traj):
    lam = np.array([(renewal(sp, Rhat, *traj) or (np.nan,))[0] for sp in SP])
    j = int(np.nanargmax(lam))
    if j in (0, len(SP) - 1):
        return SP[j], lam[j], np.nan, True
    a, b, c = lam[j - 1], lam[j], lam[j + 1]
    d = 0.5 * (a - c) / (a - 2 * b + c)
    curv = (a - 2 * b + c) / 0.01**2
    return SP[j] + 0.01 * d, b - 0.25 * (a - c) * d, curv, False


def run(ntheta, nphi, steps):
    traj = trajectories(ntheta, nphi, steps)
    Rhat = np.array([1 / 3, 1 / 3, 1 / 3, 0.0])
    rows = []
    for s in SS:
        fp = fixed_point(s, Rhat, traj)
        if fp is None:
            rows.append((s, np.nan, None, np.nan, np.nan, np.nan, True))
            continue
        lam, Rhat = fp
        b, lb, curv, edge = best_response(Rhat, traj)
        rows.append((s, lam, Rhat.copy(), b, lb, curv, edge))
    # crossings of b(s) - s
    good = [r for r in rows if r[2] is not None and not r[6]]
    cross = []
    for r0, r1 in zip(good[:-1], good[1:]):
        f0, f1 = r0[3] - r0[0], r1[3] - r1[0]
        if f0 == 0 or f0 * f1 < 0:
            cross.append(r0[0] + (r1[0] - r0[0]) * f0 / (f0 - f1))
    res = None
    if len(cross) == 1:
        sE = cross[0]
        j = int(np.argmin([abs(r[0] - sE) for r in good]))
        fp = fixed_point(sE, good[j][2], traj)
        b, lb, curv, _ = best_response(fp[1], traj)
        res = (sE, fp[0], fp[1], b, curv)
    # curvature of the diagonal lambda(s|s) at its maximum, by a parabola through the three best grid points
    lam = np.array([r[1] for r in rows])
    j = int(np.nanargmax(lam))
    p = np.polyfit(SS[j - 1:j + 2], lam[j - 1:j + 2], 2)
    return rows, cross, res, (SS[j], lam[j], 2 * p[0])


if __name__ == "__main__":
    with ProcessPoolExecutor(2) as ex:
        fa, fb = ex.submit(run, 30, 60, 1500), ex.submit(run, 45, 90, 2250)
        (rows, cross, res, diag), (rows2, cross2, res2, diag2) = fa.result(), fb.result()
    ok = True
    print("resident s | lambda(s|s) | 2(-uv/q2) | best response b(s) | lambda(b|s) | uu vv ww -uv of the resident")
    c1 = 0.0
    for r in rows:
        if r[2] is None:
            print(f"   {r[0]:5.2f}  no converged fixed point")
            continue
        c1 = max(c1, abs(r[1] / (2 * r[2][3]) - 1))
        print(f"   {r[0]:5.2f}  {r[1]:.4f}  {2*r[2][3]:.4f}  {r[3]:.3f}{' (end of grid)' if r[6] else ''}  {r[4]:.4f}   "
              + " ".join(f"{v:.3f}" for v in r[2]))
    g1 = c1 < 0.01
    ok &= g1
    print(f"C1 lambda(s|s) against 2(-uv/q2), largest relative difference {c1:.1e}: {'PASS' if g1 else 'FAIL'}")
    g2 = diag[0] == 0.45 and abs(diag[1] / 0.2531 - 1) < 0.01
    ok &= g2
    print(f"C2 diagonal maximum s* = {diag[0]:.2f}, lambda = {diag[1]:.4f} (LOOP4: 0.45, 0.2531): {'PASS' if g2 else 'FAIL'}; "
          f"curvature of lambda(s|s) at the maximum {diag[2]:.3f} (refined grid {diag2[2]:.3f})")
    print(f"crossings of b(s) = s: {np.round(cross, 4)} (refined grid {np.round(cross2, 4)})")
    if res is None or res2 is None:
        print("no unique uninvadable rate inside the grid")
        print("STATEMENT T: FAIL")
        sys.exit(1)
    sE, lamE, RE, bE, curvE = res
    g3 = abs(res2[0] / sE - 1) < 0.02
    ok &= g3
    print(f"C3 s_E = {sE:.4f} (refined grid {res2[0]:.4f}): {'PASS' if g3 else 'FAIL'}")
    print(f"uninvadable rate s_E = {sE:.3f}: lambda = {lamE:.4f}, best response to it {bE:.3f}, curvature of lambda(s'|s_E) in s' {curvE:.3f}")
    print(f"   state at s_E: " + ", ".join(f"{n} {v:.3f}" for n, v in zip(["uu/q2", "vv/q2", "ww/q2", "-uv/q2"], RE)))
    rm = np.array([0.552, 0.160, 0.280, 0.156])
    e1 = RE / rm - 1
    p1 = bool(np.all(np.abs(e1) <= 0.25))
    tc = np.array([0.526, 0.188, 0.287, 0.444])
    pred = np.array([RE[0], RE[1], RE[2], RE[3] / np.sqrt(RE[0] * RE[1])])
    e2 = pred / tc - 1
    p2 = bool(np.all(np.abs(e2) <= 0.15))
    print("   against Rogers-Moin medians (25%): " + ", ".join(f"{e:+.0%}" for e in e1) + f": {'PASS' if p1 else 'FAIL'}")
    print("   against Tavoularis-Corrsin (15%; last is the correlation coefficient): " + ", ".join(f"{e:+.0%}" for e in e2) + f": {'PASS' if p2 else 'FAIL'}")
    for tag, cv in (("uniform form (LOOP2 table: lambda 0.2277, 0.2279, 0.2263 at s 0.30, 0.32, 0.40)", None), ("coupling form, diagonal", diag2[2]), ("coupling form, invader at s_E", curvE)):
        if cv is None:
            cv = 2 * np.polyfit([0.30, 0.32, 0.40], [0.2277, 0.2279, 0.2263], 2)[0]
        print(f"   selection time to a standard deviation of 0.1 in s, {tag}: curvature {cv:.2f}, t = 100/|curvature| = {100/abs(cv):.0f} (in 1/S)")
    T = ok and abs(sE - 0.45) <= 0.05
    print(f"STATEMENT T (|s_E - 0.45| <= 0.05): {'PASS' if T else 'FAIL'}")
    sys.exit(0 if T else 1)
