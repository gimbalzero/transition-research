# Uniformly sheared turbulence on curved streamlines (Holloway & Tavoularis 1992; AGARD case HOM27)

Holloway, A. G. L. & Tavoularis, S. (1992), The effects of curvature on sheared turbulence, J. Fluid Mech. 237,
569-603, doi:10.1017/S0022112092003537. Files are from the AGARD AR-345 database (Jimenez et al. 1998, A selection
of test cases for the validation of large-eddy simulations of turbulent flows), chapter 3, case HOM27:
https://torroja.dmt.upm.es/turbdata/agard/chapter3/HOM27/ (downloaded 2026-12-13, unchanged).

- `HOM27A.DAT` to `HOM27F.DAT`: stresses along the curved section. Columns: curvature parameter
  `S = (Uc/Rc)/(dU/dn)`, `s/h`, total strain `tau`, `U`, `u^2/q^2`, `v^2/q^2`, `w^2/q^2`, `uv/q^2`, `uw/q^2`, `q^2`.
  The label line gives the case type, the radius `Rc` and the shear `A = dU/dn`.
- The length-scale files (G to L) are not copied.

Used by: `reports/turbmom_ops/first_principles/fp10_curved_compare.py` (owner sandbox, blind test LOOP6).
