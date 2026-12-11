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
