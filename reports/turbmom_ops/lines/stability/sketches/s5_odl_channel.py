"""Sketch S5 (screen-grade): optimal-disturbance length in the channel (declared in STATE.md).

For each horizon T, the optimal streamwise-uniform disturbance (molecular viscosity only, measured mean profile)
gives a centre height y_c and a half-power width w. Compare a*w with the DNS mixing length sqrt(-uv)/U'.
"""
import sys
import numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import channel_optimal as C


def load(re):
    path = C.ROOT / f"data/channel_dns/hoyas_jimenez_Re{re}.prof"
    rows = [l.split() for l in path.read_text().splitlines() if l.strip() and not l.lstrip().startswith("%")]
    a = np.array(rows, float)
    return a[:, 0], a[:, 1], a[:, 2], a[:, 10]


def run(re, N):
    eta, yp, U, uv = load(re)
    Usp = CubicSpline(eta, U * 1.0)            # U+ against y/h; U' in u_tau/h
    Re = float(re)
    nu = 1 / Re
    betas = np.geomspace(0.8, 2 * np.pi * Re / 30, 28)
    Tp = np.geomspace(5, float(sys.argv[3]) if len(sys.argv) > 3 else 3e4, 30 if len(sys.argv) <= 3 else 36)
    res = {}
    for b in betas:
        y, om, V, w = C.operator(N, b, 0.0, nu, Usp)
        res[b] = [C.optimal(y, om, V, w, T / Re) for T in Tp]
    out = []
    for j, T in enumerate(Tp):
        bb = max(betas, key=lambda b: res[b][j][0])
        G, E = res[bb][j]
        yc, wd = C.envelope(y, E)
        out.append((T, bb, G, yc, wd))
    # measured mixing length
    dU = CubicSpline(yp, U)(yp, 1)
    lm = np.sqrt(np.maximum(-uv, 0)) / np.maximum(dU, 1e-12) / Re   # in h units
    lmsp = CubicSpline(eta, lm)
    return out, lmsp


if __name__ == "__main__":
    re, N = int(sys.argv[1]), int(sys.argv[2])
    out, lmsp = run(re, N)
    print(f"Re_tau {re}, N = {N}; molecular viscosity only; alpha = 0 (streaks)")
    print("     T+    beta h     G         y_c/h    y_c+     w/h     w/y_c    l_m(y_c)/h   l_m/w")
    for T, bb, G, yc, wd in out:
        print(f"{T:8.1f} {bb:7.2f} {G:10.2f}  {yc:7.4f} {yc*re:7.1f} {wd:7.4f} {wd/yc:6.2f}   {float(lmsp(yc)):8.4f}  {float(lmsp(yc))/wd:6.3f}")
    yc = np.array([o[3] for o in out]); wd = np.array([o[4] for o in out])
    log = (yc * re > 30) & (yc < 0.15)
    a = float(np.sum(lmsp(yc[log]) * wd[log]) / np.sum(wd[log] ** 2)) if log.any() else float("nan")
    print(f"a fitted on 30 < y+ < 0.15 Re_tau ({log.sum()} horizons): {a:.4f}")
    outer = (yc >= 0.15) & (yc <= 0.6)
    print(f"max y_c/h reached: {yc.max():.3f}; horizons with 0.15 <= y_c/h <= 0.6: {outer.sum()}")
    for T, bb, G, y_, w_ in out:
        if 0.15 <= y_ <= 0.6:
            print(f"   y/h {y_:.3f}: a w / l_m = {a*w_/float(lmsp(y_)):.3f}")
