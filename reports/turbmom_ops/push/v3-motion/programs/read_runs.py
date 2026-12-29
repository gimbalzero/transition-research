"""Reads the finished runs by the lines of ../page.md section 3 and prints Q0, Q1, Q2.  Usage: python read_runs.py DIR"""
import sys
from pathlib import Path

import numpy as np

D, DROP, BLOCK, WINDOW, RE = Path(sys.argv[1]), 500.0, 250.0, 86.0, 400.0
FIVE = np.array([66.3, 66.9, 66.8, 68.4, 68.6])                                # Viswanath 2007, table 1, P2 to P6: u_tau (2 h)/nu, upper wall
BOX = {"base": (1.75, 1.2), "w09": (1.75, 0.9), "w18": (1.75, 1.8), "w24": (1.75, 2.4), "l12": (3.5, 1.2), "big": (3.5, 2.4), "fine": (1.75, 1.2)}


def means(x, n):
    m = len(x) // n
    return x[:m * n].reshape(m, n).mean(1)


res, runs = {}, {}
for name, box in BOX.items():
    b, one = [], []
    for f in sorted(D.glob(name + "_*.series.npy")):
        s = np.load(f)
        dead = s[-1, 3] < 1e-4
        k = s[s[:, 0] > DROP]
        print(f"{f.name:20s} t {s[-1, 0]:7.1f} {'DIED' if dead else 'lasts'}  friction {k[:, 5].mean() * RE:.4f}  loss {k[:, 4].mean() * RE:.4f} (laminar 1)")
        if not dead:
            b.append(means(k[:, 5], int(2 * BLOCK)))
            one += [k[:, 1], k[:, 2]]
    if b:
        b = np.concatenate(b)
        res[name] = (b.mean(), 2 * b.std(ddof=1) / np.sqrt(len(b)), len(b) * BLOCK)
        runs[name] = one
print("\nbox (pi half gaps)   friction x Re   bar    kept   speed number over the gap")
for n, (m, e, t) in res.items():
    print(f"{n:5s} {BOX[n]!s:12s} {m * RE:9.4f} {e * RE:9.4f} {t:7.0f} {2 * RE * np.sqrt(m):9.2f}")

if "fine" in res:
    d = res["base"][0] / res["fine"][0] - 1
    print(f"\nQ0 net: base against fine {100 * d:+.2f}%, bars {100 * np.hypot(res['base'][1], res['fine'][1]) / res['fine'][0]:.2f}%; line 2%")
w = np.concatenate([means(x, int(2 * WINDOW)) for x in runs["base"]])
m = np.concatenate(runs["base"]).mean()
five = (FIVE / (2 * RE)) ** 2
rw, rf = np.sqrt(np.mean((w / m - 1) ** 2)), np.sqrt(np.mean((five / m - 1) ** 2))
rng = np.random.default_rng(0)
q = [np.sqrt(np.mean((rng.choice(w, 5) / m - 1) ** 2)) for _ in range(20000)]
print(f"Q1 rms miss in friction: five motions {100 * rf:.2f}%, {len(w)} windows {100 * rw:.2f}%, ratio {rf / rw:.2f} (0.5 or less: yes; 0.8 or more: no)")
print(f"   motions one by one {np.round(100 * (five / m - 1), 1)} %; share of five random windows that do at least as well: {np.mean(np.array(q) <= rf):.3f}")
names = [n for n in res if n != "fine"]
lo, hi = 0, 0
for i, a in enumerate(names):
    for c in names[i + 1:]:
        d, e = abs(np.log(res[a][0] / res[c][0])), np.hypot(res[a][1] / res[a][0], res[c][1] / res[c][0])
        lo, hi = max(lo, d - e), max(hi, d + e)
        print(f"   {a:5s} {c:5s} differ {100 * d:5.2f}% +- {100 * e:4.2f}%")
short = [n for n in names if res[n][2] < 3000]
print(f"Q2 largest difference: at least {100 * lo:.2f}% bars off, at most {100 * hi:.2f}% bars added; line 5%: {'matters' if lo > .05 else 'does not matter' if hi < .05 else 'open'}"
      + (f"; SHORTER THAN 3000: {short}" if short else ""))
