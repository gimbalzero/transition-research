# Version 2, seventh form: pressure fading with its memory in time (2026-12-24, screen-grade)

> **Judge: SOUND WITH LIMITS**, as one closed, unsolved equation between smooth plane walls ([report](../judge/version2_equation_7_derivation.md)). Not derived from the Navier-Stokes equations, not one
> assumption, and not all exact demands hold. The form was selected with box data in view, so the box doesn't support it. Text below corrected after the ruling.

Nothing fitted to a flow or an experiment. **No flow has been computed from it.** It is the [sixth form](v2_equation_6.md) with the whole memory curve in place of one rate.

**In words.** *A fluid particle changes its velocity only through pressure and viscosity. Swirls act on each other for as long as the fluid carrying them still has the velocity it had. The pressure
they make together ends that, slowly at first, then faster.*

## The equation, between smooth plane walls
Notation of the [fifth form](v2_equation_5.md): wave k along the wall, L exact linear operator, B exact nonlinear term with pressure, P projection, V = viscous operator with no slip.

1. **Mean flow, exact:** viscous stress - <uv> = the total stress that driving and shape require.
2. **Fluctuations:** du/dt = L u + ∫_0^inf A_s^H B(A_s u, A_s u) dxi_s. Random triads as in the fifth form (Stratonovich, same number for the three members of a triad, independent in s).
3. **Memory:** A_s is one operator per wave and lag s, the part that the swirl has kept after s:  dA_s/ds = -(1/2) P (h_s + V) P A_s, A_0 = 1.
4. **Fading by pressure:** h_s,k = (1/2) sum over stirring waves p of ∫_0^s dr < C[A_r a_p]^H C[A_r a_p] >,  C[a] v = grad Q(2 d_i a_j d_j v_i), Q = inverse Laplacian with zero normal gradient at the walls.
   a_p has the statistics R_p.

Reading: ^H is the adjoint, and A_s is not Hermitian, so A_s^H and A_s can't be swapped; the sum runs over all p, both signs; infinitely many independent copies; the noise has the same strength at every s;
a_p is independent of the swirl; PVP is the no-slip Stokes operator. h_s uses only A_r with r < s, so R fixes the memory step by step, with no choice between solutions.

The averages close: one equation for R_k = <u_k u_k^H>, together with A_s.

## What follows exactly from this form
- **Energy is conserved for any family A_s:** <u, A_s^H B(A_s u, A_s u)> = <w, B(w, w)> = 0 with w = A_s u, because B conserves energy for every solenoidal field without flow through the walls. It holds
  for each s and each draw. So the memory may be any curve in time. Judge's program: zero within 3e-14.
- **Never negative:** R is the average of a real random motion.
- **h_s >= 0 and grows with s,** as a sum of squares. A_s starts flat and bends down: the loss begins with the square of the lag, apart from viscosity.
- **In steady isotropic turbulence it is Kaneda's theory (LRA)**, not in every flow without walls**:** A_s² = G(s), triad time = ∫ G G G ds. So Ko = 1.72 and -S = 0.61 (own program). When the state changes in time it differs: here the present
  spectrum stands where his theory has the past one, in the transfer and in the memory. Checked by the judge.
- **Uniform carrying:** grad a = 0, so C = 0.
- **Streaks:** a = (f(y,z), 0, 0) gives d_i a_j d_j v_i = d_i f d_x v_i = 0 for every v that doesn't vary along the flow. A bed of streaks alone fades neither streaks nor cross-flow motion.
- **Large swirls:** only grad a enters.

## Known misses and open points, before any judge
- **Ko 1.72 is just above the 1.5 to 1.7 asked. -S 0.61 is 7 to 17% above simulations** (0.569 and 0.519), and against LRA's published 0.66 an open difference of 8%. All known before this form was
  written: the box is not a test of it.
- **Turning about the wall-normal axis fades:** C = 2 Omega grad Q(w_y), up to sign. For general 3-D motion "no fading" is not an exact demand, since the turning frame adds a force that the motion feels. But C is the
  other part of that force, the one pressure cancels. For plane motion independent of y (only without walls or with slip walls) no effect is exact, and this form violates it, as Kaneda's theory does. Counting
  the turning of a particle's velocity, seen from outside, as lost memory is an assumption. (The first version gave a wrong reason.)
- **Shear and frame turning are still outside the memory.** Here the pressure idea says how they should enter: the mean flow makes pressure with each swirl too. Not done; rotation (17 rows) hangs on it. In round turbulence, turning put into the
  memory as a phase doesn't change the exchange: [argument, check and a repair without walls](v2_spin_in_memory.md).
- **Streaks mixed with other motion leak:** h_s mixes velocity components, so a fading streak leaves up to 2% of its amplitude as cross-flow motion. Streaks then supply 0.03, 0.4 and 3.4% of the fading of motion
  that doesn't vary along the flow, at streak strengths 1, 10 and 100 (judge, made-up states). Exact would be zero. Real states unknown.
- Inherited from the fifth form: R = 0 always solves it; whether a turbulent state exists is unknown; very long streaks fade swirls that vary along the flow, the same mean shear doesn't; helicity and plane
  enstrophy not guaranteed; the source of wall-normal vorticity goes as y.
- Pressure gradient along the wall isn't zero at the wall; the no-slip condition is held by V alone.
- Earlier work on Kaneda's theory at a wall was benched (`first_principles/DERIV_LRA_T.md`). New here: conservation and positivity by construction. Whether that cures its failures isn't known.
- Cost: a memory curve per wave, about 10 to 40 lags, on top of the fifth form.
- Rough walls and supersonic heat flux: not contained.

## Choices left, none a number from data
**The main one: swirls lose their grip on each other exactly as pressure and viscosity change a particle's velocity.** (That only pressure and viscosity change it is exact; that this ends the grip is assumed.)
Then: the receiver keeps the adjoint memory; the three memories multiply; stirrers Gaussian and independent; random triads for the true motion, white in time; loss shared equally by a pair; the stirrer's memory alone inside h; the present state for the past one; viscosity and fading in one exponent; mean flow left out
of the memory. **Gone against the fifth form:** one rate per swirl, size as the measure, its logarithm, one component at a time, the dropped exact term.
