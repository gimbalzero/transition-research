"""Sketch S6 (screen-grade): spanwise wavelength of the optimum as the length (declared in STATE.md). Reads S5 logs."""
import re
import sys
import numpy as np

def rows(f):
    return np.array([list(map(float, l.split())) for l in open(f) if re.match(r"\s+\d", l) and len(l.split()) == 9])

res = {}
for re_, f in ((550, "s5_re550_n160.log"), (2000, "s5_re2000_n260_long.log")):
    R = rows(f)
    beta, yc, ycp, lm = R[:, 1], R[:, 3], R[:, 4], R[:, 7]
    lz = 2 * np.pi / beta
    win = (ycp > 30) & (yc < 0.15)
    a = float(np.sum(lm[win] * lz[win]) / np.sum(lz[win] ** 2))
    res[re_] = a
    print(f"Re_tau {re_}: a' = {a:.4f} (fitted on {win.sum()} horizons)")
    for y, yp, l, L in zip(yc, ycp, lm, lz):
        tag = "fit" if (yp > 30 and y < 0.15) else ("test" if 0.15 <= y <= 0.6 else "")
        print(f"   y_c/h {y:.3f}  y+ {yp:6.1f}  lambda_z/y_c {L/y:5.2f}  l_m/lambda_z {l/L:.3f}  a' lambda_z/l_m {a*L/l:.3f}  {tag}")
    out = (yc >= 0.15) & (yc <= 0.6)
    r = a * lz[out] / lm[out]
    print(f"  test window y/h 0.15-0.6: a' lambda_z / l_m in {r.min():.3f}-{r.max():.3f}")
print(f"a' ratio 2000/550: {res[2000]/res[550]:.3f}")
