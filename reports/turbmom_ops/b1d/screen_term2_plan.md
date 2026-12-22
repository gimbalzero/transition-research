# Screen S-TERM2: which term of the published model fails on the stable rotating wall?

Written before any model term was evaluated on these data. Screen-grade, data only: no solve, no constant fitted, no
benchmark row, injection data closed. Data: [rotating_channel_budgets_kasagi](../../../data/rotating_channel_budgets_kasagi/README.md),
other simulations than our rotating rows'. **Diagnosis only.**

**Already seen:** the four stresses of WL1, WL5 and WL7 at y/h 0.1, 0.2, 0.3 (suction wall), the files' headers, and
the identity checks in `make_data.log` (they involve production, rotation and the sum of the terms, no model).

## What is computed
The closure as published, its terms evaluated by the solver's own routine on the simulated mean flow, stresses and
dissipation, in the frame of one wall, at y/h 0.1, 0.15, 0.2, 0.3, for uu, vv, ww and uv:

| Term | Model | Simulation |
|---|---|---|
| pressure | blended redistribution phi* (wall part and SSG, rotation in its absolute vorticity) | pressure-strain + pressure diffusion |
| dissipation anisotropy | (1 - a^3) <u_i u_j> eps/k + a^3 (2/3) eps delta_ij | dissipation by component |
| turbulent transport | d/dy[(C_mu/sigma_k) T <vv> d<u_i u_j>/dy] | turbulent transport |

eps is half the trace of the simulated dissipation. The blending factor a solves a - L^2 a'' = 1 (a = 0 at the wall,
a' = 0 at mid-channel) with L from the simulated k and eps. Production and rotation are exact and are not tested.

**e = (model - simulation) / eps**, local eps. **Delta = e(rotating, suction wall) - e(plane channel, same y/h)**:
WL1 against WL7, WL5 against WL8. Each term and component is summarised by the median of Delta over the four stations.

Also reported, not ranked (different units): the model's dissipation-rate equation with the simulated eps, its
imbalance over Ce2 eps/T, rotating minus control. And the pressure-wall Delta, not judged.

## Lines, fixed now
Each term's size is its largest |median Delta| over the four components that has the same sign in WL1 and WL5, taking
the smaller of the two magnitudes.
- **A term is named** if its size is at least 0.25 and at least twice that of each of the other two.
- **Several terms fail** if two or more have size at least 0.25 and no one is twice all others.
- **None fails** if every |median Delta| of all three terms is below 0.10 in both WL1 and WL5.
- **Otherwise the data can't say.**
The uv column is reported by itself as well: it is the stress that sets friction.

## Limits known beforehand
A term's error on simulated stresses is not the error of a solved flow. WL1 and WL5 have one rotation rate (Ro 0.16 and
0.14, the second at twice the Reynolds number), so nothing here says how the failure grows with rotation. The controls'
Reynolds numbers are not those of the suction walls; WL8 minus WL7 is printed to show what that can do.
