"""Does the wall-normal share explain the fall of momentum transport at low Reynolds number?  Data only, no solve, no fit.  Screen-grade.
Idea: Rosa's (exact production balanced locally, the wall-normal stress sets the transport).  Tested by Clara, who did not make it.

WRITTEN BEFORE THE RUN.  Seen: D28 (constant of v2 k/eps rises as Re_tau falls, y/h 0.1 to 0.6), Results 65, 66, 97.
Data: channel at Re_tau 186 and 2004 (Hoyas & Jimenez; at rows' Reynolds numbers, channel = calibration flow).  At equal y+ 10, 15, 20, 30, 40:
   F  = -ln[nu_t(186)/nu_t(2004)],  nu_t = -uv/(dU/dy);   form 1: F1 = the same for v'^2 k/eps;   form 2 (control, no share): F2 for k^2/eps.
LINE.  The share explains the fall if |F - F1| <= F/3 in the mean over the five heights, and <= F/2 at each height, and form 1 beats form 2 in the mean.
It fails if the mean |F - F1| exceeds 2F/3, or form 2 does as well or better.  Anything else: undecided.
Count: 2 forms x 1 flow = 2.     python reports/turbmom_ops/b1d/screens/normal_share_low_re.py"""
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[4] / "data/channel_dns"
AT = np.array([10, 15, 20, 30, 40.0])


def read(tag):
    p = np.loadtxt(D / f"hoyas_jimenez_{tag}.prof", comments="%")
    b = np.loadtxt(D / f"hoyas_jimenez_{tag}.bal.kbal", comments="%")
    y, U, u, v, w, uv = p[:, 1], p[:, 2], p[:, 3], p[:, 4], p[:, 5], p[:, 10]
    k = (u**2 + v**2 + w**2) / 2
    eps = np.interp(y, b[:, 1], -b[:, 2])
    S = np.gradient(U, y)
    Re = y[-1] / p[-1, 0]
    S2 = (1 - y / Re) + uv                      # the same shear from the exact stress balance
    q = {"nu_t": -uv / S, "nu_t (balance)": -uv / S2, "v2 k/eps": v**2 * k / eps, "k2/eps": k**2 / eps, "share v2/k": v**2 / k}
    return {n: np.exp(np.interp(np.log(AT), np.log(y[1:-1]), np.log(np.abs(x[1:-1])))) for n, x in q.items()}


lo, hi = read("Re180"), read("Re2000")
f = {n: -np.log(lo[n] / hi[n]) for n in lo}
print("fall -ln(186/2004) at y+", *AT.astype(int))
for n, x in f.items():
    print(f"   {n:16s}", *(f"{a:+.3f}" for a in x), f"  mean {x.mean():+.3f}")
F, r1, r2 = f["nu_t"], np.abs(f["nu_t"] - f["v2 k/eps"]), np.abs(f["nu_t"] - f["k2/eps"])
print(f"   mean miss: with the share {r1.mean():.3f}, without {r2.mean():.3f}; F/3 {F.mean() / 3:.3f}, 2F/3 {2 * F.mean() / 3:.3f}")
good = r1.mean() <= F.mean() / 3 and (r1 <= F / 2).all() and r1.mean() < r2.mean()
bad = r1.mean() > 2 * F.mean() / 3 or r2.mean() <= r1.mean()
print("   LINE:", "explains" if good else "fails" if bad else "undecided")
