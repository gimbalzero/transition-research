"""Drift test in ln k for the R = -1 pilot (reports/turbmom_ops/b1d/v2_hst_plan.md, line 11), on made-up records. Nothing is simulated.
Rule: the 300 recorded shear times after the discard, S t 100 to 400; halves 100 to 250 and 250 to 400; five blocks of 30 in each; a block's value is
the mean of ln k over the block; two-sample t test with pooled variance, 8 degrees of freedom; pass if p > 0.01.
Production records (3000 or more) have the joint test of section 4 with line 13's blocks: turbmom_v2_hst_blocks.py. Parts 2 to 4 here are the way to it:
blocks of 40, and a block length taken from the pilot; both were dropped."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.stats import ttest_ind

from turbmom_v2_hst_rehearsal import accept, campaign, world


def records(n, T, apart, rng, p=1):
    """n records of T samples (one per shear time), unit fluctuation, one independent sample every `apart` shear times"""
    a = np.exp(-2 / apart)
    x = np.empty((n, T, p))
    x[:, 0] = rng.normal(size=(n, p))
    for i in range(1, T):
        x[:, i] = a * x[:, i - 1] + np.sqrt(1 - a * a) * rng.normal(size=(n, p))
    return x


def pilot(x):
    b = x[:, :300, 0].reshape(len(x), 10, 30).mean(2)
    return ttest_ind(b[:, :5], b[:, 5:], axis=1).pvalue > .01


def mixed(n, T, apart, slow_only, rng):
    """seven numbers, the first is ln k; slow_only: the others are independent every 20 shear times"""
    x = records(n, T, apart, rng, 7)
    if slow_only and apart != 20:
        x[:, :, 1:] = records(n, T, 20, rng, 6)
    return x


def independence(x):
    """shear times per independent sample, per record and number: 1 + 2 sum of the autocorrelation up to its first zero"""
    T = x.shape[1]
    F = np.fft.rfft(x - x.mean(1, keepdims=True), 2 * T, axis=1)
    c = np.fft.irfft(abs(F)**2, axis=1)[:, :T // 2]
    c = c / c[:, :1]
    c[:, 0] = .5
    return 2 * np.where(np.cumsum(c <= 0, axis=1) == 0, c, 0).sum(1)


def verdict(x, block, least=8):
    if len(x) // block < 2 * least:
        return "not decided"
    return "pass" if accept(x, block) else "fail"


if __name__ == "__main__":
    n = 4000
    print("1. Pilot test, share of records that pass; drift: total change of ln k over the 300 shear times, over its own fluctuation (std)")
    print("   independent sample every    no drift   " + "   ".join(f"{d:.0f}" .rjust(4) for d in (1, 2, 3, 5)))
    for apart in (10, 20, 40, 80):
        row = []
        for d in (0, 1, 2, 3, 5):
            x = records(n, 300, apart, np.random.default_rng(1))
            row.append(pilot(x + d * np.linspace(0, 1, 300)[None, :, None]).mean())
        print(f"   {apart:3d} shear times              {row[0]:6.1%}   " + "   ".join(f"{v:4.0%}" for v in row[1:]))
    print("\n2. Production test (seven numbers together, blocks of 40), drift in ln k alone, 1000 records, same units over the whole record")
    for apart in (20, 40, 80):
        row = []
        for d in (0, .5, 1, 2):
            x = records(1000, 3000, apart, np.random.default_rng(2), 7)
            x[:, :, 0] += d * np.linspace(0, 1, 3000)
            row.append(np.mean([accept(r) for r in x]))
        print(f"   S t 3000, independent every {apart:2d}: passes " + ", ".join(f"drift {d}: {v:.0%}" for d, v in zip((0, .5, 1, 2), row)))

    print("\n3. Cure: block = the larger of 40 and M x the longest independence time among the seven numbers; at least 8 blocks per half, else 'not decided'")
    print("   time measured as in the run driver (autocorrelation summed to its first zero). thrown out / not decided, no drift; then the share caught (test fails) at a drift of 1 and 2 fluctuations")
    for T in (3000, 4000):
        for slow_only in (True, False):
            for apart in (20, 40, 80):
                sets = []
                for d in (0, 1, 2):
                    rng = np.random.default_rng(3)
                    f = lambda L, s: mixed(600, L, apart, slow_only, rng) + s * np.linspace(0, 1, L)[None, :, None] * (np.arange(7) == 0)
                    pil, x = f(300, 0), f(T, d)
                    sets.append((x, independence(pil).max(1), independence(x).max(1)))
                for where in ("pilot", "own", "longer"):
                    row = []
                    for M in (2, 3, 4):
                        out = []
                        for x, tp, to in sets:
                            t = tp if where == "pilot" else to if where == "own" else np.maximum(tp, to)
                            v = [verdict(r, max(40, int(np.ceil(M * ti)))) for r, ti in zip(x, t)]
                            out.append((v.count("fail") / len(v), v.count("not decided") / len(v)))
                        row.append(f"M {M}: {out[0][0]:4.1%} / {out[0][1]:4.0%}; {out[1][0]:3.0%} {out[2][0]:3.0%}")
                    med = np.median(sets[0][1] if where == "pilot" else sets[0][2] if where == "own" else np.maximum(sets[0][1], sets[0][2]))
                    print(f"   S t {T}, true time {apart} for {'ln k, 20 for the rest' if slow_only else 'all seven           '}, {where:6s} (median {med:3.0f})  " + "   ".join(row))

    print("\n4. The readings when the errors come from fewer, longer blocks (errors at 0.7 of the targets, all rules together, 300 sets): share 'varies'")
    for N in (75, 37, 25, 16):
        row = []
        for kind, i in (("all constant", 1), ("all constant", 2), ("rapid", 1), ("L", 2)):
            rng = np.random.default_rng(1)
            o = [campaign(world(kind, 0. if kind == "all constant" else 1., rng), .5**.5, 1, 1, 0, (0, 0), 0., rng, nu=N - 1) for _ in range(300)]
            row.append(np.mean([v[i] == "varies" for v in o]))
        print(f"   {N} blocks: false, rapid {row[0]:.0%}, L {row[1]:.0%}; true at full size, rapid {row[2]:.0%}, L (g1 by 60%) {row[3]:.0%}")
