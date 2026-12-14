# Review of the outside derivation (reply 4, 2026-12-14)

The reply was pasted by the owner and is not stored verbatim; its equations are (94)-(129). It is untrusted until
checked.

## Checked by machine (fp37, seconds)
- **(94), the half-line Neumann Green function: correct.** phi'' - phi = s holds to 7e-6 on the grid, with
  phi'(0) = 0.
- **(96), the half-line Leray projector: correct.**
  - P f is divergence-free to 4e-5 on the grid.
  - P is idempotent to 7e-6.
  - The exact (symbolic) value of the projected normal velocity at the wall is 0. The grid gave 0.15, an artefact of
    one-sided differences on the delta in d^2 G / dx dx'. The symbolic value decides.

## Errors and gaps found on paper (not usable as written)
1. **(106) is ill-defined.** It contains "delta(xi_2 - xi_2)", the delta of zero, for which xi_2 is wrong. So the O(1)
   shear-distortion kernel K^Lag, and with it Sigma^(L,2) (111) and H (112), cannot be evaluated.
2. **(107) divides by i beta_1.** beta_1 = cos(theta) - alpha_1 vanishes on a line of triads. No limit is given.
3. **The sheared derivative (99) is introduced but not used.** L^Lag (100) and Sigma^(S) (105) mix plain D^(theta)
   with phase factors. Whether the rapid-pressure operator in the total-velocity frame needs the sheared derivative
   is not shown. That is the kind of slip that silently breaks the rapid-distortion limit.
4. **The solver step (127) is singular.**
   - The R update solves L R + R L^dagger = -(T + T^dagger) with the inviscid L.
   - L's Squire block is -i cos(theta) ln(xi), purely imaginary, and at theta = pi/2 the whole Squire block is zero.
   - So L (+) L^dagger has eigenvalues at or near 0, and Bartels-Stewart has no unique solution.
   - The eddy-damping part of T, which is linear in R, has to sit on the left. As written, the algorithm cannot run.
5. **Undeclared numerical decisions.**
   - The tau grid is mapped to infinity, but the weights are "trapezoidal/Clenshaw-Curtis on [0, tau_max]".
   - Out-of-range interpolation is filled by an assumed (gamma xi / xi_max)^(-5/3) law.
   - Either is admissible only with a shown insensitivity test.
6. **Limits asserted, not shown.**
   - 3(c), the homogeneous-shear limit, is described in words only.
   - 3(a) is shown for Sigma^(S) only. Sigma^(L) and H vanish trivially there, so the limit does not test them.
   - The "machine-precision" energy identity (123)-(124) uses a skew-symmetrised discrete vertex (122) that is
     defined but not shown to equal the continuous vertex (104) in the limit.
7. **Stated now, and accepted:** the inviscid overlap assumption (125), with tests that could falsify it.

## Verdict
The building blocks that are complete check out: the Green function and the projector. The terms that carry the new
physics (Sigma^(L), H) are still not correct as written, and the solver as written cannot run. The route stands
where reply 3 left it: constant-free, and choice-free up to one truncation, conditional on (a)-(c) of review 3. It is
not yet a codeable, checkable system.

Practical next step, allowed under the owner rule (machine checks of seconds to minutes; no solve for kappa):
- once (106), (107) and (99)/(100) are fixed, implement the operators and vertices alone;
- check them against the exact limits:
  - the isotropic K_o = 1.73 of fp36, recovered by the channel vertex with the wall removed;
  - rapid distortion;
  - energy conservation on random fields;
  - the homogeneous-shear rapid-distortion growth rates.
