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
