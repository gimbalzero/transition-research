# Review of the outside derivation (reply 2, 2026-12-13)

The reply was pasted by the owner. It is not stored verbatim; equations are numbered (1)-(66) in it. It is untrusted:
each claim below is either checked (fp35, seconds) or marked unverified.

## Checked
- **(33) f(v):** the closed form matches quadrature to 6 digits. The symmetry f(1/v) = v^2 f(v) is true.
- **I_Gamma,A = 1.057:** the reply's 1.054 is right.
- **I_Gamma,B = 0.421; the reply's 0.34 is wrong.** Folding (35) onto (0,1) should give 2 int_0^1 v^(1/3) f /
  (1 + v^(2/3)). The reply used (v^(1/3) + v), which is an algebra slip. So K_o^(B) = 2.28, not 2.13.
- **I_Pi = 0.1888.** It follows from our own fp28 runs, the same value at both points. The reply's (30) for it is
  garbled ("Kraichnan flux weight"), but the number stands because it is ours.
- **K_o^(A) = 3.10:** reproduced.
- **(64) prefactor:** 8 sqrt(pi) Gamma(1/3) / (55 Gamma(5/6)) = 0.6119 (reply 0.6114). The derivation from isotropy is
  correct.
- **The amplitude-locking argument (49)-(50) is correct.** The damping goes as alpha^(1/2) and the transfer as
  alpha^(3/2), against alpha for production. So there is no continuous family of amplitudes, and kappa^2 = I is an
  isolated number.
- **The repaired log-layer conditions (42)-(45) are consistent with fp32.**
  - uu and ww spectra go as k_h^-1, so u'^2 ~ ln(h/y).
  - R12 = O(xi), so the stress integral converges.
  - The damping is infrared-convergent, as ~ 1/y^2.

## Unverified, and the main open points
1. **Normalisation of the LRA kernel (27).** The claimed shift of K_o (1.72 -> 3.10 under A, -> 2.28 under B) depends
   on the prefactor of (27). The check that settles it is that the same kernel, solved as the full two-time LRA, gives
   1.72. That was not done.
2. **A choice it does not list.** GAP 1(a) item 6 offers two exact choices of the velocity that advects the position
   function: total, or fluctuation only. Both are exact at all orders, but they give different O(lambda^2)
   truncations. That is a fourth structural choice, and it is missing from its GAP 7 list.
3. **The channel ILRA equations (13)-(20)** are now written out. They are not checked line by line here. The
   bounded-domain vertex identity (22), with its boundary term zero under no-slip, is standard and correct.

## Retractions in the reply, accepted
- Q = G R is **not** exact in the bounded shear flow (GAP 2). The shear and viscous history source H_k does not vanish.
  Dropping it is a new assumption.
- Markovianisation changes K_o (GAP 3), and no consistency requirement selects a unique Markovian form or Theta form.
- Its earlier numbers (kappa = 0.40, the spectral peak at k_h y = 1.6) were dimensional estimates, not closure
  results (GAP 6b).

## Verdict
Not a solution, but the gap is now precise.
- **Two-time ILRA:** choice-free up to one truncation. It is not proven realizable under non-normal shear, and it is
  a four-dimensional time-history problem.
- **R-MLRA (single-time):** no fitted number, but four structural choices:
  - the shear FDT;
  - the Markovian rule, which moves K_o by a factor of 1.3-1.8;
  - the Theta form;
  - the advection choice.
- **A middle way:** fix the one Markovian damping constant so that K_o = 1.72 (isotropic turbulence, as our lambda).
  That leaves three named structural choices.
- **The finite problem (51)-(57)** has about 8 x 10^3 unknowns on a similarity grid. It is a minutes-long solve
  for kappa, not an algebra check, so the owner's rule (no simulation until the paper chain is complete) applies to it.

Its predictions that need no solve are generic, not specific to the closure:
- (k_h y)^2 at low k follows from no-penetration plus the k^-1 range;
- (k_h y)^(-2/3) at high k follows from Kolmogorov plus isotropy;
- Re-independence of kappa follows from scale invariance.
