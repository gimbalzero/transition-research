# Homogeneous shear with spanwise rotation: stresses, slow and rapid pressure-strain (digitised)

**Use: diagnosis; from 2026-12-23 also, under conditions, a calibration flow.** Not a benchmark flow. Until that date this line read "nothing is fitted to it". SPEC section 9 (second exception) now lets a stress-transport version of our rule
declare it as a calibration flow, if a judged test shows that the other calibration flows leave a named constant undetermined. Nothing has been fitted to it so far.

Source: Brethouwer, G. (2005). *The effect of rotation on rapidly sheared homogeneous turbulence and passive scalar transport. Linear theory and direct numerical simulation.* J. Fluid Mech. 542, 305-342 (pages from the
copy's own numbering). Author's free copy: <https://www.mech.kth.se/~geert/papers/jfm542.pdf>, read 2026-12-22. The PDF is copyrighted and not committed; only values read from its figures are here.

Simulations: pseudo-spectral, five rotation rates R = 2 Omega/S = 0, -1/2, -1, -3/2, +1/2 (anticyclonic is negative), each run twice (series A and B: different start field, grid and box). Initial Taylor Reynolds number 32.
**S k/eps** (text): 18 at the start; for R = 0, -1/2, -1 at least 13 up to St 8; 11.8 at the end of R = 0; for R = -3/2 and 1/2 never below 8.9. **Stated uncertainty:** none as a number. The author says energy lost in remeshing is negligible, dissipation lost
at most 1.5%, and stops the runs when two-point correlations no longer decay in the box.

**Axes of the paper, kept in the file: 1 stream, 2 span, 3 gradient.**

`shear.csv`: `quantity, R, series, St, value`. b11, b13, b22, b33 (figures 5 to 8); rapid and slow pressure-strain over S k, components 11, 33, 13 (figures 10 to 12), all in units of S k. The 22 component is minus the sum of the other two.

`K` in the same file: k over its start value (figure 3). `energy.csv`: k and S k/eps. For R = 0 and -1, series B, from the lines of figure 13; for all other runs a **range** from the energy balance, because the paper gives no dissipation for them.

Checks (`digitize.log`): every abscissa within 0.005 of a whole St; trace of b zero within 0.0003; values at St 0 zero within 0.005; rapid 13 at St 0 is 0.396 to 0.403 (exact 0.4); S k/eps at the end of R = 0 is 11.8, as in the text.
Corrected 2026-12-22: triangles (R = -1, 1/2) are now read at their centroid; values moved by at most 0.004. So the reading error is below 0.01, usually about 0.002.
Second reading, by eye from the printed page before the script was run, at R = 0 and St 12: slow 11, 33, 13 = -0.142, 0.107, 0.116; the script gives -0.143, 0.107, 0.117.

**Not in the paper:** the dissipation tensor; anything split by wave vector or direction (it has two-point correlations and an elongation parameter only).

**Exposure (2026-12-23):** `shear.csv` (series A and B, R = 0 and -1) was read by the session that wrote `hst_dns.py`, to set the
limits of a code check (`reports/turbmom_ops/b1d/hst_dns.md`). No model is compared with it there.
