"""Second and last form of Rosa's idea for the wall layer: nu_t = C v'^2/S, the mean shear as the clock.  Data only, no solve, no fit.  Screen-grade.
Proposed by Rosa after normal_share_low_re.py failed with k/eps, numbers not looked at; tested by Clara.

WRITTEN BEFORE THE RUN.  Seen: the first script's output (nu_t falls by 0.24, v'^2/k by 0.06 in the mean); Result 66: -uv/v'^2 is about constant in the
channel's log region from Re_tau 950 up.
Data: channel 186 against 2004 (Hoyas & Jimenez), pipe 181 against 1000 (El Khoury et al.), y+ 10, 15, 20, 30, 40.  Calibration flows only.
Since S stands on both sides, the form says -uv = C v'^2, nothing else.  With F = -ln of nu_t's ratio, F1 the same for v'^2/S:
LINE, for each flow: explains if |F - F1| <= F/3 in the mean and <= F/2 at each height, AND it beats the control "nu_t ~ 1/S" (v'^2 taken as constant,
so nothing about v' is used).  Fails if the mean miss exceeds 2F/3 or the control does as well or better.  Else undecided.  Both flows must agree.
Beside it, no line: k/eps with Durbin's floor 6 sqrt(nu/eps) in the channel.
Count: 2 flows x 1 form + 1 = 3.     python reports/turbmom_ops/b1d/screens/normal_share_shear_time.py"""
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[4] / "data"
AT = np.array([10, 15, 20, 30, 40.0])


def pick(y, q):
    with np.errstate(all="ignore"):
        return {n: np.exp(np.interp(np.log(AT), np.log(y[1:-1]), np.log(np.abs(x[1:-1])))) for n, x in q.items()}


def channel(tag):
    p = np.loadtxt(D / f"channel_dns/hoyas_jimenez_{tag}.prof", comments="%")
    b = np.loadtxt(D / f"channel_dns/hoyas_jimenez_{tag}.bal.kbal", comments="%")
    y, v2, uv, S = p[:, 1], p[:, 4]**2, -p[:, 10], np.gradient(p[:, 2], p[:, 1])
    k, e = (p[:, 3]**2 + v2 + p[:, 5]**2) / 2, np.interp(p[:, 1], b[:, 1], -b[:, 2])
    keep = y > 1
    q = {"nu_t": uv / S, "v2/S": v2 / S, "1/S": 1 / S, "-uv": uv, "v2": v2, "v2 max(k/eps, floor)": v2 * np.maximum(k / e, 6 / np.sqrt(e))}
    return pick(y[keep], {n: x[keep] for n, x in q.items()})


def pipe(n):
    t = np.loadtxt(D / f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
    y, v2, uv, S = t[:, 1], t[:, 2]**2, np.abs(t[:, 5]), np.abs(t[:, 6])
    keep = (y > 1) & (t[:, 0] < 0.99)
    q = {"nu_t": uv / S, "v2/S": v2 / S, "1/S": 1 / S, "-uv": uv, "v2": v2}
    return pick(y[keep], {n: x[keep] for n, x in q.items()})


for name, lo, hi in (("channel 186/2004", channel("Re180"), channel("Re2000")), ("pipe 181/1000", pipe(180), pipe(1000))):
    f = {n: -np.log(lo[n] / hi[n]) for n in lo}
    print(f"{name}: fall at y+", *AT.astype(int))
    for n, x in f.items():
        print(f"   {n:22s}", *(f"{a:+.3f}" for a in x), f"  mean {x.mean():+.3f}")
    F, r, c = f["nu_t"], np.abs(f["nu_t"] - f["v2/S"]), np.abs(f["nu_t"] - f["1/S"])
    good = r.mean() <= F.mean() / 3 and (r <= F / 2).all() and r.mean() < c.mean()
    bad = r.mean() > 2 * F.mean() / 3 or c.mean() <= r.mean()
    print(f"   mean miss {r.mean():.3f}, control {c.mean():.3f}; F/3 {F.mean() / 3:.3f}   LINE:", "explains" if good else "fails" if bad else "undecided")
