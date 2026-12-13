# Freeze: measuring the eddy-shape function from channel simulations (no model)

Owner sandbox, 2026-12-13. Written and pushed before any spectrum file is downloaded. Seen so far: the archive's
directory listings, its README and the three plane-height summaries. Screen-grade.

## What is measured
`PRESSURE_giveback.md` reduced the unknown to the shape and size distribution of the stress-carrying eddies. The
public archive of the Hoyas-Jimenez channels (torroja.dmt.upm.es, `channels/data/spectra`) holds two-dimensional
spectra in the wall-parallel wavenumbers `(k_x, k_z)` of `uu`, `vv`, `ww` and the cospectrum of `uv`, at fixed
heights, for `Re_tau` = 547, 934, 2003. Cite del Alamo, Jimenez, Zandonade & Moser (2004) and Hoyas & Jimenez (2006).
From each plane and each quantity `q` in (`vv`, `-uv`, `uu`, `ww`):
- shape factor `a_q = sum(q k_x^2/(k_x^2 + k_z^2)) / sum(q)` (0 for eddies infinitely long in the stream direction,
  1/2 for eddies with no preferred horizontal direction, 1 for eddies infinitely wide);
- size `m_q = y x` (the wall-parallel wavenumber below which half of `q` lies);
- the distribution of `q` over `ln(k_x y)`, `ln(k_z y)` on a fixed logarithmic grid (stored, for later use).
The mode `k_x = k_z = 0` is excluded. This is the wall-parallel shape only; nothing is said about the wall-normal
structure.

## What the equations predict about it (statement F1 of the reset note, exact scaling symmetry)
In the logarithmic layer every two-point function depends on separations over `y` only. So `a_q` and `m_q` are
**the same at every height in the layer and at every Reynolds number**, for the quantities carried by eddies that
scale with `y`. `vv` and `-uv` are carried by such eddies; `uu` and `ww` also contain motions much larger than `y`
and are not expected to collapse.

## Planes (fixed now)
Window `y+ >= 99` and `y/h <= 0.2`: `Re_tau` 2003 planes 8, 9, 10, 11; 934 planes 8, 9; 547 plane 8 (seven planes).
Reported outside the window: 2003 planes 12, 13; 934 plane 10; 547 plane 9.

## Self-checks
- For each plane the sum of each spectrum, in the convention that reproduces it, equals the committed profile value
  of `uu`, `vv`, `ww`, `uv` at that height within 2% (the storage convention, one-sided or two-sided sums, is not
  stated in the README; the convention is chosen on the `uu` of one plane and then held for everything else).
- The shape factors change by less than 2% when the highest quarter of the wavenumbers in each direction is dropped.

## Criterion: "a universal shape exists at this level"
Across the seven window planes: spread (largest minus smallest, over the mean) of `a_vv` and of `a_uv` at most 10%
each; spread of `m_vv` and of `m_uv` at most 20% each. `uu` and `ww` are reported, not scored. If the criterion
fails, the departure is recorded with its trend (with height or with Reynolds number), and "one universal shape"
is recorded as not supported by these data at these Reynolds numbers.

No value of `a` or `m` is predicted; this is a measurement and a test of one exact symmetry.
