"""Paper study for a replacement of R = -1 (reports/turbmom_ops/b1d/v2_hst_second_rate.md). Made-up records only; nothing is simulated, no sealed file is read.
The rules are those of tools/hst_stationary_readings.py with the second rate changed; everything per state as in turbmom_v2_hst_mode.py."""
import os
import sys
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), str(Path(__file__).resolve().parents[1] / "tools")]
import numpy as np

import hst_stationary_readings as hst
import turbmom_v2_hst_rehearsal as rules
from turbmom_v2_hst_analysis_check import raw
from turbmom_v2_hst_drift import records
from turbmom_v2_hst_mode import eddies, gain, rest
from turbmom_v2_hst_rehearsal import A_rapid, BOX, GAP, LRR, MID, SD, SSG, rapid, size

RATE = [-1.]
plain = rules.rap
rules.rap = lambda R: plain(tuple(RATE[0] if r == -1. else r for r in R))    # the only place where the second rate enters the readings


def campaign(kind, amp, share, rng, f=.7, T=3000, apart=20):
    R = RATE[0]
    own = np.sqrt(-R / (1 + R)) if R > -1 else None                          # the mode's |v/u| where it grows
    while True:
        base, g1 = (SSG, LRR, MID)[rng.integers(3)] + rng.normal(0, .1, 4) * GAP, rng.uniform(2.6, 4.2)
        ce, ge = base + (amp * rng.choice([-1, 1], 4) * GAP if kind == "rapid" else 0), g1 * (1 + (amp * rng.choice([-1, 1]) if kind == "L" else 0))
        ra = rng.uniform(10, 25)
        re = own or ra
        a, e = eddies(0., base, g1, 0., ra), eddies(R, ce, ge, share, re)
        if a is not None and e is not None:
            break
    st, true = {}, {}
    n, sd = records(5, T, apart, rng, 11), np.append(SD, [SD[3], SD[4], SD[5], .005]) * f * np.sqrt(T / apart)
    for i, (name, v, c, r, s, q) in enumerate((("A1", a, base, 0., 0., ra), ("A2", a, base, 0., 0., ra), ("E", e, ce, R, share, re), ("A1c", a, base, 0., 0., ra), ("Ec", e, ce, R, share, re))):
        if not name.endswith("c"):
            phi = rapid(v[:3], r, c) + BOX[3:] * rng.normal(0, 1, 3)
            true[name] = np.concatenate([v[:3], phi, rest(phi, v[:3], v[3], gain(s, q, r), r)[0], [v[3]]])
        y = true[name[:-1] if name.endswith("c") else name] + n[i, :, :10] * sd
        st[name] = hst.State([(np.arange(T, dtype=float), raw(y[:, :6], y[:, 6:9], y[:, 9], .05 * np.exp(.25 * n[i, :, 10]), s, r, q))])
    return st


def share_named(kind, amp, share, n, i):
    rng, o = np.random.default_rng(1), []
    for _ in range(n):
        st = campaign(kind, amp, share, rng)
        if all(s.steady for s in st.values()):
            o.append(hst.readings(st)[0])
    return np.mean([[v[j] == "varies" for j in range(3)] for v in o], 0)


if __name__ == "__main__":
    n = int(os.environ.get("HST_SETS", 150))
    print("1. Constant coefficients at any rate: b_33 and |b| (SSG's linear part, full budget), and what the pair (0, R) determines")
    for R in (0., -.25, -.5, -.75, -1.):
        v = eddies(R, SSG, 3.4, 0., 15.)
        A = np.vstack([A_rapid(eddies(r, SSG, 3.4, 0., 15.)[:3], r) * GAP for r in (0., R)])
        s = np.append(np.linalg.svd(A, compute_uv=False), [0, 0])[:4]
        rank = np.linalg.matrix_rank(A, 1e-6)
        print(f"   R {R:+.2f}: b11 b22 b12 " + " ".join("%+.3f" % x for x in v[:3]) + f", b33 {-v[0]-v[1]:+.4f}, |b| {size(v[:3]):.4f}, S k/eps {1/v[3]:.1f}; rank {rank}"
              + (f", checks of the rapid part {6 - rank}, smallest singular value {s[rank - 1]:.3f}" if R else ""))
    print("\n2. The mode uniform along x and y: growth rate / S = sqrt(-R (1+R)) - 4 pi^2 / (S Lz^2/nu)")
    for R in (0., -.1, -.25, -.5, -.75, -.9, -1.):
        g = np.sqrt(-R * (1 + R))
        print(f"   R {R:+.2f}: " + ", ".join(f"{Re}: {g - 4*np.pi**2/Re:+.3f}" for Re in (1000, 2000, 3000)) + (f"; grows above S Lz^2/nu = {4*np.pi**2/g:.0f}" if g else "; never grows for long"))
    print(f"\n3. Share of campaigns that name a real change, all rules, S t 3000, {n} per entry, errors 0.7 of the targets. Rapid part: change in LRR to SSG gaps; L: change of g1")
    for R in (-1., -.75, -.5, -.25):
        RATE[0] = R
        a = [share_named("rapid", x, 0., n, 1) for x in (.25, .5, 1., 1.5)]
        b = [share_named("L", x, 0., n, 2) for x in (.15, .3, .45, .6)]
        print(f"   R {R:+.2f}: rapid 0.25/0.5/1/1.5 gap: " + "/".join(f"{x[1]:.0%}" for x in a) + ";  L 15/30/45/60%: " + "/".join(f"{x[2]:.0%}" for x in b)
              + ";  reading 1 at the largest: " + f"{a[-1][0]:.0%}, {b[-1][0]:.0%}", flush=True)
    print("\n4. The same with the growing mode holding a share of k at the second rate (none at R = 0), rapid full gap / g1 60%; and false 'varies' with everything constant (rapid, L)")
    for R in (-.75, -.5, -.25):
        RATE[0] = R
        for s in (.05, .20):
            a, b, c = share_named("rapid", 1., s, n, 1), share_named("L", .6, s, n, 2), share_named("constant", 0., s, n, 1)
            print(f"   R {R:+.2f}, share {s:.0%}: named {a[1]:.0%} / {b[2]:.0%}; false {c[1]:.0%}, {c[2]:.0%}; reading 1 false {c[0]:.0%}", flush=True)
