# Freeze: is the streamwise/spanwise error of the shear closure the box or the closure? (diagnostic, screen-grade)

Written before the run. Same code and constant as `fp29` (commit 9d6a331), same C128U inputs; the only change is a box
1.5 times larger relative to the energetic eddies: `kp = 6` on an `N = 48` lattice (against `kp = 4`, `N = 32`).
Rivals and predictions, for the means over St 8-14 of `b11` (base error +57%) and `b33` (base x3):
- Box confinement: both errors shrink by at least half (|b11 error| < 29%, b33 < 2x DNS).
- Closure (assumption C2 or quasi-normality): both errors change by less than a quarter of their base values.
Anything in between is recorded as unresolved. The early-time values (St 2-4, before confinement) are also compared.
This is a diagnostic of an assumption (box versus C2), not evidence for the closure.
