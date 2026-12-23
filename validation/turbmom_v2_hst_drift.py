"""Drift test in ln k for the R = -1 pilot (reports/turbmom_ops/b1d/v2_hst_plan.md, line 11), on made-up records. Nothing is simulated.
Rule: the 300 recorded shear times after the discard, S t 100 to 400; halves 100 to 250 and 250 to 400; five blocks of 30 in each; a block's value is
the mean of ln k over the block; two-sample t test with pooled variance, 8 degrees of freedom; pass if p > 0.01.
For the production records (3000 or more) the joint test of section 4 is used instead: whole record, two halves, blocks of 40, seven numbers, p > 0.01."""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.stats import ttest_ind

from turbmom_v2_hst_rehearsal import accept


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
