"""Reading S-FACTOR-1 (ideas/buffer_layer_uniform_fall.md): f such that the pipe's fall at Re_tau equals the channel's at Re_tau/f.
f = 1: the stress line decides.  f = 2: p+ does (1/Re_tau in the channel, 2/Re_tau in the pipe).  No constant, no model.
AFTER THE FACT: written with the falls of channels 109, 150, 182, 183 and pipes 181, 361 and the ratio 1.35 to 1.7 already seen.  With a
fall that goes as Re_tau^-1.6 between 109 and 150 those give f of about 1.3 to 1.4.  A reading, not a prediction.

Fall F = mean over y+ 5 to 40 of -ln(l/l_ref), l_ref the channel at Re_tau 5200; repeated with the boundary layer at 1272.
Channel curves, each from one group, ln F linear in ln Re_tau between its cases, never beyond them: Iwamoto et al. 2002 (109, 150, 297, 395,
642; local files, only ratios printed), Lee & Moser (182, 543, 1000), Bernardini et al. (183, 550, 1000).
Pipes: El Khoury 181, 361, 550; Xiao N 0 at 180, 495; Pirozzoli 2021 at 180, 495.

What counts, fixed before the run.  A source may be off by 4.7% in length (the judge's largest difference between codes for one geometry
at one height), so F_pipe - F_channel may be off by 0.047.  Each pair's interval is f with F_pipe moved by -0.047 and +0.047.
  "stress line": 1 inside and 2 outside;  "pressure gradient": 2 inside and 1 outside;  "between": both outside and f between them;
  "can't tell": both inside, or an end not reached by the channel's cases.
The outcome is that of the pairs at Re_tau about 181, if all agree and with both references; else "undecided".  Higher Re_tau is printed only."""
import contextlib
import io
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
KASAGI = HERE.parents[3] / "data/sources/kasagi"
sys.argv = ["", str(KASAGI)]
with contextlib.redirect_stdout(io.StringIO()), np.errstate(all="ignore"):
    import low_re_eddy_damping as first
    import pipe_against_channel as P
ERR = 0.047


def iwamoto(n):
    k = first.kasagi(f"CH12__PG.WL{n}")
    return k["Rt"], P.length(k["yf"], k["S"], k["uv"])


def from_velocity(path):
    rows = []
    for s in path.read_text().splitlines():
        try:
            rows.append([float(v) for v in s.split()[:3]])
        except ValueError:
            pass
    t = np.array([r for r in rows if len(r) == 3])
    t = t[np.r_[True, np.diff(t[:, 1]) > 0]]
    Rt = float(np.median(t[1:, 1] / t[1:, 0]))
    S = P.CubicSpline(t[:, 1], t[:, 2])(t[:, 1], 1)
    return Rt, P.length(t[:, 1], S, 1 - t[:, 0] - S)


def pirozzoli21(n):
    """columns y+, U+, ..., the seventh is u_z u_r; Re_tau from the slope of the total stress."""
    t = np.loadtxt(P.D / f"wall_budget_dns/pipe_pirozzoli2021/Pipe_profiles_Retau{n}.dat", comments="%")
    y, uv = t[:, 0], np.abs(t[:, 6])
    S = P.CubicSpline(np.r_[0.0, y], np.r_[0.0, t[:, 1]])(y, 1)
    mid = (y > 5) & (y < 0.8 * n)
    return float(-1 / np.polyfit(y[mid], (S + uv)[mid], 1)[0]), P.length(y, S, uv)


LM15 = P.D / "channel_dns_lm2015"
channels = {"Iwamoto": [iwamoto(n) for n in (6, 7, 8, 9, 10)],
            "Lee & Moser": [P.mean_file(LM15 / "LM_Channel_0180_mean_prof.txt"), P.mean_file(LM15 / "LM_Channel_0550_mean_prof.txt"),
                            P.mean_file(P.LM / "LM_Channel_1000_mean_prof.dat")],
            "Bernardini": [from_velocity(P.D / f"channel_dns_bpo2014/bpo_chann{n}.dat") for n in (180, 550, 1000)]}
pipes = [("El Khoury", *P.khoury(180)), ("Xiao N 0", *P.rome(180)), ("Pirozzoli 2021", *pirozzoli21(180)),
         ("El Khoury", *P.khoury(360)), ("El Khoury", *P.khoury(550)), ("Xiao N 0", *P.rome(500)),
         ("Pirozzoli 2021", *pirozzoli21(500))]


def matching(F, R, target):
    """Re_tau at which the channel's fall is target; the case range's end (flagged) where it isn't reached."""
    F, R = np.array(F)[::-1], np.array(R)[::-1]                       # rising F
    if not F[0] <= target <= F[-1]:
        return (R[0] if target < F[0] else R[-1]), False
    return float(np.exp(np.interp(np.log(target), np.log(F), np.log(R)))), True


def verdict(lo, mid, hi, ok_lo, ok_hi):
    one, two = lo <= 1 <= hi, lo <= 2 <= hi
    if one and not two and ok_hi:
        return "stress line"
    if two and not one and ok_lo:
        return "pressure gradient"
    if ok_lo and ok_hi and not one and not two and 1 < mid < 2:
        return "between"
    return "can't tell"


low = []
for ref_name, ref in zip(("channel 5200", "layer 1272"), P.refs):
    fall = lambda l: float(-np.log(l / ref).mean())  # noqa: B023, E731
    print(f"reference {ref_name}.  Channel falls: " + "; ".join(
        f"{k} " + ", ".join(f"{R:.0f}: {fall(l):.3f}" for R, l in v) for k, v in channels.items()))
    for name, Rt, l in pipes:
        F = fall(l)
        for source, v in channels.items():
            Fc, R = [fall(q) for _, q in v], [q for q, _ in v]
            if any(np.diff(Fc) >= 0):
                print(f"  {name} {Rt:.0f} / {source}: channel falls not in order, left out")
                continue
            m, ok = matching(Fc, R, F)
            a, ok_a = matching(Fc, R, F - ERR)
            b, ok_b = matching(Fc, R, F + ERR)
            f, lo, hi = Rt / m, Rt / a, Rt / b
            if not ok:
                print(f"  {name} {Rt:.0f} / {source}: fall {F:.3f} outside this channel's cases")
                continue
            res = verdict(lo, f, hi, ok_a, ok_b)
            print(f"  {name} {Rt:.0f} / {source}: fall {F:.3f}, f = {f:.2f}, interval {'' if ok_a else '<'}{lo:.2f} to {'' if ok_b else '>'}{hi:.2f}: {res}")
            if Rt < 200:
                low.append(res)
print("OUTCOME, pairs at Re_tau about 181:", low[0] if low and len(set(low)) == 1 else "undecided", "|", "; ".join(low))
