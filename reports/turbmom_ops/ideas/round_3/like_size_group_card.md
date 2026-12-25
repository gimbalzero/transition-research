# Card: the like-sized group (Noemi, 2026-12-25; screen-grade, unjudged). PARKED

**Core.** Keep a band of like-sized swirls exact. Larger ones are main flow, smaller ones are what they take from and give to the band. The band must give back surroundings like those it lives in, *as histories*. Nature would need: (i) distant sizes matter less the farther they are, (ii) one size's surroundings are another size's band, rescaled, (iii) an error at the band's edge must not grow when fed back.
**Picture:** a cluster in a solid. **Carried:** probabilities of the band's histories.

## Forms (group exact in all: du_g = N_g[u_g, u_above, u_below]; only the return rule differs)
| | Surroundings | Self-consistency | Choices |
|---|---|---|---|
| **A** drawn replicas | independent histories | u_j = s^j u_m'(s^-2j t), s = 2^(-1/3) | which shell is reference; independence |
| **F** ratios in local time | u_below = w(tau) x yardstick, d tau = k A dt | law of w(tau) below = law of the band's middle ratio and triad phase | yardstick A; which statistics travel; independent draw |
| **L** drain + noise (lowest decimation constraint) | du = ... - gamma u + eta(t) | gamma = -<u* S>/<|u|^2>, eta = S + gamma u, S = interior's force from smaller | linear drain; noise independent |

Larger side in all: A's drawn history. Only input: flux (the unit). **No constant.** The rates are the band's own, so no lifetime is chosen. Also run: B (ratios, fixed clock), B2 (B, larger-side phase locked), G (F locked), H, J (live ratios). Written, not run: a cavity with response (boundary direct-interaction).
Plain shear removes no term.

## (a) Resolution or constant?
Argument: interactions at size ratio s weaken about as s^(-4/3) (Kraichnan locality, from memory), so given the *true* surroundings the edge error should fade with width. It says nothing about the loop. Cheapest calculation: a shell model, below. **In closed loop no form settled at any width.** Open loop suggests fading, too slowly and unevenly to call it a resolution.

## (b) Smaller swirls
The band supplies them through similarity, but *which* statistics travel (values, ratios, drain) is a closure choice, and changes the answer. The seed's objection 2 stands.

## (c) Equation or simulation
At once: it is a fixed point of a map on path laws, evaluated by sampling, like an impurity problem with its solver. Order of magnitude, box, band of factor 8 in size: 96^3 points, 4e4 steps, 20 loops: 7e11 point-steps (hours on 4 cores), once. One channel row at Re_tau 5000, if about 10 height bands each cost that: 7e12, against about 1e17 for direct simulation (from memory). Beyond the log layer similarity is lost, so bands are solved coupled: that is the whole flow. And if the needed width is what the shell test shows (8 octaves, factor 256), the band *is* the flow.

## (d) Between walls
Band = a range of wavelengths along the wall, all heights, exact. Larger bands: main flow with their histories. Smaller: two-time operators Gamma(y,y',t), noise covariance Phi(y,y',t), rescaled with height only where similarity holds. Not solved. Relative: Hwang & Cossu's isolated scales (tuned constant).

## Demands: proof or hope
Proof: averages never negative (all forms are real processes); the band's own interactions conserve energy and are blind to uniform carrying; still fluid is a solution (uniqueness unproved). Hope: blind to carrying for the *returned* histories (they must follow the flow; the shell model has no carrying, so **untested**); settles (**failed so far**); energy account with the surroundings (top and bottom flux agree to 2%, but the band carries 0.5 to 1.3 times the flux its surroundings claim); walls.
Limits: box and no viscosity built in; Coriolis exact in the band; zero stress and wall behaviour not worked.

## Test (marks written first, `marks.md`)
Sabra shell model, 22 shells; full C = <|u|^2>k^(2/3)/flux^(2/3) = **0.500** (shells 7-9), flatness F4 = 3.85. Bands n = 3 to 10 shells.
**Closed loop.** A: does not drain; C = 144 to 295 with *true* statistics at the first pass. B, B2, H, J: blow up at once. F, G, L: first pass finite, then blow up or lose the flux within 1 to 10 loops; unchanged in F, G at 10 to 50 times smaller step. In L the drain falls 0.33 to 0.07 while C climbs. Astrid's (7) fits this: drawn surroundings lack correlation.
**Open loop** (true surroundings, one pass, 8 draws, error about 0.01; not self-consistent):

| n | 3 | 4 | 6 | 8 | 10 |
|---|---|---|---|---|---|
| F | +11% | -6% | +45% | +0% | -4% |
| G | +3% | -9% | +40% | -4% | -7% |
| L | +17% | +18% | +22% | +57% | +36% |

Marks: M1 (within 10%, n>=6) **fails**; M2 (successive changes shrink): no closed-loop values; M3 (F4 within 15%) **fails** for F, G (5.5 to 8.5); M4 holds (open loop); M5 holds (F, n=6 and 8, within 3%).
Post hoc: averaged over inner shells, n = 4, 6, 8, 10 give F 0.65, 0.57, 0.55, 0.52 and G 0.61, 0.55, 0.52, 0.50. Which shell is read is a hidden choice.
Flaw: the model's own C drifts 0.61 to 0.36 across its range (intermittency), and it has one mode per size.

## Surprising prediction (from the open-loop numbers; needs a direct simulation to test)
For a narrow band in box turbulence, ratios replayed in local time will reproduce its level better than a drain plus noise built from the same data (shell, F against L: 0 to 11% against 17 to 57% at n = 3, 4, 8, 10; **at n = 6 it is the other way**, 45% against 22%).

## Against Kraichnan's constrained decimation (1985)
Same logic. Differences: the kept set is one size band, dense, not a sample across sizes; the constraint is similarity across size. L *is* its lowest constraint, and it did worst. A **sparse** band cannot work alone: zeroed partners block the hand-down (Grossmann & Lohse: constant about 70 against 8.4), and replaced partners move almost all coupling into the surroundings, which is the closure again. My shell test cannot probe density.

## Reach, kills
Reach if it closed: box and log layer computed once; other rows, 2-D and 3-D included, a simulation each with the same equations.
What would kill: A, its failed energy account already counts against it. F, G, L: a damped or root-finding solution finds no bounded fixed point. The core: in a solvable model a self-consistent band still misses by an amount that does not shrink with width.

## Forms tried: 9 (plus control A0 = A's first pass)
A: no drain. B: blows up (ratio tail to 1600); repaired with a two-shell yardstick (counted once): still blows up. B2: blows up with both. F, G: local time cured the first pass, loop runs away. L: loop runs away. H, J: blow up.

## PARKED on two things
1. A **derivation**: a return rule that gives the surroundings their *response* to the band, without simulating the next band.
2. A **computation**: solve the loop by damping or root finding, since plain iteration running away does not show there is no fixed point. I did not do it.
