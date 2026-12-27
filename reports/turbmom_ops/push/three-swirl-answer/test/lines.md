EXAMINER REPORT  mode=LINE  commit=b7c4d40ab1a0ae57e9f7c9173210263ccfdbe0e4
# Lines for the three-swirl answer (Waltraud). Fixed before any of the 40 nets, or any test net of B, was solved with the form
**Seen before:** the author's page and logs (three practice nets, not counted), Osmund's truths, the series' report. My practice: nets of six 7001, 7002; wave nets with seed 800, sizes 4 to 16, pair closure and
random runs (`b/p1.log`: errors of pairs with geometric / scrambled signs +0.15/+0.10, +0.05/+0.06, +0.10/+0.09, +0.06/+0.04, +0.04/+0.02, +0.02/+0.03). So B's trend isn't blind on one net per size.
**Program checks, done and passed** (`b/chk1..3.log`): couplings of my wave nets against (v.grad)v in space (1e-16); my own pair closure in time against ring = 0 (1e-4 or better); my own full vertex of one trio, own sign
convention, against the author's on the same grid (h to 2e-5); weak slopes on two nets, pairs 1.7 to 5 (toward 2), full 3.2 to 3.8 at the weakest step (toward 4).

## Common to A and B
- **Error** e = ln(h_form / h_true); h = energy handed to the weakly fed swirls. Per net W = the larger |e| of its two twins (A).
- **A solve:** followed up from weak coupling at range 10 (author's follower), then ranges 20 and 40 (257 points in A; in B the finest that fits). **No answer** (a miss) if: not reached, also not on a second try from a quarter of the
  coupling with half the step; residual above 2e-4; balance worse than 1% of h (1e-4 absolute for h below 0.01); or h moves by more than 3% between the two finest ranges. A move of 1 to 3% is kept as that solve's uncertainty.
  Always the finest range is scored. Period: 6 solves repeated with period 30; a change above 1% makes A no decision.
- **Impossible averages:** C(w) < -1e-3 of its peak, or E < 0, in a settled solve and at both finest ranges, one case suffices: that version can't be a law of averages (form dead). The quasi-normal closure falls by this line, rightly.
- **Trivial baselines:** equal sharing of energy; "twins are equal" for signs (coin: 11 of 22).

## A. The 40 nets (truth: Osmund's h, 0.02 to 0.3%). Rivals: pairs with whole memories; OG rungs 1 and 2 as stored
| Line | pass | fail | else |
|---|---|---|---|
| A1 clearly nearer than whole-memory pairs | W_full < W_pair on at least 32 nets AND median of W_full/W_pair at most 0.5 (a miss counts as infinite) | 26 or fewer nets, or median ratio 0.8 or more | no decision |
| A2 sees the ring's sign, 22 nets with true twin gap above 0.03 | sign right on at least 18 | 14 or fewer | no decision |
| A3 has an answer | at most 4 nets with a miss | more than 10 nets | no decision |
Reported, not deciding: size of the gap within half of the truth; the 18 small-gap nets; largest error of ln E; W against rungs 1 and 2 (same count and ratio; a claim "nearer than rung 2" needs A1's two numbers).
**ALIVE:** A1, A2, A3 pass and no impossible averages. **FORM DEAD:** any fails. **Core** ("four swirls live as long as their members"): can't die here, since the crossed graphs aren't computed; failing A1 or A2 hits the form only.
*Would A kill a model known to work?* At weak pushing the textbook next order passes A1 and A2 by its slope; at half memory OG rung 2 fails A1 (its median error equals rung 1's), as the judge found by other means. No change needed.

## B. Many rings with signs from geometry
**Nets.** N points in the unit ball, at least 0.5 apart; each pair of points is one wave k; flow odd under x -> -x, so each wave has one real amplitude along one random fixed direction across k. Couplings are the exact Navier-Stokes ones
(a Galerkin cut, energy kept). Every three points make a trio, every four a ring. Swirls N(N-1)/2, **partner trios per swirl N-2**. Flipping the sign of a point's shift makes averages of two different swirls vanish exactly, also with scrambled signs.
Loss n = k^(2/3); the third with the longest waves fed F = 1, the rest 0.1 (no mean shear). *Left out:* the second direction across each wave, complex amplitudes.
**Strength** held by the coupling c: memory share s_a = (loss by partners) / (own loss + loss by partners), at zero frequency in the pair closure, averaged over swirls = **0.5** (deciding), 0.65 (reported).
**Partners that count:** N_eff = (sum of trio shares)² / (sum of squares), swirl mean. N-2 and N_eff both given; **N_eff is the abscissa.**
**Scrambled:** each trio's three couplings times one random sign: squares, energy keeping and the pair closure's answer are unchanged to the last digit. Three draws per net.
**Sizes and nets** (seeds 1, 2, ... per size, none dropped): N = 4, 6, 8, 12, 16, 24 with 16, 12, 10, 8, 6, 4 nets at s = 0.5; N = 6, 12, 24 with 8, 4, 2 at 0.65.
**Runs:** step 0.02, 2e6 time units (N to 8), 5e5 (12), 3e5 (16, 24), 100 batches; standard error of ln h to be under 0.004, else twice as long. Half step on one net per size: must agree within 3 standard errors, or 0.3%.

**Reading.** r_geo(N), r_scr(N) = root mean square of e over nets (noise of the runs taken off in squares). Fit r ~ N_eff^-p over all six sizes, 90% interval by resampling nets. Ratio q = r_geo/r_scr at the two largest sizes pooled.
| Outcome | asks | means, on these nets |
|---|---|---|
| test works | p_scr interval lies above 0.5 | else **can't tell**: even random signs didn't cancel |
| rings CANCEL | p_geo interval above 0.5 and q < 1.5 | pairs get better with partners, geometry spares them |
| rings ADD | p_geo interval below 0.5 and q > 2 | pairs stay wrong however many partners |
| PARTLY | p_geo interval above 0.5 and q of 1.5 or more | error falls, geometry leaves a larger share |
| can't tell | anything else, or s = 0.65 giving the opposite outcome | |
**Does the form help there?** Full vertex on geometric nets: N = 6 (seeds 1 to 8), 8 (1 to 4), 12 (1, 2; range 10 only if 20 doesn't fit). *Helps:* |e_full| at most half |e_pair| on at least 10 of 14, at most 2 misses. *Doesn't:* on 6 or fewer, or more than 4 misses. Else no decision.
Nets where both errors are under 0.004 (noise) count for neither side.
*Baseline:* with rings cancelling, "do nothing" (pairs) wins at large N by itself; then the form's gain is only worth its cost at few partners.
*Would B wrongly kill a model known to work?* The random-coupling model is the scrambled column; pairs must come out right there at large N. That is the "test works" line.
**For the idea as a whole:** ALIVE if A alive and the form helps in B. If A is alive and B undecided or not reached: ALIVE on six swirls, PARKED for many. Core dead: not reachable in this job.
