# B1D part c: the stress-balance route, as fixed before this recomputation (2026-12-22)

From the coordinator, after `judge/b1d_target_amendment_gate2.md` (on `claude/upbeat-ptolemy-prz23u`, point 2): one
window, fixed before computing, other windows printed and not counted, the same rule for every flow with profiles.
**Declared:** the curved-channel and rotating-pipe figures of an earlier definition (fit of r²τ, window the whole gap or
y/h > 0.2) had been seen when this was written. The window is the judge's, not chosen from them.

1. **Total stress** τ = viscous part (the source's dU/dy where it prints one, else `numpy.gradient` of U) plus its
   Reynolds shear stress, with its own density and viscosity factors where compressible.
2. **Window** 0.1 ≤ d ≤ 0.9, d the distance from the wall over: the half-height (channel, Couette half profiles), the
   radius (pipe), the depth (open channel), the wall-to-wall gap (curved channel, Couette-Poiseuille).
3. **Law fitted**, the general solution of the mean momentum equation that is regular in the geometry: plane τ = a + b y;
   pipe τ = a r (**corrected 2026-12-22**, `judge/b1d_limits_rulings.md`, 2a: regularity at the axis makes the b / r term
   zero; the first version had τ = a r + b / r, and its figures are printed beside the new ones); curved channel
   τ = a + b / r² (no axis, two constants). Plane Couette is fitted with the free line like the other plane flows.
4. **Weights:** least squares on τ, one equal weight per profile point in the window.
5. **Wall value:** the fitted law at the wall (both walls where the gap has two). To the row: C_f and λ scale as τ_w,
   u_τ and Re_τ as τ_w^½, U_b+ as τ_w^-½. w_c is |implied / centre − 1|; a limit is the larger of the present one and w_c.
6. **Printed, not counted** (the route's uncertainty): windows 0.05–0.95, 0.2–0.8, 0.3–0.7, 0.1–0.5, 0.5–0.9, and
   0.1–0.9 with weights proportional to the point spacing in d.
7. **Rows:** every 1-D row with a committed wall-to-wall or wall-to-centre profile of U and the shear stress, floor or
   not. Left out as before: Couette-Poiseuille KKH and Corenflos, pipe simulations, injection-suction. Rows without such
   profiles are listed as having no route, which is not a confirmation of their limit.
