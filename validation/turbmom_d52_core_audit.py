"""Queue 7, D52. Lee & Moser (2018), data/couette_dns_lee_moser2018/README.md."""
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1] / "data" / "couette_dns_lee_moser2018"


def audit(box):
    def load(key):
        return np.loadtxt(ROOT / f"LM_Couette_R0500_{box}_{key}.txt", comments="%")

    budget = load("RSTE_k_prof")
    spread = load("RSTE_k_stdev")
    mean = load("mean_prof")
    stress = load("vel_fluc_prof")
    for table in (spread, mean, stress):
        np.testing.assert_allclose(table[:, :2], budget[:, :2], rtol=1e-12)
    y, yp = budget[:, :2].T
    assert np.all(np.diff(y) > 0) and y[-1] < 1
    p, e = budget[:, 2], budget[:, 7]
    dp, de = spread[:, 2], spread[:, 7]
    alt = -stress[:, 5] * mean[:, 3]
    core = y >= 0.2
    assert np.all(yp[core] > 50) and np.all(e[core] > 3*de[core])
    print(box, "maximum |P_budget-P_shear|/epsilon for y/h >= 0.2",
          f"{np.max(np.abs(p[core]-alt[core])/e[core]):.6g}")
    print("target nearest_y/h y+ budget shear budget_lo3 budget_hi3")
    for target in (0.2, 0.3, 0.4, 0.5, 0.8, 0.9, 0.95, 1.0):
        i = np.argmin(abs(y-target))
        print(f"{target:.2f} {y[i]:.7f} {yp[i]:.2f} {p[i]/e[i]:.6f} "
              f"{alt[i]/e[i]:.6f} {(p[i]-3*dp[i])/(e[i]+3*de[i]):.6f} "
              f"{(p[i]+3*dp[i])/(e[i]-3*de[i]):.6f}")
    for stride, offset in ((1, 0), (2, 0), (2, 1)):
        idx = np.arange(offset, len(y), stride)
        left, right = [idx[np.argmin(abs(y[idx]-t))] for t in (0.5, 0.8)]
        lo = (p[left]-3*dp[left])/(e[left]+3*de[left])
        hi = (p[right]+3*dp[right])/(e[right]-3*de[right])
        print(f"stride {stride} offset {offset}: y/h {y[left]:.6f} to {y[right]:.6f}, "
              f"lower minus upper {lo-hi:.6f}, right upper {hi:.6f}")
        assert lo > hi and hi < 1 and alt[left]/e[left] > alt[right]/e[right]
        for v in (p, alt):
            assert v[right]/e[right] < 1
            assert v[idx[-1]]/e[idx[-1]] < v[right]/e[right]


if __name__ == "__main__":
    for case in ("100PI", "020PI"):
        audit(case)
