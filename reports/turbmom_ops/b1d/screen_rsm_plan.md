# Screen S-RSM: is a transported-stress model worth deriving from?

Written 2026-12-22 before any solve on these flows. Screen-grade: it decides where to spend time and is never evidence.
Candidate: the elliptic-blending model exactly as published (`src/turbmom/b1d_rsm.py`, `rsm_equations.md` on branch
`claude/b1d-stress-transport`, 49cc64d), one constant set, nothing tuned. It counts 4 in the register (one set, four flows).
No point is a benchmark row. The injection/suction flow is not touched.

| Flow | Points (inputs) | Compared with | Quantity |
|---|---|---|---|
| spanwise-rotating channel | the rows of `brethouwer2017_table1.dat` at Re_b 20000 (as listed there) with Ro nearest 0.15, 0.45, 0.9 and 1.5 | that table | u_τ on each wall |
| curved channel | Re_b 40000, r_c/H 40.5, 20, 10, 6, 3 | `R*_Re40000_stats_out.dat` | C_f on each wall |
| axially rotating pipe | the Re_b of the Re_τ0 1140 series, N 0, 0.25, 0.5, 1, 2, 4 | `summary_all_cases.dat`; swirl from the profile files | λ relative to N = 0; exponent of the swirl profile over r/R 0.3-0.7 |
| plane Couette | Re_τ 700 | C_f interpolated (straight line in the logarithms) between the Lee & Moser cases 507 and 986 | C_f |

**Expected, from published work:** right trends everywhere; within 5% at mild rotation and curvature; the stable side of the
rotating channel relaminarises too early from Ro 0.45 on; the rotating pipe loses too much friction from N 1 on; Couette
C_f 3-15% low, because the large rolls are not in a 1-D mean closure.

"Friction" is the wall stress (C_f, λ, or u_τ²); every wall counts by itself.

**Lines, fixed now.** Mild points: Ro 0.15; r_c/H 40.5 and 20; N 0.25 and 0.5.
- *Keep the foundation* if at least 3 of the 4 flows are inside: friction within 5% on every mild point of the first three;
  Couette within 5%.
- *Drop it as it stands* if two or more of the four flows have an error above 15% at a mild point (Couette: above 15%), or
  are laminar at a mild point.
- In between: keep it only if the failing term can be named from the budgets of the same solves.
Strong points are reported and decide nothing; they show which term must change.

**Numerics.** Grids 200 and 400 (doubling on until wall friction changes by less than 0.5%), two starts, status words as in
SPEC section 4. An unconverged or start-dependent point is reported as such, and counts as outside.

**Corrections before the solves they touch (2026-12-22).** (1) Couette: the two cases are from Pirozzoli, Bernardini & Orlandi
2014 (Re_τ 509.47 and 989.39 in the files), not Lee & Moser; both are also benchmark-row flows, so this point is not blind.
(2) Curved channel: the simulation holds the r-weighted mean velocity at 1 (the plain gap mean is up to 0.17% lower), so that
mean is the primary definition of Re_b here and the gap mean is printed beside it. (3) Rotating pipe: λ at N = 0 is column 17
of the summary file, column 12 beside it. No line above changes.
