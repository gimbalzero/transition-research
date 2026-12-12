# D50 standing audit

Reserved from main at `8660a3b` for Codex queue item 7. This is a diagnostic on seen cases.

The audit checks the two axis limits from the mean momentum equations, replays the published check, and tests whether the inferred spatial-to-temporal factor and a common axis-length interpretation survive the already documented growth-rate and curvature alternatives. Keep independent observations separate from quantities obtained by inverting E1. No closure, constants or benchmark changes are proposed.

## Axis limit

Write the mean shape as $f=1-\kappa\xi^2/2+o(\xi^2)$, with finite $\nu_t(0)$. The temporal stress magnitude is $S_T\xi f$ in deficit units. The spatial plane jet gives $(S_S/2)f\int_0^\xi f\,d\xi'$, and the round jet gives $S_R f\int_0^\xi f\xi'\,d\xi'/\xi$. The leading stress coefficients are $S_T$, $S_S/2$, and $S_R/2$. The axis derivative supplies $\kappa\xi$, so D50's E1 follows. If the stress identity is applied to total shear with the molecular term retained in the same thin-layer approximation, the factor is $S=c\kappa(\Lambda_0\sqrt{k_0}+1/Re_b)$, with $k_0$ normalized by the centreline excess squared, $Re_b=U_s y_{1/2}/\nu$, and $c=1$ temporal or $2$ spatial. The published E1 takes the molecular share as negligible. This extension adds no data claim.

E2's uniform-viscosity value 2.2414 checks the shape factor. Using it as the full D50 factor requires equal normalized $\Lambda_0$ across the two solutions. A viscosity that is uniform within each layer alone does not fix the cross-flow normalization.

## Sensitivity of the evidence

The replay gives $F=1.6499$ using axis energy across five sources and $1.7088$ using peak energy across four. Keeping the same four sources gives 1.6484 with axis energy and $1.7088$ with peak energy, so the selected energy normalization accounts for nearly all of that change.

The van Reeuwijk–Holzner (vRH) temporal growth input is the momentum-balance estimate $S_T=0.0715$. R79's committed growth-from-width alternatives, 0.0937 and 0.1873, correspond to different flux conventions. Substituting them only for vRH gives the following sensitivity:

| vRH input | Axis energy, all five | Axis energy, same four | Peak energy, same four |
|---|---:|---:|---:|
| 0.0715, momentum balance | 1.650 | 1.648 | 1.709 |
| 0.0937, width-growth alternative | 1.641 | 1.428 | 1.479 |
| 0.1873, width-growth alternative | 1.641 | 0.913 | 0.945 |

These substitutions stress-test the estimate and do not give equal evidential weight to conflicting normalizations. The five-source temporal median saturates after vRH moves above the middle source. Its stability therefore does not establish robustness of the matched four-source comparison. In addition, the Stanley spatial growth input is D50's band midpoint, and its stresses combine two stations. Accordingly the factor near 1.7 is a summary of the selected reductions, with a dependence on which temporal estimates are used.

E1 would require (kappa_S/kappa_Tapprox0.825) at equal $\Lambda_0$ for the all-source axis result. The committed fit windows give curvature ratios from 0.330 to 0.848. Holding the growth and intensity data fixed, these imply (Lambda_{0,S}/Lambda_{0,T}) from 0.973 to 2.500. This is fit-window sensitivity, not a statistical interval. The data cannot distinguish common length from substantially different lengths through E1 alone. The independently recorded HCG axis value near 0.10 remains outside the withdrawn 0.16–0.22 prediction.

## Reproduction

The original `validation/turbmom_d50_axis_factor.py` and the companion `validation/turbmom_d50_axis_audit.py` replays passed with the pinned environment. The companion uses the original case inputs and the width-growth values in `validation/turbmom_r79_temporal_jet.log`.
