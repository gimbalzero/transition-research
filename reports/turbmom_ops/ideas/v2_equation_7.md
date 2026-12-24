# Version 2, seventh form: pressure fading with its memory in time (2026-12-24, screen-grade)

Nothing fitted to a flow or an experiment. **No flow has been computed from it.** It is the [sixth form](v2_equation_6.md) without the choice that broke it.

**In words.** *A fluid particle changes its velocity only through pressure and viscosity. Swirls act on each other for as long as the fluid carrying them still has the velocity it had. The pressure
they make together ends that, slowly at first, then faster.*

## The equation, between smooth plane walls
Notation of the [fifth form](v2_equation_5.md): wave k along the wall, L exact linear operator, B exact nonlinear term with pressure, P projection, V = viscous operator with no slip.

1. **Mean flow, exact:** viscous stress - <uv> = the total stress that driving and shape require.
2. **Fluctuations:** du/dt = L u + ∫_0^inf A_s^H B(A_s u, A_s u) dxi_s. Random triads as in the fifth form (Stratonovich, same number for the three members of a triad, independent in s).
3. **Memory:** A_s is one operator per wave and lag s, the part that the swirl has kept after s:  dA_s/ds = -(1/2) P (h_s + V) P A_s, A_0 = 1.
4. **Fading by pressure:** h_s,k = (1/2) sum over stirring waves p of ∫_0^s dr < C[A_r a_p]^H C[A_r a_p] >,  C[a] v = grad Q(2 d_i a_j d_j v_i), Q = inverse Laplacian with zero normal gradient at the walls.
   a_p has the statistics R_p.

The averages close: one equation for R_k = <u_k u_k^H>, together with A_s.

## What follows exactly from this form
- **Energy is conserved for any family A_s:** <u, A_s^H B(A_s u, A_s u)> = <w, B(w, w)> = 0 with w = A_s u, because B conserves energy for every solenoidal field without flow through the walls. It holds
  for each s and each draw. So the memory may be any curve in time; "one rate" was never needed.
- **Never negative:** R is the average of a real random motion.
- **h_s >= 0 and grows with s,** as a sum of squares. A_s starts flat and bends down: the loss begins with the square of the lag, apart from viscosity.
- **Without walls and steady it is Kaneda's theory (LRA):** A_s² = G(s), triad time = ∫ G G G ds. So Ko = 1.72 and -S = 0.61 (own program). When the state changes in time it differs: here the present
  spectrum stands where his theory has the past one. This is by algebra; to be checked by the judge.
- **Uniform carrying:** grad a = 0, so C = 0.
- **Streaks:** a = (f(y,z), 0, 0) gives d_i a_j d_j v_i = d_i f d_x v_i = 0 for every v that doesn't vary along the flow. A bed of streaks alone fades neither streaks nor cross-flow motion.
- **Large swirls:** only grad a enters.

## Known misses and open points, before any judge
- **Ko 1.72 is just above the 1.5 to 1.7 asked. -S 0.61 is 7 to 17% above simulations** (0.569 and 0.519), and against LRA's published 0.66 an open difference of 8%. All known before this form was
  written: the box is not a test of it.
- **Turning about the wall-normal axis fades:** C = 2 Omega grad Q(w_y), up to sign, w_y the wall-normal vorticity. The fifth form was asked for zero. We think zero was right for "size" and is not an exact demand on
  velocity: a motion inside turning fluid does feel a Coriolis force. For the judge.
- **Shear and frame turning are still outside the memory.** Here the pressure idea says how they should enter: the mean flow makes pressure with each swirl too. Not done; rotation (17 rows) hangs on it.
- With shear, h_s mixes velocity components, so a streak that fades can leave a little cross-flow motion. Size unknown.
- Pressure gradient along the wall isn't zero at the wall; the no-slip condition is held by V alone.
- Earlier work on Kaneda's theory at a wall was benched (`first_principles/DERIV_LRA_T.md`). New here: conservation and positivity by construction. Whether that cures its failures isn't known.
- Cost: a memory curve per wave, about 10 to 40 lags, on top of the fifth form.
- Rough walls and supersonic heat flux: not contained.

## Choices left, none a number from data
Random triads for the true motion, white in time; loss shared equally by a pair; the stirrer's memory alone inside h; the present state for the past one; viscosity and fading in one exponent; mean flow left out
of the memory. **Gone against the fifth form:** one rate per swirl, size as the measure, its logarithm, one component at a time, the dropped exact term.
