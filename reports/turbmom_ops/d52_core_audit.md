# D52 audit — the contradiction is interior

Queue 7, main 3873367. The prediction at b5d070a was that removing
Hoyas–Oberlack entirely would leave the D52 sign failure in both Lee–Moser
boxes using two calculations of production. D52's published verdict was
already known. This is a robustness check.

## Weak point and a stronger test

In validation/turbmom_d52_algebra.py lines 89–104, np.interp at 1 returns
the last Lee–Moser sample, y/h = 0.9936936. The quoted centre values
0.631 and 0.600 are proxies. No supplied row measures the exact centre.

D52 §4.1 gives p = u² du/ds, dp/ds = μ(1−u⁻²), s = ln y and
R = P/ε = u⁻². Assume A1–A4 in the symmetric core, u positive, μ positive
and p zero at the centre. If u there is 1, local uniqueness at (1,0)
forces the constant solution. Otherwise p² = 2μ[F(u)−F(u_c)] with
F(u)=u³/3−u. Its strict minimum at 1 for positive u forbids reaching 1.
Thus **two interior samples cannot straddle R = 1**. More generally if
the inner sample nearer the centre has R < 1, then u > 1 throughout,
dp/ds > 0 and p < 0 short of the centre. R must increase toward it.
Neither test uses a measured centre value.

## Check

[Lee & Moser 2018 data and conventions](../../data/couette_dns_lee_moser2018/README.md),
Reτ ≈ 500, same-grid measurements. The [script](../../validation/turbmom_d52_core_audit.py)
reads the budget directly and independently reconstructs P = −uv dU/dy
in wall units. Both use the same dissipation. The [log](../../validation/turbmom_d52_core_audit.log)
lists each station and the closest centre samples. For y/h ≥ 0.2 the
largest absolute R discrepancy across both boxes is below 0.000008.

| Box | R at 0.500159 | R at 0.805745 | Left lower | Right upper |
|---|---:|---:|---:|---:|
| 100π | 1.053861 | 0.726588 | 1.016301 | 0.762216 |
| 20π | 1.058842 | 0.704733 | 1.011246 | 0.742898 |

The last two columns move budget P and ε independently by three published
sampling standard deviations each in adverse directions. This is a
sensitivity envelope with no assumed covariance or confidence level.
Both still straddle unity. The weaker ordering violation exceeds 0.25
even on alternating half-grids (both offsets). Subsampling tests station
choice only. It cannot measure DNS discretization bias.

The joint assumptions fail on these profiles. The test neither singles out
one assumption nor validates a replacement. The two boxes share a solver
and Reynolds number. No high-Re inference or benchmark change follows.
