"""Reading S-COUETTE-1 (ideas/buffer_layer_uniform_fall.md, "Plane Couette flow").  Simulations only, no model, no constant, no friction.
Pushed before any number of the Couette files was read; only their header text was seen, with the numbers masked.

Line, as first written at 1634edf, unchanged: f = -ln(l/l_ref) at equal y+, l = sqrt(-uv)/(dU/dy) in wall units, l_ref the channel at
Re_tau 5200 (Lee & Moser 2015); mean f over y+ 5 to 15, plane Couette flow at Re_tau 100 to 150.
  at most 0.05: falling stress is needed for the fall;  at least 0.10: it is not;  between: undecided.
The deciding case is Avsarkisov, Hoyas, Oberlack & Galache 2014 (JFM 751, R1) at Re_tau 125, table values of -uv and dU/dy.
"Equal stress": the total stress of Couette flow is the wall's at every height, and the reference's is within 0.3% of it at y+ 15, so
nothing is divided out.
Void if the file's total stress is off from 1 by more than 0.02 anywhere over y+ 5 to 15.

Beside the line; it can't change the outcome, but a contradiction is reported as one:
  - the same mean over y+ 5 to 40 (the coordinator's range), same group at Re_tau 180 and 250, and f(125) - f(250) over y+ 5 to 15.
    A fall that depends on Re_tau alone, as in channel and pipe, would make that difference about 0.10 to 0.15;
  - Pirozzoli et al. 2014 at 171 and 260 (dU/dy by a spline, -uv from the constant total stress), as a check on the trend.
180, 250, 171 and 260 are at or near benchmark rows: only lengths are read, nothing is compared with a candidate.

What the rolls can do, stated before looking.  Couette rolls are part of -uv here.  Near the wall their streamwise part grows as y and
their wall-normal part as y^2, so their stress grows as y^3: if they carry 0.3 of the stress at mid-gap, scaling from there gives below
0.02 at y+ 15 and Re_tau 125, but up to about 0.1 at y+ 40.  -uv is near 0.5 at y+ 12, so over y+ 5 to 15 they can lengthen l by a few
percent at most: f is too small by up to about 0.03.  A true fall of 0.20 to 0.33, as in the channels, could not be hidden; one of 0.08
could be.  At y+ 40 it could be hidden, which is why the line keeps to y+ 5 to 15.  Rolls also vary the wall stress across the span,
which lowers or raises the mean length by an amount I can't estimate."""
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

ROOT = Path(__file__).resolve().parents[4]
D = ROOT / "data"
NEAR, WIDE, AT = np.linspace(5, 15, 41), np.linspace(5, 40, 71), (5, 8, 10, 15, 20, 30, 40)


def curve(y, S, uv):
    keep = (y > 1) & (y < 70)
    return CubicSpline(y[keep], np.log(np.sqrt(np.abs(uv[keep])) / np.abs(S[keep])))


def avsarkisov(n):
    rows = [[float(v) for v in s.split()] for s in (D / f"sources/avsarkisov2014/{n}.txt").read_text().splitlines()
            if s.strip() and "%" not in s]
    t = np.array([r for r in rows if len(r) == 17])
    y = t[:, 1] - t[0, 1]                                     # from the first wall listed
    if y[-1] < 0:
        y = -y
    half = y <= y[-1] / 2 if y[-1] > 1.5 * n else np.full(len(y), True)
    y, S, uv = y[half], np.abs(t[half, 16]), np.abs(t[half, 9])
    band = (y >= 5) & (y <= 15)
    return curve(y, S, uv), float(np.max(np.abs(S + uv - 1)[band])), float(abs(S[0] - 1))


def pirozzoli(n):
    t = np.array([[float(v) for v in s.split()] for s in (D / f"couette_dns/coue{n}.dat").read_text().splitlines()
                  if len(s.split()) == 7 and not any(c.isalpha() and c not in "eE" for c in s)])
    S = CubicSpline(np.r_[0.0, t[:, 1]], np.r_[0.0, t[:, 2]])(t[:, 1], 1)
    return curve(t[:, 1], S, 1 - S), float("nan"), float(abs(S[0] - 1))


m = np.loadtxt(D / "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
v = np.loadtxt(D / "wall_budget_dns/channel_lee_moser/LM_Channel_5200_vel_fluc_prof.dat", comments="%")
ref = curve(m[:, 1], m[:, 3], v[:, 5])
print("case               f at y+", *AT, "| mean 5 to 15, 5 to 40 | total stress off 1, dU/dy at the wall off 1")
near = {}
for name, (c, off, wall) in [(f"Avsarkisov {n}", avsarkisov(n)) for n in (125, 180, 250)] + [(f"Pirozzoli {n}", pirozzoli(n)) for n in (171, 260)]:
    f = lambda y: ref(y) - c(y)  # noqa: B023, E731
    near[name] = float(np.mean(f(NEAR)))
    print(f"{name:16s} ", " ".join(f"{f(a):6.3f}" for a in AT), f"| {near[name]:6.3f} {np.mean(f(WIDE)):6.3f} | {off:.4f} {wall:.4f}")
    if name == "Avsarkisov 125":
        void = off > 0.02
print(f"f(125) - f(250), y+ 5 to 15: {near['Avsarkisov 125'] - near['Avsarkisov 250']:+.3f};  Pirozzoli f(171) - f(260): "
      f"{near['Pirozzoli 171'] - near['Pirozzoli 260']:+.3f}")
d = near["Avsarkisov 125"]
print("OUTCOME by the line:", "void" if void else "falling stress is needed" if d <= 0.05 else "it is not" if d >= 0.10 else "undecided")
