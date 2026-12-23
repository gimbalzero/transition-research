"""The finding of ideas/buffer_layer_uniform_fall.md, from simulation data alone: f(y+) = -ln[ l / l_ref ] at y+ 5 to 40, with
l = sqrt(-uv)/(dU/dy) in wall units and l_ref the channel at Re_tau 5200 (Lee & Moser 2015).  No model, no line.  For each flow: f at seven
heights, its mean, its spread (largest minus smallest over the mean), the same spread against another reference (channel Re_tau 1000),
the change of the mean when -uv comes from the total-stress balance instead of the table, Re_tau f at y+ 5 and 40, and, for comparison,
the spread of -ln of the local stress over the same heights.  Ratios only."""
import sys

import numpy as np

sys.argv = ["", "none"]
import low_re_refit as T  # noqa: E402

ROOT, cause = T.ROOT, T.cause
AT = np.array([5, 8, 10, 15, 20, 30, 40.0])
NAMES = (("channel 109", "CH12__PG.WL6"), ("channel 150", "CH12__PG.WL7"))


def at(y, S, uv):
    keep = (y > 1) & (y < 80)
    return np.interp(AT, y[keep], np.sqrt(np.abs(uv[keep])) / np.abs(S[keep])), np.interp(AT, y[keep], np.abs(S[keep]) + np.abs(uv[keep]))


def lm(n):
    m = np.loadtxt(cause.B / f"channel_lee_moser/LM_Channel_{n}_mean_prof.dat", comments="%")
    f = np.loadtxt(cause.B / f"channel_lee_moser/LM_Channel_{n}_vel_fluc_prof.dat", comments="%")
    return m[:, 1], m[:, 3], f[:, 5], m[-1, 1] / m[-1, 0]


ref = at(*lm(5200)[:3])[0]
second = at(*lm(1000)[:3])[0]
flows = []
for name, file in NAMES:
    k = T.first.kasagi(file)
    flows.append((name, k["yf"], k["S"], k["uv"], k["Rt"]))
for n in (180, 360, 550, 1000):
    t = np.loadtxt(cause.B / f"pipe_el_khoury/pipe_{n}.dat")
    flows.append((f"pipe {n}", t[:, 1], t[:, 6], t[:, 5], t[:, 1].max() / t[:, 0].max()))
flows.append(("channel 1000", *lm(1000)))
for n in ("0670", "1000", "2000", "4060"):
    t = np.loadtxt(ROOT / f"data/bl_dns/vel_{n}_dns.prof", comments="%")
    flows.append((f"layer {t[-1, 1] / t[-1, 0]:.0f}", t[:, 1], t[:, 12], t[:, 6], None))
print("f at y+  " + "".join(f"{a:7.0f}" for a in AT) + "   mean  spread  spread, other reference | local stress: spread | Re_tau f at y+ 5, 40 | balance: change of mean")
for name, y, S, uv, Rt in flows:
    l, stress = at(y, S, uv)
    f = -np.log(l / ref)
    g = -np.log(stress)
    o = -np.log(l / second)
    line = f"{name:13s}" + "".join(f"{v:7.3f}" for v in f) + f" {f.mean():6.3f}"
    if Rt is None:
        print(line + f"   not meaningful: mean stress fall {g.mean():.3f}")
        continue
    balance = at(y, S, np.maximum(1 - y / Rt - np.abs(S), 0))[0]
    other = "    -" if name == "channel 1000" else f"{np.ptp(o) / o.mean():5.2f}"
    print(line + f" {np.ptp(f) / f.mean():7.2f} {other} | {np.ptp(g) / g.mean():5.2f} | {Rt * f[0]:5.1f} {Rt * f[-1]:5.1f} | "
          f"{np.mean(-np.log(balance / ref)) - f.mean():+.3f}")
