# Plane jets with co-flow

Reserved by Codex for queue item 6b on `codex/turbmom-plane-jet-coflow`.
Scope: sources, growth definitions, data and reproducible extraction under
this directory. The lookup will use the half-velocity-excess width b, local
centreline excess u_s, and documented co-flow speed U_coflow. Keep
reported and inferred conventions explicit.

## Data recovered

[Bradbury & Riley (1967), JFM 27, 381–394](https://doi.org/10.1017/S0022112067000400)
measured plane jets in a moving airstream. The open McGill author copy of
[Gaskin & Wood (2001)](https://hdl.handle.net/20.500.14905/75211), figures 6–7
on PDF pages 18–19, reproduces the Bradbury–Riley experimental markers for
both the centreline excess and width on a common downstream axis. The
digitization uses the separate dot markers only. The continuous line is
Gaskin & Wood's integral model.

The plotted streamwise axis is x/L, where L is the transition length for the
jet calculated from its exit excess momentum and the co-flow speed. Figure 6
plots (U_coflow/u_s)^2 with u_s the local centreline excess above the co-flow.
Figure 7 plots b/L = 0.832 b', where b' is the dimensionless Gaussian 1/e
width and 0.832 converts it to a half-excess width. The common length scale
cancels in the slope d(b/L)/d(x/L) = db/dx. Define S_total as db/dx multiplied
by (U_coflow + u_s)/u_s and S_coflow as db/dx multiplied by U_coflow/u_s.

## Extraction and growth

The CSV is a manual reading of marker centers at the shared x/L stations
20–100 from a 155 dpi Poppler render of those PDF pages. The x stations align
with the 10-unit increments to within the plotted marker width. The script
maps pixel y coordinates through the two tick scales and estimates db/dx by
least squares over 20- and 30-unit windows. The representative velocity
ratio comes from the mean of the plotted inverse-square values in each
window. The reading bounds perturb ordinate readings by three pixels per
marker in the direction that maximizes or minimizes the fitted slope and
velocity multiplier. They describe figure-reading sensitivity, with additional
scatter from the experimental data and from choosing the fit window.

Run `python data/plane_jet_coflow/read_growth.py` to reproduce `growth.log`.
As an independent normalization check, Gaskin & Wood's Gaussian momentum
expression (Eq. 33) gives 0.98–1.05 across the paired readings, with unity
expected under its assumptions.

| x/L fit window | Representative u_s/U_coflow | db/dx | S_total | S_coflow |
|---|---:|---:|---:|---:|
| 20–40 | 0.394 | 0.0243 | 0.086 | 0.062 |
| 40–60 | 0.294 | 0.0184 | 0.081 | 0.063 |
| 60–80 | 0.243 | 0.0153 | 0.078 | 0.063 |
| 80–100 | 0.210 | 0.0168 | 0.096 | 0.080 |

The reproduced finite-co-flow points give S_total of 0.078–0.096 by these
fits. Reading bounds overlap across the range. This gives intermediate
observations between the still-air spatial jet and the small-deficit wake
references in D17b. The points cover u_s/U_coflow of 0.198–0.489 and are
insufficient to establish the shape or monotonicity of the transition.
No Reynolds stress or kinetic energy profiles were recovered from these
figures.

## Coverage still missing

- The publisher records for [Bradbury & Riley (1967)](https://doi.org/10.1017/S0022112067000400)
  and [Everitt & Robins (1978)](https://doi.org/10.1017/S0022112078002281) both
  returned abstract pages from their PDF links. The original full texts and
  experiment-by-experiment assignments behind the replot were not obtained.
- [Gaskin, McKernan & Xue (2004)](https://hdl.handle.net/20.500.14905/73681)
  independently compare the Bradbury–Riley centreline decay and report a
  shallow, confined jet with several levels of co-flow turbulence. Their
  published width growth figures concern concentration, so these figures
  are outside the velocity-half-width table.
- The present table has no verified spatial plane-jet DNS or LES in co-flow.
  Axisymmetric jets, variable-density jets, and temporal jets use different
  comparison rows.
