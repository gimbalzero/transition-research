# NACA 4412 near maximum lift: trailing-edge separation (Coles & Wadcock 1979)

Sources:
- D. Coles & A. J. Wadcock, "Flying-hot-wire study of flow past an NACA 4412 airfoil at maximum lift", AIAA J. 17(4),
  321-329 (1979), doi:10.2514/3.61127.
- A. J. Wadcock, "Structure of the turbulent separated flow around a stalled airfoil", NASA CR-152263 (1979), NTRS
  19790012839 (open scanned PDF, read 2026-12-11): test conditions, section 3.1.
- A. J. Wadcock, "Investigation of low-speed turbulent separated flow around airfoils", NASA CR-177450 (1987), NTRS
  19880003089 (open scanned PDF, read 2026-12-11): the separation locations below (abstract; pp. 9-12).
- R. C. Hastings & B. R. Williams, Aeronaut. J. 91(901), 29-44 (1987), doi:10.1017/S0001924000016079 (quoted by
  Wadcock 1987; not read).
- NASA TMR case 2DN44, https://tmbwg.github.io/turbmodels/naca4412sep_val.html (file below, caveats).
No PDF committed. `naca4412.cp.expt.dat` is a verbatim copy of the TMR file (surface C_p, alpha 13.87 deg,
Re 1.52e6, x and y over chord), a US-government distribution.

Flow (CR-152263 section 3.1): alpha = 13.87 deg, q_ref = 27.13 m/s, nu = 0.160 cm^2/s, chord 90.12 cm,
Re_c = 1,523,000; GALCIT 10-ft tunnel between false walls, aspect ratio of order 2, boundary layers tripped
(2.5% c upper, 10.3% c lower, TMR). Velocities normalised with a roof pitot q_ref, not the freestream: TMR says CFD
u/U_inf must be divided by about 0.93 to compare, and calls the case "somewhat weak" (tunnel influence, normalisation
inconsistency between C_p and velocities).

Definition: x_sep = mean upper-surface separation point (mean surface flow reverses), over chord.

| Source | alpha | Re_c | Method | x_sep / c |
|---|---|---|---|---|
| Coles & Wadcock, Caltech flying hot wire (as quoted by Wadcock 1987, pp. 11-12) | 13.87 deg | 1.52e6 | FHW mean flow | **0.85** |
| Hastings & Williams, RAE (as quoted by Wadcock 1987, p. 12) | near max lift | | laser velocimetry | **0.80** |
| Wadcock 1987, NASA Ames (p. 12) | 12 deg geometric | | 3-component LV | downstream of 0.815 (not pinpointed) |

Wadcock 1987 (p. 9): a 1-degree change in angle of attack moves the separation point typically 1.5% of the chord,
and the flow becomes grossly unsteady beyond maximum lift. Lift coefficient: not stated numerically in the pages read;
not a target.

Spread: x_sep/c = 0.80-0.85 across two facilities near maximum lift; Wadcock attributes Hastings' earlier separation
to a thicker suction-side boundary layer.

Consequence for scoring: proposed band x_sep/c = 0.78-0.87 (two-facility range plus about 1.5% c for one degree of
uncertainty in effective incidence in a closed tunnel). Optional second row: surface C_p from the committed file,
lower surface only (TMR uses it to check flow consistency). This is the "flow over a wing" row; it needs a free-air
or tunnel-corrected 2-D airfoil computation.

## Spread of the x_sep/c target (added 2026-12-11, infrastructure session for the C-grid solver)

Read from the open NTRS scans (CR-152263 section 3; CR-177450 pp. 8-12); page numbers are the reports' own.

1. **Definition of separation.** The three numbers use three operational definitions:
   - Caltech 0.85: from skin friction estimated by Clauser plots of the flying-hot-wire mean profiles (CR-177450
     p. 12, "FHW measurements (which indicate separation at x/c = 0.85)"), i.e. the point where the inferred C_f
     reaches zero.
   - Hastings & Williams 0.80: laser-velocimeter mean profiles (quoted, CR-177450 p. 12).
   - Wadcock (1987) wool tufts: the position where tufts point upstream 50% of the time (CR-177450 p. 8); its LV
     profile at x/c = 0.815 (12 deg geometric) is "very close to separating" with "intermittent separation" already
     present (pp. 12-13). So the mean-reversal point and the onset of intermittent reversal differ by a few % of chord.
   - CFD (and this repository's solver) use the first zero of the time-mean wall shear on the upper surface, which
     matches the Caltech definition (C_f = 0) most closely.
2. **Tunnel-wall effects (the largest item).** Caltech's data are not blockage-corrected (CR-152263 p. 5:
   "Blockage corrections have not been applied"). Wadcock (1987, p. 11): although the geometric incidence of the
   Caltech study was 13.87 deg, "the effective angle of incidence was closer to 12 degrees" (short test section,
   length/diameter = 1, acting like a venturi with streamline curvature). The Caltech C_p had to be rescaled
   (C_p' = 0.8553 C_p - 0.134 as printed in the scan, based on floor pressures) to match the Ames data at 12 deg.
   Velocities are normalised with a roof pitot near the model, not a free stream (TMR: divide CFD u by about 0.93).
3. **Sensitivity to incidence.** A 1 deg change in incidence moves the separation point typically 1.5% of chord
   (CR-177450 p. 8); the flow is near maximum lift and grows unsteady above 12 deg.
4. **Model deflection** (Ames, 12 deg): nose-up 0.025 deg, negligible.

Free-air equivalent: a free-air computation at alpha 13.87 deg is not the tunnel flow. The 13.87-12 = 1.9 deg
incidence uncertainty alone is worth about 1.9 x 1.5% = 0.03 c. Recorded target for a free-air computation at the
geometric incidence:

| Quantity | Central | Measurement spread (two facilities, two definitions) | Tunnel / incidence uncertainty | Band used |
|---|---|---|---|---|
| x_sep/c, upper surface, mean C_f = 0 | 0.83 | 0.80-0.85 | about +-0.03 c (1.9 deg effective-incidence offset x 1.5% c per deg); sign: the free-air flow at 13.87 deg is more loaded than the tunnel flow, so it separates earlier, i.e. a free-air value toward the low end | 0.77-0.88 |

The three uncertainties are kept apart as the lessons file asks: measurement spread 0.80-0.85; tunnel/incidence
about +-0.03; numerical error belongs to the computation (the solver's grid study). For reference only, not a target:
CFL3D SA on the TMR 897x257 C-grid in free air at 13.87 deg gives 0.789 (first zero of the upper-surface C_f in
the TMR file `n4412_cfl3d_cfupper_sa.dat`).
