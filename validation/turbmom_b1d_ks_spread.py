"""Arithmetic for reports/turbmom_ops/b1d/ks_uncertainty.md: what a change in a transitional row's k_s does to Delta U+
read on the source's own points. Source data only; no model is run and nothing is compared with one.

Slope dDeltaU+/dln(k_s+): for the DNS surfaces, between the source's neighbouring points on either side of the row
(one-sided at the end of a series); for Barros et al., a straight-line fit of the digitised points within a factor 1.5 of
the row's k_s+.
"""
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[1] / "data" / "rough_wall_transitional"


def read(name, col):
    out = {}
    for line in (D / name).read_text().split("\n"):
        if line and not line.startswith("#"):
            f = line.split()
            out.setdefault(f[0], []).append((float(f[col[0]]), float(f[col[1]])))
    return {k: np.array(sorted(v)) for k, v in out.items()}


dns, barros = read("dns_points.dat", (3, 4)), read("barros2018_digitized.dat", (1, 2))
grit_spread = 1.0 / 0.87 - 1.0            # k_s = 1.0 Sz (Busse et al. 2017) against 0.87 Sz (Thakkar et al. 2018)
# The paper gives +-3.8% of U+ or +-0.15, whichever is greater. Carried to k_s on a fully rough line (kappa 0.4): for p05
# the point is at Delta U+ about 5.0, so 0.19; for p15 0.15 stands (judge, b1d_ks_limits_gate.md).
barros_p05 = np.expm1(0.4 * 0.038 * 5.0)
barros_p15 = np.expm1(0.4 * 0.15)
print(f"spread grit {grit_spread:.3f}  propagated Barros p05 {barros_p05:.3f}  p15 {barros_p15:.3f}")

for surf, ks, spread in (("barros_p05", 5.086, barros_p05), ("barros_p15", 8.024, barros_p15),
                         ("grit", 13.05, grit_spread), ("graphite", 20.0, grit_spread),
                         ("grit", 34.8, grit_spread), ("graphite", 53.33, grit_spread)):
    if surf in dns:
        a = dns[surf]
        i = int(np.argmin(np.abs(a[:, 0] - ks)))
        lo, hi = a[max(i - 1, 0)], a[min(i + 1, len(a) - 1)]
        slope, n = (hi[1] - lo[1]) / np.log(hi[0] / lo[0]), 2
    else:
        a = barros[surf]
        m = (a[:, 0] >= ks / 1.5) & (a[:, 0] <= ks * 1.5)
        slope, n = np.polyfit(np.log(a[m, 0]), a[m, 1], 1)[0], int(m.sum())
    print(f"{surf:10s} k_s+ {ks:6.2f}: slope {slope:5.2f} ({n} points)  k_s spread {spread:.3f}  "
          f"Delta U+ {slope * np.log1p(spread):.2f}")
print(f"fully rough line, slope 1/0.4: grit spread gives Delta U+ {np.log1p(grit_spread) / 0.4:.2f}")
