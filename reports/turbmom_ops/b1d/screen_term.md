# Screen S-TERM: result

Plan: [screen_term_plan.md](screen_term_plan.md) (committed before any number). Script and output:
`validation/turbmom_b1d_rsm_term.py` / `.log`. Screen-grade, data only: nothing solved, nothing fitted.

## Answer
**No single term can be named: the committed data hold no component budget for a rotating or curved wall.** A balance on
the curved channel's simulated stresses can test only a group of terms.

**Nothing is claimed from the plan's line.** The line committed beforehand, for the group "pressure-strain plus
dissipation anisotropy", is met on the strongly curved convex wall. It is kept here as written, but it **does not
separate** redistribution from transport, so it says nothing about which of them is at fault:
1. **The plan was wrong to leave transport out.** Turbulent and pressure transport were left out on both sides, and the
   data cannot give their change with curvature. They sit in the same residual as the two terms the plan named. The
   plan was wrong to say the balance cannot be reached by transport.
2. **Near the velocity peak the ratios blow up** (r_c/H 3 at y/H 0.2 and 0.3: the production and P_k go to zero; values
   2-3). Even within the group, without those two places the line is still met through ww (both r_c/H 6 and 3), but uu and vv then meet it at
   r_c/H 6 and at only one station of r_c/H 3.

The scale equation and wall blending are **not** tested: eps comes from the k balance, not from the model, and the
stations are where the blending factor is near 1.

## What the balance shows (convex wall; Delta against the plane channel, y/H 0.1 to 0.3)

| r_c/H | uv | vv | uu | ww | model's convex friction |
|---|---|---|---|---|---|
| 40.5 | 0.00 to +0.02 | -0.04 to +0.01 | -0.02 to +0.04 | -0.02 to +0.01 | +8% |
| 20 | -0.02 to 0.00 | -0.03 to +0.03 | -0.12 to -0.02 | +0.03 to +0.09 | +3% |
| 10 | -0.16 to -0.05 | -0.17 to -0.10 | +0.17 to +0.26 | -0.11 to -0.07 | -4% |
| 6 | -0.38 to -0.11 | -0.45 to -0.20 | +0.44 to +0.80 | -0.35 to -0.24 | -11% |

- uv in units of its exact production, the normals in units of 2/3 eps. Delta > 0: the closure leaves that stress
  growing relative to the plane channel.
- **Growing with curvature on the stabilised side:** fed the simulation's stresses, the closure takes too little out of
  the streamwise stress and gives too little to the spanwise and wall-normal ones, and drains the shear stress harder.
  The sign of uv agrees with the model's over-suppression there.
- **At mild curvature (40.5 and 20) nothing changes** (all within 0.12): the +8% at 40.5 is **not** explained by these
  terms evaluated on the right stresses. This agrees with S-PHI's "convex holds".
- Concave wall (reported, not judged): large changes at every curvature (vv up to +0.9, uu down to -0.9), as S-PHI
  found; the suspicion there remains the large rolls.

## Control, plane channel (errors that do not count)
Against the simulated budgets (Re_tau 950 and 2000, y/h 0.1-0.3, in P_k): the modelled pressure-strain drains uu too
much (-0.44 to -0.21) and fills vv (+0.11 to +0.31) and ww (+0.04 to +0.23) too much; in uv it is within 0.12. The
isotropic dissipation is off by up to 0.15. Modelled turbulent diffusion is within 0.14.

## Not testable, and what would test it
- **Stable wall under rotation** (the -31%): no profiles and no budgets are committed.
- **A named term** needs budgets on a rotating or curved wall. Found, not downloaded: Andersson & Kristoffersen, full
  Reynolds-stress budgets of spanwise-rotating channel DNS at Ro 0.15 and 0.50 (Re_tau 194), printed in a Springer
  chapter (https://link.springer.com/chapter/10.1007/978-3-642-78823-9_5); they would have to be digitised from
  figures. No curved-channel budget set was found (one search).
