# Two papers against requirements R6 and R7: what to extract, and what would contradict us

**Part 1, written 2026-12-22 before either paper was opened.** Seen so far: titles, and one search summary (Brethouwer: rotating shear, pressure-strain, two-point correlations, linear theory; Okamoto: the redistribution of the
normal stresses is weakened by streamwise rotation).

Papers: Brethouwer 2005 (homogeneous shear, spanwise rotation) and Okamoto 2014 (homogeneous shear, streamwise rotation).

## To extract, in this order
1. Anything split by wave vector, direction or size (spectra of the stresses, of pressure-strain or of transfer; structure tensors).
2. Slow and rapid pressure-strain, all components, apart. If only the sum is given: the sum, and it is marked as unable to test R6 or R7.
3. Dissipation tensor, stresses, S k/eps, Omega k/eps, Reynolds number, total shear at each value.
4. The authors' stated uncertainty, and box and resolution limits.

Figure readings are made twice, independently.

## What would contradict the structural answer

| Claim (HOM25, S k/eps 16 to 18) | Contradicted if | Weakened if |
|---|---|---|
| R7: the slow term is not coaxial with the stress | the angle between their axes in the plane of shear is below 5 degrees in developed shear (total shear 8 or more) at S k/eps 3 to 8 without rotation | 5 to 12 degrees |
| R6: shear stress goes faster than normal-stress anisotropy | the ratio of rates (definition of `turbmom_v2_requirements_hom25.py`) is between 0.7 and 1.5 there | 1.5 to 3 |
| Both belong to our range of shear | both hold only above S k/eps of about 10 | the ratio or angle falls steadily with S k/eps |
| The missing structure is "stress carriers against streaks" | with rotation, the ratio or angle grows while the streaks weaken (uu/q^2 falls towards 1/3) | no trend with uu/q^2 |

If the slow term is not given separately, or errors are larger than these margins: "not settled". Nothing is fitted. No candidate is compared.
