"""Rise of S+ at the lowest Reynolds numbers: ../carried_wall_pattern.md section 6 (line committed first).
Needs CH12__PG.WL6 and .WL7 (thtlab.jp) in data/sources/kasagi, kept local by the database's terms; only g is printed."""
import re

import numpy as np
from scipy.optimize import minimize_scalar

import shear_rise as R

E = .024


def iwamoto(n):
    text = (R.D / f"sources/kasagi/CH12__PG.WL{n}").read_text(errors="replace")
    rt = float(re.search(r"Re_tau = 2?\*?delta\*\w+/nu = ([\d.]+)", text).group(1))
    lines, i = text.splitlines(), 0
    head = re.compile(r"# j +y/delta +y\+ +-uv +d\(u_mean\)/dy")
    i = next(k for k, s in enumerate(lines) if head.match(s))
    rows = []
    for s in lines[i + 1:]:
        try:
            rows.append([float(v) for v in s.split()[:5]])
        except ValueError:
            if rows:
                break
            continue
        if len(rows[-1]) < 5:
            rows.pop()
            if rows:
                break
    t = np.array(rows)
    t = t[np.argsort(t[:, 2])]
    bal = np.max(np.abs(t[:, 3] + t[:, 4] - (1 - t[:, 2] / rt)))
    return rt, R.interp(t[:, 2], t[:, 4]), bal


ref = R.lee("wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat")[1]
g = lambda S: float(np.mean(np.log(S / ref)))
low = {n: iwamoto(n) for n in (6, 7)}
B = "channel_dns_bpo2014/bpo_chann"
c183 = [g(S) for _, S in (R.lee("channel_dns_lm2015/LM_Channel_0180_mean_prof.txt"), R.pirozzoli(B + "180.dat", 10), R.hoyas(180))]
c547 = [g(S) for _, S in (R.lee("channel_dns_lm2015/LM_Channel_0550_mean_prof.txt"), R.hoyas(550), R.pirozzoli(B + "550.dat", 10))]
pipes = [(181.2, np.mean([g(R.khoury(180)[1]), g(R.rome(180)[1]), g(R.pipe21(180)[1])])), (361.2, g(R.khoury(360)[1])),
         (514., np.mean([g(R.rome(500)[1]), g(R.pipe21(500)[1]), g(R.khoury(550)[1])]))]
chan = [(low[6][0], g(low[6][1])), (low[7][0], g(low[7][1])), (183.8, np.mean(c183)), (546.7, np.mean(c547))]
print("channel: " + "; ".join(f"Re_tau {a:.1f} (p+ {1/a:.4f}) g {v:+.3f}" for a, v in chan))
print("pipe:    " + "; ".join(f"Re_tau {a:.1f} (p+ {2/a:.4f}) g {v:+.3f}" for a, v in pipes))
print(f"total stress of the two low channels misses the straight line by at most {max(low[n][2] for n in low):.4f}")
print("g by height, y+ 10 to 40: channel " + "; ".join(f"{low[n][0]:.0f}: " + " ".join(f"{v:+.3f}" for v in np.log(low[n][1] / ref)) for n in low))
d1 = pipes[0][1] - chan[0][1]
print(f"\nQ1 pipe 181 less channel {chan[0][0]:.0f}: {d1:+.3f} (dead below -{E}): " + ("DEAD" if d1 < -E else "not dead"))
miss = []
for z in (0., -.018):
    (a, u), (b, v) = pipes[:2]
    x = 2 * chan[1][0]
    q = z + (u - z) * ((v - z) / (u - z))**(np.log(x / a) / np.log(b / a))
    miss.append(q - chan[1][1])
    print(f"Q2 zero {z:+.3f}: pipe at {x:.0f} by interpolation {q:+.3f}, channel at {chan[1][0]:.0f} {chan[1][1]:+.3f}, difference {miss[-1]:+.3f}")
print("Q2: " + ("DEAD" if min(map(abs, miss)) > E else "not dead"))
print("p+ alone: " + ("CLOSED" if d1 < -E or min(map(abs, miss)) > E else "UNDECIDED"))
print("\nDescription only: one factor F, pipe at Re_tau/F on the channel's curve")
for z in (0., -.018):
    lx, ly = np.log([a for a, _ in chan]), np.log([v - z for _, v in chan])
    left = lambda F: np.array([v - z - np.exp(np.interp(np.log(a / F), lx, ly)) for a, v in pipes])
    s = minimize_scalar(lambda F: (left(F)**2).sum(), bounds=(1., pipes[0][0] / chan[0][0]), method="bounded")
    each = []
    for a, v in pipes:
        each.append(a / np.exp(np.interp(-np.log(v - z), -ly, lx)))
    print(f"   zero {z:+.3f}: F {s.x:.2f}, left over " + " ".join(f"{v:+.3f}" for v in left(s.x)) + "; F of each pipe alone: " + " ".join(f"{v:.2f}" for v in each))
