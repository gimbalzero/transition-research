"""cleanslate T15 (rows A24, existence of an overlap layer with y dU/dy = u_tau/kappa, and A25, universality of its
level across flows), frozen in amendment 29. Screen-grade. Blind to Xi values (only column layouts were looked at).

Xi = y+ dU+/dy+ (the log-law indicator; a log layer is a range where Xi is constant, 1/kappa = that constant; kappa
is then a FITTED number, fitted to the data named here, not taken from the literature).
Data (Re_tau >= 2000 only):
  channel LM Re_tau 5200 (dU+/dy+ tabulated, mean col 4); channel HJ Re_tau 2000 (col 7, -Omega_z+, sign normalised);
  ZPG BL Sillero Re_theta 6500 (Re_tau ~ 2000; 'dumdy' col 18 of the .prof); pipe Pirozzoli Re_tau 6008 (U+ only:
  Xi from a three-point non-uniform derivative of U+ in y+, validated by t15_synthetic_check).
Search window: 30 <= y+ and y/delta <= 0.25 (delta = h, R or d99). Plateau = the widest contiguous y+ range [y1, y2]
(on the source points) with (max Xi - min Xi)/mean Xi <= 0.05 (+-2.5%).
A24 per flow: PASS if y2/y1 >= 3 (half a decade); FAIL if y2/y1 < 1.5; else PARTIAL. Verdict: all four flows.
A25: the plateau levels 1/kappa of the flows that PASS A24: PASS if (max - min)/mean <= 0.03; FAIL if >= 0.08; else
PARTIAL; NOT EVALUATED if fewer than two flows pass A24.
Resolution: every other source point; A24 and A25 grades must not change, else inconclusive.
Precondition: t15_synthetic_check.log ends in "SYNTHETIC CHECK: PASS".
"""
import os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def d1(f, x):
    out = np.full_like(f, np.nan)
    h0, h1 = x[1:-1] - x[:-2], x[2:] - x[1:-1]
    out[1:-1] = (-h1 / (h0 * (h0 + h1)) * f[:-2] + (h1 - h0) / (h0 * h1) * f[1:-1] + h0 / (h1 * (h0 + h1)) * f[2:])
    return out


def plateau(yp, yd, xi, ydmax=0.25):
    m = (yp >= 30) & (yd <= ydmax) & np.isfinite(xi)
    y, x = yp[m], xi[m]
    best = (0, 0, 1.0, np.nan)
    for i in range(len(y)):
        lo = hi = x[i]
        for j in range(i, len(y)):
            lo, hi = min(lo, x[j]), max(hi, x[j])
            if (hi - lo) / (0.5 * (hi + lo)) > 0.05:
                break
            r = y[j] / y[i]
            if r > best[2]:
                best = (y[i], y[j], r, float(np.mean(x[i:j + 1])))
    return best


def g24(r):
    return "PASS" if r >= 3 else ("FAIL" if r < 1.5 else "PARTIAL")


def g25(levels):
    if len(levels) < 2:
        return "NOT EVALUATED"
    a = np.array(levels)
    s = (a.max() - a.min()) / a.mean()
    return "PASS" if s <= 0.03 else ("FAIL" if s >= 0.08 else "PARTIAL")


def flows(step=1):
    import cs_data as cd
    out = {}
    d = cd.lm_channel(5200)
    out["channel LM 5200"] = (d["yp"][::step], d["yd"][::step], (d["yp"] * d["S"])[::step])
    a = cd._num(os.path.join(cd.D, "channel_dns", "hoyas_jimenez_Re2000.prof"), 17)[::step]
    S = a[:, 6] if np.median(a[:, 6]) > 0 else -a[:, 6]
    out["channel HJ 2000"] = (a[:, 1], a[:, 0], a[:, 1] * S)
    z = cd._num(os.path.join(cd.D, "wall_budget_dns", "zpg_sillero", "Re_theta.6500.prof"), 28)[::step]
    out["ZPG Sillero 6500"] = (z[:, 1], z[:, 0], z[:, 1] * z[:, 17])
    p = cd._num(os.path.join(cd.D, "pipe_dns", "Pipe_profiles_Retau6000.dat"), 8)[::step]
    yp, U = p[:, 0], p[:, 1]
    out["pipe Pirozzoli 6008"] = (yp, yp / 6007.9, yp * d1(U, yp))
    return out


def main():
    import sys
    sys.path.insert(0, HERE)
    import cs_data as cd
    syn = open(os.path.join(HERE, "t15_synthetic_check.log")).read().strip().splitlines()[-1]
    if syn != "SYNTHETIC CHECK: PASS":
        print("synthetic check not passed; T15 not run")
        return
    print(cd.header())
    print("# T15: is there an overlap layer with constant y+ dU+/dy+, and is its level the same across flows? (A24, A25)")
    grades = {}
    for step in (1, 2):
        f = flows(step)
        res = {n: plateau(*v) for n, v in f.items()}
        a24 = {n: g24(r[2]) for n, r in res.items()}
        a25 = g25([r[3] for n, r in res.items() if a24[n] == "PASS"])
        grades[step] = (a24, a25)
        if step == 1:
            for n, r in res.items():
                print(f"{n}: widest +-2.5% plateau y+ {r[0]:.1f}-{r[1]:.1f} (ratio {r[2]:.2f}), level Xi {r[3]:.4f} "
                      f"(1/Xi = {1 / r[3] if np.isfinite(r[3]) else float('nan'):.4f}) -> A24 {a24[n]}")
            print(f"A25 levels of the A24-PASS flows -> {a25}")
        else:
            print(f"thinned grid: A24 {a24}; A25 {a25}")
    a24_all = list(grades[1][0].values())
    v24 = "FAIL" if "FAIL" in a24_all else ("PASS" if all(g == "PASS" for g in a24_all) else "PARTIAL")
    if grades[1][0] != grades[2][0]:
        v24 = "INCONCLUSIVE (resolution)"
    v25 = grades[1][1] if grades[1][1] == grades[2][1] else "INCONCLUSIVE (resolution)"
    print(f"VERDICT T15 A24 (screen-grade): {v24}")
    print(f"VERDICT T15 A25 (screen-grade): {v25}")


if __name__ == "__main__":
    main()
