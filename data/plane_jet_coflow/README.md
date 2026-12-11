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

## Intermediate ratios from the 2004 author manuscript

[Gaskin, McKernan & Xue (2004), J. Hydraul. Res. 42, 531–540](https://doi.org/10.1080/00221686.2004.9641222)
published velocity measurements in the **left** panels of figs. 6 and 8.
The right panels give concentration and were excluded. The [open McGill
author manuscript](https://hdl.handle.net/20.500.14905/73681) reproduces
Bradbury & Riley's low-turbulence points at `x/L = 2–12`, upstream of the
`x/L = 20–100` values recovered in the first pass. Its shallow-flume
measurements span ambient turbulence intensities of 5–15%. The flume depth
was 25 mm, co-flow speed 50 mm/s, and the paper reports jet exit speed
180 mm/s and jet Reynolds number 1200. The zero-turbulence flume control has
concentration measurements only. No shear-stress or full kinetic-energy
data were recovered.

### Extraction and normalisation

The [raw vector table](gaskin2004_fig6_fig8_vector.csv) records paired marker
centres and PDF drawing sequence numbers from pages 23 and 25 of the 27-page
author manuscript. Its SHA-256 is
`7bc7d875a2ef7c76b7be436359b1e9019bf0a07e2c4fba466ec3fc87ef48a082`.
The sequence numbers come from PyMuPDF `page.get_drawings()`. A bounding-box
centre gives the triangle, cross-on-square, and square readings. For plus
markers, the intersection gives the centre. The horizontal axes were
calibrated at 0 and 15. The maximum allowed difference between the marker's
horizontal position and the nominal station is 0.075 in `x/L`. The
12–15% series shows a width at `x/L = 1.25` with no matching velocity
marker. That width remains in the table and is omitted from rate fits that
need velocity.

Figure 6 gives `q = (U_coflow/u_s)^2`. Figure 8 gives `b_e/L`, where `b_e`
is the half-width at `1/e` of the centreline excess and
`L = M_e0/U_coflow²` is the authors' transition length. For a Gaussian
velocity profile, `b = √ln(2) b_e` at half-excess. The replay fits `b/L`
against `x/L` over the paired stations and uses `1/√mean(q)` as the
representative `u_s/U_coflow` in each window. The reading bounds perturb
each ordinate by ±0.75 PDF points to allow for the vector coordinates and
symbol centres. These bounds cover extraction only. The authors report
about ±5% mean-velocity measurement error, and the late excess can be
small compared with that error. The raw table retains the paper's native
width so the Gaussian conversion can be checked or replaced.

| Source or limit | Fit window `x/L` | Representative `u_s/U_coflow` | `db/dx` | `S_total` with reading bounds | `S_coflow` |
|---|---:|---:|---:|---:|---:|
| [Gutmark & Wygnanski, still air](../free_shear_agard/SHL31_planejet.dat) | similarity | still air | 0.100 | 0.100 | 0 |
| Bradbury & Riley, low turbulence | 2–6 | 1.113 | 0.0346 | 0.066 [0.057, 0.074] | 0.031 |
| Bradbury & Riley, low turbulence | 8–12 | 0.721 | 0.0335 | 0.080 [0.071, 0.089] | 0.046 |
| Bradbury & Riley, low turbulence | 20–100, four windows above | 0.210–0.394 | 0.0153–0.0243 | 0.078–0.096 | 0.062–0.080 |
| Gaskin et al., 5–8% turbulence | 1.25–9.375 | 0.952 | 0.0319 | 0.065 [0.059, 0.072] | 0.034 |
| Gaskin et al., 8–10% turbulence | 1.25–9.375 | 0.762 | 0.0632 | 0.146 [0.138, 0.154] | 0.083 |
| Gaskin et al., 10–12% turbulence | 1.25–9.375 | 0.431 | 0.0659 | 0.219 [0.210, 0.227] | 0.153 |
| Gaskin et al., 12–15% turbulence | 3.125–9.375 | 0.669 | 0.1077 | 0.269 [0.258, 0.279] | 0.161 |
| [Moser et al., unforced temporal plane wake](../plane_wake_moser1998/README.md) | weak-excess reference | wake limit | — | 0.060 | 0.060 |

### Checks and consequence for scoring

- Six newly paired Bradbury & Riley stations cover local `u_s/U_coflow =
  0.663–1.530`. Their native width and inverse-excess slopes are **0.0392**
  and **0.188**, compared with the plotted guide slopes **0.043** and
  **0.20**. The Gaussian mean excess-momentum check `M_e/M_e0 = (b_e/L)
  [√(π/2) (u_s/U_coflow)² + √π (u_s/U_coflow)]` gives **0.58–0.88** over
  these stations, versus **0.98–1.05** in the first-pass far-downstream
  replot. Treat the new upstream rates as approximate. Their two reading
  intervals on `S_total` overlap.
- The 23 newly paired flume stations cover **0.264–2.643** and have
  different measured ambient turbulence levels. Their growth is sensitive
  to both background turbulence and fit window. For example, within the
  5–8% series `S_total` is **0.100** over the first three stations and
  **0.019** over the last three. The Gaussian momentum estimate ranges
  **0.40–2.65** across the flume cases. These values are useful for a
  calculation with comparable depth and ambient turbulence. They give weak
  constraints on a low-turbulence, unconfined jet.
- This extends the nearly quiescent co-flow record through `u_s/U_coflow`
  of **1.53** and the shallow-flume record through **2.64**. The upper part
  of the requested intermediate range, through **5**, remains open. The
  overlap leaves monotonicity unresolved. The two experiments need
  case-matched comparisons at their respective turbulence levels and depths.

Run the [reduction](../../validation/turbmom_plane_jet_coflow_intermediate.py)
to reproduce the [log](../../validation/turbmom_plane_jet_coflow_intermediate.log)
with all paired stations and fits on the full and two shorter windows.

## Coverage still missing

- The publisher records for [Bradbury & Riley (1967)](https://doi.org/10.1017/S0022112067000400)
  and [Everitt & Robins (1978)](https://doi.org/10.1017/S0022112078002281) both
  returned abstract pages from their PDF links. The original full texts and
  experiment-by-experiment assignments behind the replots were not obtained.
- [Anderson, LaRue & Libby (1979)](https://doi.org/10.1063/1.862490) has a
  bibliographic record without an open full-text copy in the indexes checked.
- [Habli et al. (2014)](https://hal.science/hal-01459357) have a numerical
  co-flow study with an experimental comparison. HAL provides its abstract
  without the data or figures. The present table has no verified spatial
  plane-jet DNS or LES in co-flow.
- [Chao (2015), University of Hong Kong](https://hdl.handle.net/10722/238856)
  has a related thesis record. Its institutional full-text link returned
  an access restriction. [Patton (1972), University of Rhode Island](https://digitalcommons.uri.edu/oa_diss/2644/)
  is an open thesis on heated slot jets at an angle to the receiving flow,
  so its widths do not fill the aligned velocity-width gap.
