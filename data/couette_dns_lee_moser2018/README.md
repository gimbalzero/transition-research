# Plane Couette DNS at Re_τ ≈ 500 (Lee & Moser 2018): mean, stresses and budgets

M. Lee and R. D. Moser (2018), *Extreme-scale motions in turbulent plane Couette flows*, J. Fluid Mech. 842,
128–145, https://doi.org/10.1017/jfm.2018.131. Files from the authors' data page (University of Houston mirror,
https://lee.me.uh.edu/?p=142; original http://turbulence.oden.utexas.edu/couette2018/), downloaded 2026-12-11,
committed unchanged. The file headers ask users to cite the paper above.

| Files | Box | Re_τ |
|---|---|---|
| `LM_Couette_R0500_100PI_{mean,vel_fluc,RSTE_k,RSTE_uv}_prof.txt` | 100π × 2 × 5π δ | 501.37 |
| `LM_Couette_R0500_020PI_{…}_prof.txt` | 20π box | 502.635 |

Each file is the lower half (0 ≤ y/δ ≤ 1, 128 points), normalised by u_τ and ν except y/δ. The k budget
(`RSTE_k`) columns are y/δ, y⁺, production, turbulent transport, viscous transport, pressure strain, pressure
transport, viscous dissipation (positive), balance. Means, stresses and budgets come from the same run and the same
u_τ, so no unit conversion is needed between them.

Used by Result 101 (reports/turbmom_results/R101.md).

`*_stdev.txt` files (added after the R101 gate): the authors' estimated standard deviations of the same statistics
(same columns as the profiles, including the balance column), used by R101 as the measurement (sampling) spread.
