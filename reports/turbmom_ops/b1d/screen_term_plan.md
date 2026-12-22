# Screen S-TERM: which term of the published model fails on the stabilised side?

Written before any of the numbers below was computed. Screen-grade, data only: no solve, no constant fitted, no
benchmark row, injection data closed. Closure: the elliptic-blending model as published, evaluated by the solver's own
routine on simulated mean flow and stresses.

## What the committed data hold

| Flow | Component budgets | Use here |
|---|---|---|
| plane channel (`channel_dns`, Re_tau 550, 950, 2000; uv and k also at 180) | yes: dissipation, production, pressure-strain, pressure and turbulent and viscous diffusion | control, term by term |
| plane Couette (`couette_budget_hoyas2024`, Re_tau 1976, with known defects; `couette_dns_lee_moser2018`, 500, uv and k) | partial | not used (no rotation or curvature) |
| curved channel (`curved_channel_dns`) | **none**: mean flow and four stresses | balance test only |
| spanwise-rotating channel | **none, and no profiles**: a table of wall friction | nothing can be tested |
| rotating pipe | **none**: stresses <u_z u_r> and three normal ones, and k production; no <u_r u_theta> | not used: a balance cannot be closed |
| curved step LES (`curvedstep_budgets_lardeau_les`) | k, uv, vv; 2-D, the stations are in and after separation; dissipation is a remainder | not used |

**So no term can be compared with a simulated budget on a rotating or curved wall.**

## What is computed
1. **Control, plane channel** Re_tau 950 and 2000, y/h 0.1, 0.2, 0.3: modelled pressure-strain (with the simulated
   dissipation) against simulated pressure-strain plus pressure diffusion; 2/3 eps isotropy against the simulated
   dissipation by component; modelled turbulent diffusion against the simulated one. In units of the k production P_k.
2. **Balance, curved channel** Re_b 40000, r_c/H 40.5, 20, 10, 6, 3, both walls, y/H 0.1, 0.15, 0.2, 0.3 (H the half
   gap; the model's blending factor is 0.97 or more there, so it is set to 1). For each of the four stress equations:
   E = exact production and curvature terms + modelled pressure-strain - (2/3) eps delta, with eps = P_k (turbulent
   transport left out). E is divided by the exact production term for the shear stress and by 2/3 eps for the three
   normal ones. **Delta = E(curved) - E(plane channel Re_tau 950, same y/h, same approximation).** Repeated with
   eps = 0.8 P_k and 1.2 P_k on the curved side.

## Lines, fixed now
The balance can only indict the **group** "pressure-strain and dissipation anisotropy"; it cannot reach the scale
equation, transport or wall blending. Judged on the convex (stabilised) wall at r_c/H 6 and 3, where the model's
friction is low by more than 5%.
- **"Redistribution fails there"** if one of the four components has |Delta| > 0.15 at two or more of the four
  stations, at both r_c/H 6 and 3, with the same sign, still above 0.15 with eps at 0.8 and at 1.2 P_k, and larger at
  r_c/H 6 than at 20.
- **"Redistribution is not at fault there"** if every |Delta| on those two walls is below 0.07. The failure is then in
  the scale equation, the transport or the blending, which these data cannot split.
- **Otherwise: the data can't say.**
A named single term (slow part, rapid part, dissipation anisotropy) is not possible from a balance, whatever it shows.
