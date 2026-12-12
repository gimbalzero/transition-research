# D53 interpolation audit

Standing queue 7, D53 revision 2 at ca636c1. Before replay or calculation,
freeze the following diagnostic on seen data. Hold the columns, group
definitions and thresholds fixed. For each joint match, maximize the
step measure over all nonnegative weights summing to one that reproduce
the hump coordinates. Divide the hump measure by that maximum. This
gives the smallest possible ratio under convex interpolation per query.
A row survives if at least three points match and their lower median
(ordinary median of the pointwise bounds) exceeds the original threshold.
Report all 27 rows. Cross-check by enumerating simplices and solving
linear programs. Also count coverage for each roof angle separately.
This tests sensitivity to the interpolator only. No new law or score.

## Finding

**10 of 13 reported joint exclusions survive.** The strongest evidence is
the momentum-thickness normalization. All three measures survive both
with and without the curvature coordinate. Only four and three hump
columns, respectively, enter those medians. Neither comparison has
three matches using the 6° roof alone. Counts refer to matched columns,
not independent experiments.

| Reading sensitive to interpolation | Delaunay | Minimum median | Threshold |
|---|---:|---:|---:|
| Mixing length / vorticity thickness | 1.812 | 1.537 | 1.663 |
| Same, adding curvature | 1.672 | 1.504 | 1.663 |
| Peak stress, stress half-height width for matching | 2.117 | 1.667 | 1.920 |

For vorticity thickness, the peak-stress and eddy-viscosity ratios stay
above 1.92 even with curvature (minimum medians 1.997 and 2.153).
The other five scored readings stay below threshold. All nine pressure
readings have fewer than three matches. The lone pressure match for
vorticity thickness requires pooling the roof angles.

## Verification and limits

At a fixed hump coordinate b, append a one to b and each step column
of A. With positive step measures v, maximizing v·w subject to Aw=b
and w≥0 minimizes the ratio. A linear optimum occurs on a basic
feasible support. Enumeration and HiGHS agreed on all pooled matches
and maxima to relative tolerance 1e−8 plus absolute 1e−11. Each target
can pick its own weights, so the ordinary median of these minima is
attainable in this relaxed family. One shared triangulation need not
attain it. The sensitive rows depend on extra interpolation restrictions.
The surviving rows still depend on measured coordinates, D53's chosen
tolerances and sample set. This cannot rule out arbitrary nonlinear
functions or identify a missing physical variable.

The pinned D53 replay passed. The [audit](../../validation/turbmom_d53_convex_audit.py)
reuses its column extraction and tests interpolation independently.
[All rows and coverage](../../validation/turbmom_d53_convex_audit.log).
