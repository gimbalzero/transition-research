# Freeze: model-free check of statement F2 (the pressure split in the logarithmic layer)

Owner sandbox, 2026-12-13. Written and pushed before the component budget files are downloaded or opened. The
statement was committed in `RESET_first_principles.md` (e2c7028). Screen-grade; an assumption test, not a law.

Statement (exact budgets plus two leading-order assumptions: transport negligible, dissipation isotropic): with
`eps` the dissipation of `k`, the pressure-strain terms of the `uu`, `vv`, `ww` budgets are `-(4/3) eps`,
`+(2/3) eps`, `+(2/3) eps` in the file's convention where the budget of `<u_i u_i>` (no factor one half) is listed,
that is `phi_11 = -(4/3) eps`, `phi_22 = phi_33 = (2/3) eps` with `eps = (eps_11 + eps_22 + eps_33)/2`.

Data: Hoyas and Jimenez channel budgets `Re{550,950,2000}.bal.{uu,vv,ww}` from the public archive
torroja.dmt.upm.es (same source and citation as the committed `uv` and `k` budgets). Seen so far: the `uv` budget
rows (fp20) and nothing of the component budgets.

Procedure: window `y+ >= 100`, `y/h <= 0.2` (as fp20); means over the window of `phi_11/eps`, `phi_22/eps`,
`phi_33/eps`; of `eps_ii/(2 eps/3)` for each component; of (pressure diffusion + turbulent diffusion + viscous
diffusion)/production for `uu` and the same over `eps` for `vv`, `ww`; and of production of `uu` over `2 eps`
(the statement production equals dissipation).

Criterion for "F2 holds at leading order in these simulations": at `Re_tau` = 2000 each of the three ratios is
within 15% of its limit (-4/3, 2/3, 2/3), and each moves toward its limit from 550 to 950 to 2000. Otherwise F2 is
recorded as not yet a usable statement at these Reynolds numbers, with the assumption that fails named (transport,
anisotropic dissipation, or production not equal to dissipation).
