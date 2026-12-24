# Version 2: how rotation and the main flow can enter the memory (2026-12-24, paper, unjudged)

> **Judge: SOUND WITH LIMITS, without walls** ([report](../judge/version2_rotation_and_shear_derivation.md)). May be said: "In round turbulence exact turning, put into the seventh form's memory as a phase, doesn't change its exchange. One random number for
> all lags repairs this without walls and conserves energy." Withdrawn: "however the memory is chosen" (only the phase drops out), and any claim for wall flows, where turning can change this exchange by up to 67% in
> made-up states. For general states f isn't fixed by S alone, so the amount isn't definite there. Check 4 holds for all triads on the inviscid power law; the viscous range is untested.

**Pushed before the checks are computed.** Results go below the line.

## The obstruction in the seventh form
In the [seventh form](v2_equation_7.md) a triad acts through A_s^H B(A_s u, A_s u) with one independent random number per lag s. Put the exact linear motion into A_s, for one wave in turning fluid
a(s) = g(s) e^(-i w s). The averages contain only |a_k a_p a_q|² = G_k G_p G_q. **The phases cancel.** The triad time is ∫ G G G ds whatever the mismatch w = w_k - w_p - w_q is.
So rotation can't slow the exchange of energy in this form, however the memory is chosen. Known physics (and the classical closure for turning turbulence, Cambon & Jacquin 1989) has
theta = Re 1/(mu + i w) = mu/(mu² + w²): swirls whose waves run out of step stop working on each other.

## The repair
Lags must be able to interfere. Use **one** random number per triad for all lags:
 du/dt = L u + [∫_0^inf dr f(r) E_r^H B(E_r u, E_r u)] dxi,
E_r = the exact linear motion (turning, main flow, its pressure), f = the loss of grip. **In words:** *swirls work on each other in step with the exact linear motion until they lose their grip.*
- The triad time becomes (1/2)|∫ f e^(iwr) dr|² = (1/2)∫ S(r) e^(iwr) dr over all r, S(r) = ∫ f(t) f(t+r) dt. So f must be chosen with S = G_k G_p G_q.
- Energy: <E_r u, B(E_r u, E_r u)> = 0 for every r, so the sum over r with any f, positive or not, conserves it, draw by draw. Averages stay non-negative.
- A real f with autocorrelation S exists only if the cosine transform of S is nowhere negative.

## Checks, fixed now
1. Exponential loss S = e^(-mu r), f = sqrt(2 mu) e^(-mu r): theta = mu/(mu² + w²) within 1e-6, and 1/mu without rotation.
2. A small made-up system (random conserving B, random energy-conserving linear motion): the new exchange changes the energy by less than 1e-12 of its size, for an f that changes sign too.
3. The seventh form's exchange in the same setting doesn't depend on w: ratio 1 within 1e-12.
4. With the pressure memory of Kaneda's theory on the power law (triads 1:1:1, 1:0.5:1, 1:0.1:1): is the cosine transform of S non-negative (above -1e-3 of its value at 0)? **Not known beforehand.** If not, the
   repair doesn't fit the pressure rule.
5. Same S: how much does theta fall at w = 1/(its value at w = 0)? Reported, no pass mark.

## Known limits, said beforehand
- The three-number rule S = G_k G_p G_q is for one number per swirl. Between walls G is an operator and f belongs to a triad, not to a wave. How to write that is open, and it may fail.
- E_r with shear isn't energy-conserving by itself. The proof above doesn't need that, but E_r u can grow with r; f must fall faster.
- The idea for turning turbulence without walls is known ground. Benchmark rows with rotation are not used here.

---
## Result

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_spin_in_memory.py`.

| Check | Result |
|---|---|
| 1. Exponential loss gives mu/(mu² + w²) | holds, 3e-13 |
| 2. Energy conserved with an f that changes sign | holds, 5e-17 |
| 3. Rotation has no effect on the seventh form's exchange | holds exactly: **the seventh form can't be right for rotating flows as written** |
| 4. Pressure memory allows a real f | holds for the three triads tried; lowest value 4e-6 of the top, not negative |
| 5. Triad time at w = 1/theta_0 | 0.70 of its value without rotation, against 0.50 for exponential loss |

Check 5 in words: with the pressure memory swirls hold on firmly at first and then let go, so a little rotation hurts their exchange less than one constant rate would say.

**What this gives:** without walls, a conserving, never negative exchange that rotation weakens by a definite amount, with no new number. **What it doesn't give:** the size of any effect in a flow.

**Open, and it can kill the idea between walls:** there the memory is an operator, and f must be found for each triad from the product of three operators. For numbers it follows from S; for operators no
construction is known here. This is the next step, by hand.
