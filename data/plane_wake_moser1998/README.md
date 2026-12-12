# Moser, Rogers & Ewing: self-similar time-evolving plane wakes (DNS)

Source: R. D. Moser, M. M. Rogers & D. W. Ewing, "Self-similarity of time-evolving plane wakes",
TAM Report 829, UILU-ENG-1996-6016, University of Illinois (July 1996); published as J. Fluid Mech. 367,
255-289 (1998). Scanned report supplied by the owner; the PDF is kept in data/sources/ (gitignored, not
redistributed). Values below were read from the text and from figures 3-5 (read by eye, about +-0.002 on
stresses).

Definitions (paper, section 3.2): U0 = maximum velocity deficit; b = FULL width between the two
half-deficit points (the paper notes others use half of this). Growth rate beta = (1/U0) db/dt; the spatial
analogue is beta = (U_inf/U0) db/dx. In this repository's convention (half-width y_1/2 = b/2,
S = (U_inf/U_s) dy_1/2/dx), S = beta/2.

| Wake | beta (paper) | S = beta/2 | peak -uv/U0^2 (fig 5d) | at y/b | peak -uv/(U0^2 beta) |
|---|---|---|---|---|---|
| DNS, unforced (initial condition: two turbulent BLs, Re_theta 670) | 0.12 | 0.060 | 0.029 | ~0.45 | 0.24 |
| DNS, weakly forced (added 2-D disturbances) | 0.21 | 0.105 | 0.054 | ~0.45 | 0.26 |
| DNS, strongly forced (only approximately self-similar, tau 40-58) | 0.58 | 0.29 | ~0.6 (off scale) | | |
| Experiment, Weygandt & Mehta 1993 (flat plate) | 0.18 | 0.090 | 0.043 | ~0.45 | 0.24 |
| Experiments, Wygnanski et al. 1986 (several bodies) | 0.15-0.21 | 0.075-0.105 | | | |

Paper's findings used here:
- Mean deficit profiles of the unforced and weakly forced wakes and of Weygandt & Mehta collapse onto one
  shape (fig 4); the shear-stress profiles collapse when scaled with U0^2 beta (fig 6d), as the momentum
  balance requires.
- Conventional (U0^2) scaling does not collapse the stresses; the growth rate depends on the initial
  condition, through the level of spanwise-coherent (roughly two-dimensional) large-scale structure.
- Experimental growth rates fall between the unforced and weakly forced simulations.

`fig5_normal_stresses.csv` (added in Result 70): u'^2, v'^2, w'^2 / U0^2 against y/b from fig. 5 a-c for the
unforced DNS (unf), the weakly forced DNS (wf) and the Weygandt & Mehta symbols (wm, mean of the scatter).
Digitised by eye on a calibrated grid at 200 dpi (axis frames: y/b 0-1.5; 0-0.20, 0-0.20, 0-0.10), reading error
about +-0.003. The strongly forced curves leave the axes and are not digitised.

`fig8_coherent_energy.csv` is a spot digitization of the solid, dashed, and dotted curves on
TAM 829 printed page 17 (PDF page 17), read from the owner-supplied scan. The figure reports
cross-stream integrated energy in modes with `|k_x| > 4 |k_z|`, divided by total integrated
fluctuation energy. Here `tau` is the authors' time `t U_d² / m` (the paper's symbol is `U_d`; corrected after
the judge audit of the import, which had `U_q`), with `U_d` the initial
maximum deficit and `m` the conserved integrated deficit. Read the axis frame at 0 and 150
in time and 0 and 1 in energy fraction. For dashed curves the centre of nearby ink within
about ±1.5 time units was used. The conservative reading allowance is ±0.02 in the fraction,
separate from DNS sampling or grid error. Samples are within each case's reported similarity
window, approximate for the strongly forced case. The source PDF is in the research Drive.

## Figure 4: mean velocity-deficit profiles (`fig4_mean_deficit.csv`)

Source: Moser, Rogers & Ewing, TAM Report 829 (1996), **figure 4, PDF page 13 (printed page 13)**: "Comparison of
time-averaged (in scaled coordinates) wake deficit profiles from the unforced (solid), weakly forced (dashed) and
strongly forced (dotted) wake simulations, and the experiments of Weygandt & Mehta (1993) (filled symbols)". Journal
version: J. Fluid Mech. 367, 255-289 (1998), doi 10.1017/S0022112098001426 (paper register key Moser1998). The scan was
supplied by the owner and is not redistributed. All three DNS cases are shown; the strongly forced profile is
averaged over its approximately self-similar window only (tau about 40-58, section 3.2 of the report).

Tables and stated fits: none usable for the mean profile. The report's two tables (table 1, p. 7; table 2, p. 30)
list only the symbolic similarity forms of each term. The text states the growth rates (beta = 0.12, 0.21, 0.58,
already above) and that the unforced and weakly forced mean profiles agree "very well" with the experiment while the
strongly forced one "does not agree as well, nor is it as smooth" (p. 13). No profile fit, half-width table or
centreline-deficit table is given, so the profiles were digitised from the figure.

Normalisation (authors): ordinate dU/U0 with dU = U - U_inf (negative in the wake) and U0 the maximum velocity
deficit; abscissa y/b with b the FULL width between the two half-deficit points. So by construction dU/U0 = -1 at
y/b = 0 and -0.5 at y/b = 0.5. Profiles are shown for y/b = 0 to 1.5 (one side; the averages are symmetrised).

Conversion to this directory's other files and the repository convention: y/b is the coordinate of
`fig5_normal_stresses.csv` as well. With the half-width y_1/2 = b/2 and the centreline deficit U_s = U0,
`y_over_yhalf` = 2 y/b and `deficit_over_Us` = (U_inf - U)/U_s = -dU/U0 (both columns are in the CSV).

Files:
- `fig4_digitised_raw.csv`: the digitised numbers, entered by hand (method per point). `unforced` and
  `weakly_forced` are read at stations y/b = 0, 0.05, ..., 1.45; `strongly_forced` is one point per printed dot of
  the dotted line (52 dots); `weygandt_mehta` is one point per symbol (33).
- `make_fig4_profiles.py` writes `fig4_mean_deficit.csv` from the raw file (no PDF access) and prints the checks;
  `make_fig4_profiles.log` is its output (reproduced by `tools/verify_logs.py`).
- `fig4_pixel_extraction.py`: provenance only, the pixel pass on the 600 dpi rendering (needs the uncommitted scan).

Points per case: unforced 30 (y/b 0-1.45), weakly forced 19 (y/b 0.05-0.70 and 1.25-1.45), strongly forced 52
(y/b 0.04-1.21), Weygandt & Mehta 33 (y/b 0.07-1.47).

Method: page 13 rendered at 600 dpi (plot frame 1604 x 944 px; 1 px = 0.00094 in y/b and 0.0013 in dU/U0). Axes
calibrated on the tick centres (x 0, 0.5, 1.0, 1.5; y 0 to -1.0 every 0.2; the tick spacing varies by up to 2 px,
scan distortion, handled piecewise linearly). The filled symbols were found by a morphological opening and masked;
the dotted line's dots were taken as small isolated ink blobs (centroids). Where solid and dashed lines are both
visible in one pixel column, the lower line is the solid one and the upper the dashed one (checked visually: the
dashed line lies on the low-deficit side of the solid line wherever the two separate). Where symbols hide the lines
(dense from y/b about 0.6 outward) values were read by hand from the column ink runs between symbols and from 3x
zooms with a 0.01 grid, interpolating across a symbol.

Uncertainty of the digitised points (reading only; DNS sampling error is separate and not stated by the authors),
in percent of the peak deficit U0: calibration about +-0.3% (the far-field line reads +0.2 to +0.4% above the zero
tick, which bounds the offset); line position +-1% for the solid line (`column` and `hand` methods: line width is
1.0% of U0; interpolation across symbols); +-1.5% for the dashed line, which is never more than about 2% of U0 from
the solid line and is partly hidden; +-0.6% for the dot centroids; +-1% for the symbol centroids (overlapping
symbols). Per-point values are in the `readoff_unc_over_U0` column.

What makes the digitisation unreliable: (1) the solid and dashed curves overlap to within one or two line widths
everywhere; they are separately resolved only for y/b <= 0.70 and in the far field (y/b >= 1.25, where they are one
line, flagged `coincident`); for 0.75 <= y/b <= 1.20 the dashed line cannot be separated from the solid one under
the dense experimental symbols and is NOT given. (2) The experimental symbols sit on the DNS lines from y/b about 0.6
outward and hide them. (3) Near the centreline (y/b < 0.2) the dashed and dotted lines merge with the solid one
(the dotted line has no resolvable dots between y/b 0.11 and 0.23). (4) Linear axes, clean 1996 laser print, no
log axes; the scan is sharp enough at 600 dpi.

Checks printed by the script (see the log): centreline dU/U0 = -0.997 (unforced, first station), half-deficit
identity at y/b = 0.5: unforced -0.497, weakly forced -0.493, strongly forced -0.486 (interpolated across a dot gap),
experiment -0.504. Pairwise maximum difference on the common grid y/b = 0, 0.05, ..., 1.50 (only stations where both
cases are defined), percent of U0: unforced vs weakly forced 1.8% (at y/b 0.70; rms 1.0%; comparison excludes
0.75-1.20 where the dashed line is not resolved), unforced vs strongly forced 11.8% (y/b 0.70), weakly vs strongly
forced 10.0% (y/b 0.70); Weygandt & Mehta against unforced 2.2%, weakly forced 3.9%, strongly forced 13.2%.

Consequence for scoring: on this figure the unforced and weakly forced mean profiles agree to within the
digitisation uncertainty (1.8% of U0 at most, against +-1 to +-1.5% reading error), so one mean-profile shape serves
both. The strongly forced profile, only approximately self-similar, differs by up to about 12% of U0: a larger
deficit for y/b about 0.25-0.45 and a smaller one for y/b about 0.55-0.9 (a steeper flank through the half-deficit
point); it should carry a wide tolerance or be used only as a stress case.
