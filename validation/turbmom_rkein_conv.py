"""Rkein APG march: three-level convergence of c1, k-omega 2006 and S-A with the U_e table smoothed (sigma = 4 X-units,
frozen in reports/turbmom_ops/rkein_convergence_WIP.md at c035800 from U_e noise alone) and the Picard cap check.
Numerics only, screen-grade: no target is read, nothing here is scored, nothing goes on the scoreboard.
Levels (n, dx factor): (320, 1), (640, 1/2), (1280, 1/4).  Same march calls as validation/turbmom_r118_apg.py.
    python validation/turbmom_rkein_conv.py > validation/turbmom_rkein_conv.log
"""
import sys
import numpy as np

import turbmom_d70_t2p as D  # noqa: E402
import turbmom_r118_apg as A  # noqa: E402
from turbmom import sigma as SG, scorecard as SC, bl  # noqa: E402

SIGMA = 4.0
LEV = ((320, 1.0), (640, 0.5), (1280, 0.25))
COLS = (("c1", "principle c1"), ("kw", "k-omega 2006"), ("sa", "Spalart-Allmaras"))
GRID = np.arange(90.0, 697.0, 10.0)      # from the first station (91.1); the start transient X < 90 is reported apart
TRANS = np.array([55.0, 56.0, 58.0, 60.0, 65.0, 70.0, 80.0, 90.0])


def job(col, n, m, picard=None, sigma=SIGMA):
    case = D.rkein(A.X0, A.XEND, n, ue_sigma=sigma)
    ya, ua, sa_, la, nut0 = case["grid"]; nu = case["nu"]; L = (case["xend"] - case["x0"]) / nu; ue = case["ue"]
    pk = {} if picard is None else dict(picard=picard)
    if col == "c1":
        kw = dict(SC._sig_kw(D.MP), **SC._inflow_kw(D.MP, sa_, la))
        h, _ = SG.march(ya, ua, L, "wall", ue, dx_frac=D.DXP * m, **kw, **pk)
    elif col == "kw":
        h, _ = SG.march(ya, ua, L, "wall", ue, dx_frac=D.DXP * m, closure="komega", **pk)
    else:
        r = bl.march(ua, nut0, ya, None, closure="sa", ue=ue, x_end=L, dx_frac=D.DXS * m, nu_inf=3.0, **pk)
        return np.array([case["x0"] + float(v) * nu for v in r["x"]]), np.array([float(v) for v in r["cf"]])
    return (np.array([case["x0"] + float(q["x"]) * nu for q in h]),
            np.array([float(2 * q["tw"] / q["ue"] ** 2) for q in h]))


def on(h, X):
    return np.interp(X, h[0], h[1])


def rel(a, b):
    return 100 * (a / b - 1)


def main():
    st = [X for X, _ in A.stations()]
    print(f"Rkein APG march, U_e Gaussian sigma {SIGMA:g} X-units + cubic spline. Differences in %, C_f(level)/C_f(finer) - 1.")
    print("Screen-grade numerics only; no target is read.")
    res = {}
    for col, name in COLS:
        H = [job(col, n, m) for n, m in LEV]
        res[col] = H
        print(f"\n{name}: C_f at the 11 stations, levels L1 (n320,dx1) L2 (n640,dx1/2) L3 (n1280,dx1/4)")
        print("      X |      L1        L2        L3 | L1-L2 %  L2-L3 %")
        for X in st:
            c = [on(h, X) for h in H]
            print(f" {X:8.3f} | {c[0]:.7f} {c[1]:.7f} {c[2]:.7f} | {rel(c[0], c[1]):+7.3f} {rel(c[1], c[2]):+8.3f}")
        c = [on(h, GRID) for h in H]
        d12 = np.abs(rel(c[0], c[1])); d23 = np.abs(rel(c[1], c[2]))
        print(f"  max |L1-L2| over stations {max(abs(rel(on(H[0], X), on(H[1], X))) for X in st):.3f}%, "
              f"max |L2-L3| over stations {max(abs(rel(on(H[1], X), on(H[2], X))) for X in st):.3f}%")
        print(f"  over the 10-unit grid X 90..690 (61 points): max |L1-L2| {d12.max():.3f}% at X {GRID[d12.argmax()]:g}, "
              f"max |L2-L3| {d23.max():.3f}% at X {GRID[d23.argmax()]:g}; rms L2-L3 {np.sqrt((d23 ** 2).mean()):.3f}%")
        print(f"  two-level (L2 vs L3) within 2%: {'YES' if d23.max() <= 2.0 else 'NO'}")
    print("\nPicard cap check at level L2 (n640, dx1/2): C_f(cap 40) vs C_f(cap 160), grid X 90..690, %")
    for col, name in COLS:
        a, b = job(col, 640, 0.5, picard=40), job(col, 640, 0.5, picard=160)
        d = np.abs(rel(on(a, GRID), on(b, GRID)))
        print(f"  {name:18s} max {d.max():.4f}% at X {GRID[d.argmax()]:g}; rms {np.sqrt((d ** 2).mean()):.4f}%")

    print("\nStart transient (X < 90, after the march starts at X = 54): C_f x 1e4 at each level; the start profile is not in")
    print("equilibrium with the closure, so the first steps ring; this window is not claimed converged.")
    print("      X: " + " ".join(f"{x:7.0f}" for x in TRANS))
    for (col, name) in COLS:
        for i, h in enumerate(res[col]):
            print(f"  {col:2s} L{i + 1}: " + " ".join(f"{v * 1e4:7.3f}" for v in on(h, TRANS)))
    print("\nk-omega edge check, sweeps apart (grid X 90..690): C_f relative to level L3 (n1280, dx1/4)")
    ref = on(res["kw"][2], GRID)
    for lab, n, m in (("n1920 dx1/4", 1920, 0.25), ("n1280 dx1/6", 1280, 1 / 6.0), ("n1920 dx1/6", 1920, 1 / 6.0)):
        d = rel(on(job("kw", n, m), GRID), ref)
        print(f"  {lab}: max |diff| {np.abs(d).max():.3f}% at X {GRID[np.abs(d).argmax()]:g}; rms {np.sqrt((d ** 2).mean()):.3f}%")


if __name__ == "__main__":
    main()
