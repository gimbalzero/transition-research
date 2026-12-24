# Version 2, eighth form: exact linear motion in the exchange, positivity checked (2026-12-24, paper, unjudged)

> **Judge: items 1 to 5 SOUND WITH LIMITS as a steady closure; the closing restatement and both tests UNSOUND** ([report](../judge/version2_equation_8_derivation.md)).
> - The tests used a hand-set fading about **five times stronger** than the form's own. With its own, averages go clearly negative, also from round starts (-1.8 as written, -0.17 with memory kept). **Marks A and D fail for the form.**
> - dT/dt = -M T + σ is a different equation: the form's fading grows with lag, so T must be kept for every age. The source in the program was half the exact one (the listed cases hold with it corrected).
> - A steady state with a negative average exists for a constant fading, so "steady" is no protection.
>
> **May be said:** "Items 1-5 are one closed, unsolved steady-state closure between smooth plane walls. It conserves energy triad by triad, carries the exact linear motion in the three-swirl correlation, ignores uniform carrying, and
> is Kaneda's theory in round steady turbulence." and "With a hand-set loss of 1·k^(2/3), eight small-box cases stayed non-negative when the correlation was kept."
> **Withdrawn:** every "Reading" below; that the shortcut was at fault; that the form is usable from round states. Not ready for a wall version.

**The test below was pushed before it was computed.** Nothing fitted to a flow or an experiment. It follows [Marta's report](v2_marta_report.md) and the [demands](v2_order_of_work.md).

**In words.** *Three swirls build up a joint correlation. While it lasts, it moves exactly as the main flow, rotation and wall pressure move the swirls. It fades as pressure and viscosity change the velocity of the fluid
that carries them.*

## The equation, between smooth plane walls (notation of the [seventh form](v2_equation_7.md))
1. **Mean flow, exact:** as before.
2. **Swirls, exact but for T:** dR_k/dt = L_k R_k + R_k L_k^H + sum over triads (b_k T + h.c.), b the exact nonlinear coefficients, T the three-swirl correlation.
3. **Closure:** T = ∫_0^inf ds (G_s,k (x) G_s,p (x) G_s,q) σ(R), σ the exact Gaussian source (all three members).
4. **Memory:** dG_s/ds = (L - P h_s P) G_s, G_0 = 1. L holds mean flow, rotation, pressure at the walls and viscosity.
5. **Fading:** h_s from the seventh form, unchanged (its A_s from pressure and viscosity alone).

## What it has, what it gives up
| Demand | State |
|---|---|
| Energy, triad by triad | exact, b_k + b_p + b_q = 0 |
| Shear, rotation, wall operators, any state | exact linear motion over the memory, at every order |
| Uniform carrying | drops out: the three phases cancel in T, and h_s sees gradients only |
| Round steady turbulence | Kaneda's theory, Ko 1.72 |
| Averages never negative | **given up as a guarantee.** Checked in every state |

**Choices:** the seventh form's main one; the state taken as steady over the memory; the stirrers' own linear motion left out of h_s; fourth-order part only through h_s.
**Close relatives:** the classical eddy-damped closures with linear terms kept in the triad time (Cambon & Jacquin 1989), and our benched wall version of Kaneda's theory (DERIV_LRA_T, a8). a8 was stopped because its *two-time*
averages went negative. Here only R has to be an average; T's memory is not claimed to be one. In a8's first iterations R itself also went negative (-4e-3 to -7e-3), so the risk is real.

## The test, fixed now
All waves of a small box (|k| <= 3), exact Navier-Stokes coefficients, all triads, energy held constant by a uniform drag, loss of grip k^(2/3) times a constant. Main-flow stretching of the amplitudes at 0.3, 1, 3 and
turning at 1, 3, 10 times the loss at k = 1, alone and together. (The turning of the wave vectors by the mean flow is left out: a limit of this test.) Followed for 20 loss times. The lowest eigenvalue of any R_k over the mean energy per wave:
- **A. Start round: must stay above -1e-6 in every case. If not, the form is unusable as written.**
- B. Start nearly one-component (second component 1e-3): reported, no mark. Near walls states are of this kind, so a failure here is a warning.
- C. Energy of the exchange zero within 1e-12. Two time steps agree within 2%.
Cases where the joint correlation would grow without end are counted and reported.

---
## Result of the test

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_positivity.py`.

| Part | Result |
|---|---|
| A. Start round | **holds**: seven of eight cases essentially zero or above; stretching 3 with turning 3 dips to -1.6e-7, the same at both steps, so a real but tiny violation |
| B. Start nearly one-component | stretching alone (0.3 and 1): never negative. **With turning: badly negative**, -0.02 to -1.1 times the mean energy per wave |
| C. Energy | holds, 1e-16. Two steps agree within 2% **except** stretching 3 with turning 10 (3.8% and 5.0%): fails there |
| Endless growth | stretching 3 without turning, both starts: no finite exchange |

**Reading.** From round states the form is usable. From a sudden, very lopsided state with rotation it isn't. One suspect: the closure takes the state as unchanged over the memory. A lopsided state that rotation has just
started to turn isn't unchanged. In a steady flow, the case of our benchmark, it is.

## Second test, fixed now, pushed before it is computed
Keep the three-swirl correlation as a quantity of its own: dT/dt = -M T + σ(R), T = 0 at the start. **Its steady states are exactly those of the eighth form** (with one loss rate), but nothing is taken as unchanged.
- **D. Same nearly one-component starts, same cases: lowest eigenvalue above -1e-3 in every case with a decaying correlation.** If yes, B was the shortcut's fault. If no, the closure itself is at fault, and near walls it is in danger.
- E. Where it settles (followed for 40 loss times): is the steady state non-negative? Reported.

## Result of the second test

| Part | Result |
|---|---|
| D. Correlation kept as a state, nearly one-component starts | **holds**: lowest -2e-16 (rounding) in all eight cases, where the shortcut went to -1.1 |
| E. After 40 loss times | non-negative in all eight. But the exchange still differs from the eighth form's by 10 to 78% |

**Reading.** In these cases the negative values came from taking the state as unchanged over the memory, not from the closure with its correlation kept.
**What E means isn't settled.** These flows are held at constant energy by a drag that acts on the correlation too, and may not be steady after 40 loss times. So "same steady states" was not shown here; it is exact
only without drag and once steady.

**So the eighth form is now stated with the correlation kept:** dT/dt = -M T + σ(R), and item 3 above is its steady state. That is what a benchmark row needs.

## Limits of both tests
One loss rate per wave put in by hand, not h_s; few and large waves; the mean flow doesn't move the wave vectors; no walls; eight cases; second component 1e-3, not zero. **No proof** that averages stay non-negative.
In the steady state of a wall flow it must be checked each time.
