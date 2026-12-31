VERDICT: UNSOUND AS WRITTEN. The cores of 4a and 4b survive with limits; section 1's "may not" column, "the same stress profile" (line 6) and the closing claim (line 58) don't.

JUDGE REPORT  mode=DERIVATION  item=version2_one_equation.md  commit=b22533b0  (Tobias)
Reason: the main inferences hold for a narrower class, but several prohibitions listed under "Exact demands" don't follow, and section 5 would use them to reject candidates.

## Findings

1. **decides. Section 1: exact facts, inexact prohibitions.**
   - *Line 13, total stress "as such":* not excluded. The mean force is absent from the fluctuation equations, but total stress is νS − uv, both legitimate state variables.
   - *Line 15, wall stress as unit:* too broad. Any law in (y, ν, profile) can be written in wall units while τ_w ≠ 0. Only laws without a regular limit at τ_w → 0 fail.
   - *Line 19, curvature and rotation "one effect":* exact only locally. With ω = Ω + U/r and S = r d(U/r)/dr, the production and Coriolis terms contain only ω and S (my algebra). Wall curvature and 1/r terms in transport and pressure are separate. Line 50 itself needs a converging wall without rotation.
   - *Line 20, "carry the stress alone":* drops the row's own exception for coefficients that see rotation. The zero also needs homogeneous flow and stress axisymmetric about the rotation axis.
   - *Unstated conditions:* constant density, steady Ω (line 14); smooth impermeable wall, plain shear (15); no pressure gradient, thin-layer order, excess flux with a coflow (17).

2. **decides. Line 6 is false for the measured channel.** Both profiles are linear, but the zero moves: wall Re_τ 544/544 at Ro 0, 535/304 at Ro 0.45 (Brethouwer, Re_b 10000). The valid argument is line 49's: the non-rotating solution stays a solution.

3. **limits. 4a, rotation: sound, and wider than stated.**
   - *Excluded:* any closed law, carried quantities included, with Ω in no equation, coefficient or boundary condition.
   - *Not excluded:* Ω in a coefficient; stress equations with Coriolis terms; laws with several solutions (not refuted, but they don't say which occurs).
   - *Exact:* linearity, invariance of the solution. *Assumed:* a unique solution. *Measured:* that the flows differ, far beyond error: pipe U_b⁺ is 20.7 at N = 1, Re_τ 412, against 16.7 interpolated without rotation.

4. **limits. 4a, pipe against channel: 0.027 isn't a lower bound.**
   - (0.110 − 0.057)/2 = 0.0265 from source means; 0.018 to 0.033 over the nine source pairs; code scatter 0.017.
   - *Excluded from being exact in both:* a law with one solution using only nearest-wall distance, ν, half-width, the shear-stress profile and its wall-normal derivatives.
   - *Not excluded:* pressure gradient beside slope, wall curvature, direction-averaged distance, a Laplacian, cylindrical transport. "Distance" is ambiguous.
   - "Must see the converging wall" is too strong: which part of the geometry acts isn't shown (map, condition 14). Shown near Re_τ 181 only; no failed row follows.

5. **limits. 4b: algebra and numbers right, label wrong.**
   - Recomputed: 0.044 (y⁺ 20), 0.077 (y⁺ 40). The printed expression is negative; read it as a size.
   - *Not a self-contradiction.* A recovered length is consistent if the shear is lower, by 0.053 and 0.070. The clash is with "shear not lower", which is measured. X covers only the identity.
   - The shear hasn't faded either: pipe 361 is at +0.034, twice the scatter (one simulation). I found no committed statement of the "four demands".

6. **limits. 4c follows only if "near-wall" reaches y = 0.** Then it already fails at any nonzero pressure gradient (−uv⁺ gets a term linear in y⁺). The observed insensitivity covers y⁺ 10 to 40, a band that moves away from the wall as u_τ → 0; no-slip doesn't forbid it there.

7. **limits. 4d follows only for laws monotone in the stress at every height.** The ordering reproduces within 0.0001, but is tight: against channels at 260 and 377 the plates fall below by 0.009 and 0.006. Laws reading slope escape. It is an upper bound, not evidence of a fit.

8. **decides. Line 58, "no further contradiction can be proved", isn't shown.** Different inputs permit any outputs only for an arbitrary functional. With monotonicity, continuity or wall behaviour, more may be provable. None was found; that is all.

## MAY CLAIM (strongest wording)
- **4a, rotation:** "A closed law in which rotation appears in no equation, coefficient or boundary condition keeps its non-rotating solution at every rotation rate. If that solution is unique, the law can't give the measured difference in channel or pipe."
- **4a, pipe:** "Near Re_τ 181, a law with one solution that uses only nearest-wall distance, viscosity, half-width and the shear-stress profile gives pipe and channel the same shear. Simulations differ by 0.053 in ln over y⁺ 10 to 40, so it misses one by at least about 0.026 on source means, 0.018 for the closest pair."
- **4b:** "Where the stress is below the reference, length and shear can't both keep their high-Re values. At Re_τ 300 with unchanged shear the length is 0.04 (y⁺ 20) and 0.08 (y⁺ 40) shorter."
- **4c:** "Shear that depends on y⁺ alone down to the wall, for every profile, violates the wall conditions at zero wall stress."
- **4d:** "A law whose length is monotone in the stress at every height shortens it on plates 252 and 359 by no more than in channels at 257 and 374."

## MAY NOT CLAIM
That total stress, wall units or separate curvature terms are exactly forbidden; that wall convergence is the proved cause; that the demands are otherwise compatible.

## NOT CHECKED
Sections 2 and 3; 0.110 and 0.057 (taken from committed output, not re-derived); the sources' statistical errors. No check script exists, so verify_logs wasn't run. No score, sealed, injection/suction or stationary-shear file was opened.
