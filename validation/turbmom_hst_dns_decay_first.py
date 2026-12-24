"""The first setup of check 3 (reports/turbmom_ops/b1d/hst_dns.md, "Missed"), kept so that it can be replayed.

**Not a valid trial: the check requires k_max eta >= 1.5** and this setup gives less.  Same quantities as check 3, on
64^3, k_peak 4, energy 1.5, t = 0 to 1.  The valid setup is in turbmom_hst_dns_checks.py."""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import hst_dns  # noqa: E402


def anisotropy(row):
    R = np.array([row[f"R_{n}"] for n in hst_dns.NAMES])
    return max(abs(R[:3] / (2 * row["k"]) - 1 / 3).max(), abs(R[3:] / (2 * row["k"])).max())


def main():
    sim = hst_dns.HST((64, 64, 64), (2 * np.pi,) * 3, S=0.0, nu=0.02, workers=1).random_field(2, 4.0, 1.5)
    rows = [sim.sample()]
    while sim.t < 1.0 - 1e-9:
        sim.step(dt=min(0.01, 1.0 - sim.t))
        rows.append(sim.sample())
    t, k, eps = (np.array([r[x] for r in rows]) for x in ("t", "k", "eps"))
    gap = abs(k[0] - k[-1] - np.sum(0.5 * (eps[1:] + eps[:-1]) * np.diff(t))) / (k[0] - k[-1])
    res = max(max(abs(r[f"residual_{n}"]) for n in hst_dns.NAMES) / r["eps"] for r in rows)
    print("first setup of check 3 -- NOT A VALID TRIAL: the check requires k_max eta >= 1.5")
    print(f"decaying isotropic turbulence, 64^3, t = 0 to 1, k {k[0]:.3f} to {k[-1]:.3f}, k_max eta >= "
          f"{min(sim.kmax_eta(e) for e in eps):.2f}: energy balance {gap:.1e} (limit 1e-3), largest abs(b) "
          f"{max(anisotropy(r) for r in rows):.4f} (limit 0.02), of which the initial field has {anisotropy(rows[0]):.4f}; "
          f"budget residual / eps {'below 1e-10' if res <= 1e-10 else f'{res:.1e}'}")


if __name__ == "__main__":
    main()
