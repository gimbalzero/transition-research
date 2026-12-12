# D49 audit of the height weighting

Pinned source: `a3d749d`. Standing queue item 7.

Replay the merged D49 script. Check whether its log/core contrast in
`l_m/w` survives weighting equally by height and by log height, since the
original summaries weight the available horizon samples equally. Compare
both tabulated grids over common supported intervals, with no extrapolation.
Use D49's lower-edge sweep from y+ 30 to 100 and its core interval. State the
relative error forced by the gap between the two window summaries. Work only
with the existing results and no new model, parameters, or data.

## Result

For Re_tau 2004, the log-to-core ratio stays above one after changing the
weighting. At the declared y+ 60 lower edge the ratio is 1.271 with uniform
height weighting and 1.283 with uniform log-height weighting, versus 1.264
with the original equal-sample weighting. Across both spatial weights and
all six lower edges, the finer-grid ratios span 1.191–1.285. The largest
change in those ratios between the two tabulated wall-normal grids is
0.07%. The closest agreement is obtained using the earliest lower edge
(y+ 30) with log-height weighting.

| Weight at y+ 60 | Mean log l_m/w | Mean core l_m/w | Log/core ratio |
| --- | ---: | ---: | ---: |
| D49 equal horizon samples | 0.283 | 0.224 | 1.264 |
| Uniform height | 0.2819 | 0.2217 | 1.2711 |
| Uniform log height | 0.2841 | 0.2215 | 1.2826 |

This gives an interpretable error bound on the existing diagnostic.
For positive window-average required coefficients a > b, the smallest
possible worst relative error when one constant c represents them both is
(a − b)/(a + b). Indeed, to have relative errors at most e, c must lie
both above a(1 − e) and below b(1 + e); equality is achievable with
c = 2ab/(a + b). Starting with the smallest log average and the largest
core average over the tabulated grids, and allowing ±0.0005 for the printed
l_m/w values, still requires at least 11.74% or 12.18% error in one of the
two window-average coefficients at y+ 60, depending on the weight. The
smallest floor over all tested lower edges and weights is 8.50%.
The same bound is a necessary lower bound on any uniform pointwise
relative error over the interpolated windows, since a pointwise bound
would imply a bound on both weighted-average coefficients. It is a
diagnostic bound under D49's assumptions, with no model calibration.

## Method and limits

The reduction uses the two printed first-reach, 48-beta, 200-mode tables
per Reynolds number from the committed D49 log. D49's row average treats
each retained horizon as a sample, which gives different influence to
different heights when the optimal response migrates unevenly. The audit
integrates the piecewise-linear interpolant of l_m/w in either y/h or
ln(y/h), then divides by the window length in that coordinate. The grid
comparison uses identical supports for each Reynolds number. The core
ends at y/h 0.5308 for Re_tau 2004 and 0.5356 for the lower-Re case
because the tabulated optima end before the original 0.55 edge. The
calculation uses rounded tabulated heights and spanwise wavenumber,
horizon, and mode choices from the reference tables. Only the
wall-normal grid and window weighting are varied in this companion
calculation. The rounding allowance above applies to the tabulated
coefficient values.

For the lower Reynolds number (547 in the log, approximately 546 in
D49), the ratios are 1.045–1.122 over the nonempty windows. At y+ 60
there are only two interior tabulated points per grid, and at y+ 80 the
entire interval lies between tabulated points. The y+ 100 interval is
empty. These are interpolant diagnostics and leave D49's lower-Re
verdict unresolved.

D49's original scope still applies. This comparison concerns the
molecular-viscosity, streamwise-uniform streak envelope-width diagnostic
on the two measured channel means. It supplies no test of an
eddy-viscosity operator, other width or height definitions, or a new
flow. The companion log can be replayed with
`validation/turbmom_d49_height_weight_audit.py`.
