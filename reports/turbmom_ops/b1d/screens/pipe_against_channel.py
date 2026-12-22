"""Pipe against plane channel at equal stress profile, simulations only (ideas/buffer_layer_uniform_fall.md, "Pipe and channel").
No model.  -ln of l = sqrt(-uv)/(dU/dy) over a reference at equal y+; two pipes and two channels near Re_tau 181 from four codes, plus
other Re_tau.  Not a test: the judge had already found the difference with one pipe.  None of these cases is a benchmark row.
Printed: the fall at five heights, its mean over y+ 5 to 40 against two references, and l pipe/l channel, which needs no reference."""
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

D = Path(__file__).resolve().parents[4] / "data"
G = np.linspace(5, 40, 71)
AT = (5, 10, 20, 30, 40)


def length(y, S, uv):
    keep = (y > 1) & (y < 90)
    return np.exp(CubicSpline(y[keep], np.log(np.sqrt(np.abs(uv[keep])) / np.abs(S[keep])))(G))


def mean_file(path, comments="%"):
    m = np.loadtxt(path, comments=comments)
    Rt = m[-1, 1] / m[-1, 0]
    return Rt, length(m[:, 1], m[:, 3], 1 - m[:, 0] - m[:, 3])


def khoury(n):
    t = np.loadtxt(D / f"wall_budget_dns/pipe_el_khoury/pipe_{n}.dat")
    return t[:, 1].max() / t[:, 0].max(), length(t[:, 1], t[:, 6], t[:, 5])


def rome(n):
    path = D / f"rotating_pipe_dns/stats_inn_Retau{n}_N0.dat"
    t = np.loadtxt(path)
    y, S, uv = t[:, 0], np.abs(t[:, 9]), np.abs(t[:, 8])
    slope = np.polyfit(y, S + uv, 1)
    return -1 / slope[0], length(y, S, uv)


def bernardini():
    rows = []
    for s in (D / "channel_dns_bpo2014/bpo_chann180.dat").read_text().splitlines():
        try:
            rows.append([float(v) for v in s.split()[:3]])
        except ValueError:
            pass
    t = np.array([r for r in rows if len(r) == 3])
    t = t[np.r_[True, np.diff(t[:, 1]) > 0]]
    Rt = t[-1, 1] / t[-1, 0]
    S = CubicSpline(t[:, 1], t[:, 2])(t[:, 1], 1)
    return Rt, length(t[:, 1], S, 1 - t[:, 0] - S)


def layer():
    t = np.loadtxt(D / "bl_dns/vel_4060_dns.prof", comments="%")
    return length(t[:, 1], t[:, 12], t[:, 6])


LM = D / "wall_budget_dns/channel_lee_moser"
refs = mean_file(LM / "LM_Channel_5200_mean_prof.dat")[1], layer()
cases = {"pipe, El Khoury": khoury(180), "pipe, Xiao N 0": rome(180), "channel, Lee & Moser": mean_file(D / "channel_dns_lm2015/LM_Channel_0180_mean_prof.txt"),
         "channel, Bernardini": bernardini(), "pipe, El Khoury 550": khoury(550), "pipe, Xiao N 0 500": rome(500),
         "channel, Lee & Moser 550": mean_file(D / "channel_dns_lm2015/LM_Channel_0550_mean_prof.txt"),
         "pipe, El Khoury 1000": khoury(1000), "channel, L & M 1000": mean_file(LM / "LM_Channel_1000_mean_prof.dat")}
print("case                      Re_tau | fall at y+", *AT, "| mean, reference channel 5200, layer 1272 | Re_tau x means")
for name, (Rt, l) in cases.items():
    f, g = (-np.log(l / r) for r in refs)
    print(f"{name:25s} {Rt:6.1f} |", " ".join(f"{np.interp(a, G, f):6.3f}" for a in AT), f"| {f.mean():6.3f} {g.mean():6.3f} |",
          f"{Rt * f.mean():5.1f} {Rt * g.mean():5.1f}")
print("\n1 - l pipe / l channel, %, at y+", *AT, "| mean")
low = list(cases)[:4]
pairs = [(p, c) for p in low[:2] for c in low[2:]] + [(list(cases)[4], list(cases)[6]), (list(cases)[7], list(cases)[8])]
for p, c in pairs:
    q = 100 * (1 - cases[p][1] / cases[c][1])
    print(f"{p} / {c}: ", " ".join(f"{np.interp(a, G, q):5.1f}" for a in AT), f"| {q.mean():5.1f}")
for a, b in ((low[0], low[1]), (low[3], low[2])):
    q = 100 * (1 - cases[a][1] / cases[b][1])
    print(f"same geometry, two codes, {a} / {b}: ", " ".join(f"{np.interp(x, G, q):5.1f}" for x in AT), f"| {q.mean():5.1f}")
