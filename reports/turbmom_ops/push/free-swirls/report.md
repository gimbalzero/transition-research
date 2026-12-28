# F4, follow only the free swirls: the killer test (Irmlind, examiner, 28 December 2026)

## The answer in five lines
1. **The killer doesn't fire: form alive by the lines** ([lines.md](lines.md), committed before any growth rate). Screen-grade, one hand, unjudged.
2. Nine waves: 2 to 4 waves followed give lambda < 0 (two boxes, three viscosities). I had expected 5 to 7.
3. Net with small swirls: the slowest-varying 58 of 5722 real numbers at Re 400, 82 of 11202 at Re 600 and 122 of 24590 at Re 900 give lambda < 0. That is s = 0.015, 0.013, 0.010 of the numbers that hold 99% of the dissipation (line: at most 0.5).
4. Those few hold much of the swirls' energy (0.72 to 0.81 in the net), though not above the 0.95 the lines name.
5. **This saves no work and closes nothing.** The rest must still be computed (F4 says so itself). lambda < 0 says the rest is settled by the followed swirls, not that it can be had cheaply.

## Nine waves
n is the smallest number of followed waves with lambda + 2 se < 0, over all 511 sets. Time 100000, dt .05, repeated at .025; n is the same at both.

| box | Re | n | a best set (waves) | lambda, se | its share of swirl energy | least share of any set with lambda < 0 | deaths |
|---|---|---|---|---|---|---|---|
| 4 pi x 2 pi | 300 | 2 | 3,8 | -0.0025, 0.0002 | 0.10 | 0.10 | 36 |
| 4 pi x 2 pi | 600 | 3 | 3,4,8 | -0.0038, 0.0001 | 0.18 | 0.18 | 1 |
| 4 pi x 2 pi | 1200 | 3 | 3,4,8 | -0.0013, 0.0001 | 0.22 | 0.22 | 0 |
| 1.75 pi x 1.2 pi | 300 | 2 | 3,6 | -0.0007, 0.0003 | 0.28 | 0.14 | 46 |
| 1.75 pi x 1.2 pi | 600 | 3 | 3,4,8 | -0.0026, 0.0003 | 0.22 | 0.22 | 3 |
| 1.75 pi x 1.2 pi | 1200 | 4 | 1,3,6,9 | -0.0030, 0.0001 | 0.28 | 0.25 | 0 |

- n = 2 rests on the best of 511 sets; in the second box at Re 300 it is 2.5 se, so read it as "2 or 3".
- n rises with Re in the second box. Three viscosities of a nine-wave model say nothing about high Re.

## Net
Box 1.75 pi x 1.2 pi, time 1000. N_q is the smallest followed cut with lambda + 2 se < 0, in real numbers. In all three it comes from family B (smallest wave length number |k| first).

| Re, K | all numbers | N_99 | last cut with lambda not below zero (dt .1) | N_q | lambda at N_q: dt .1 / .05 (se) | s = N_q/N_99 | share of swirl energy |
|---|---|---|---|---|---|---|---|
| 400, 16 | 5722 | 3770 | 28: +0.0155 (.0043) | 58 | -0.0121 (.0041) / -0.0196 (.0037) | 0.015 | 0.72 |
| 600, 20 | 11202 | 6208 | 58: -0.0023 (.0021), no sign | 82 | -0.0166 (.0018) / -0.0102 (.0029) | 0.013 | 0.79 |
| 900, 26 | 24590 | 12010 | 82: +0.0031 (.0018), no sign | 122 | -0.0147 (.0019) / -0.0134 (.0014) | 0.010 | 0.79 |

- **lambda of nothing followed:** +0.046, +0.039, +0.034. With every |kx| = 0 wave followed it stays positive (+0.030, +0.027, +0.028).
- **The other families need about the same or more:** most energy first (C) and largest share in the free disturbance first (D) give N_q of 84 to 168; whole kx planes (A) need 908 at Re 400 and 1442 at Re 600.
- **At Re 900, 122 is an upper limit by a coarse step:** the nearest smaller cut (82) has no sign.
- **What this is in words:** the free part is a handful of long waves. Their number grows slowly over these three viscosities (58, 82, 122), slower than N_99. Three points don't give a law.

## Controls
| Control | Got |
|---|---|
| Nothing followed | lambda > 0 everywhere; net: two nearby true solutions grow as the linear code says (relative difference 9e-7 at Re 400, 4e-7 at 600) |
| Nine waves, eight followed | -nu V_i within 0.03% |
| Net, only waves above 0.9 K free | lambda = -0.55, -0.57, -0.64 |
| Net, only kx = 0 followed | lambda >= 0 |
| Full equations, a copy with another flow's rest, given the followed history (over 800 units at Re 400, 500 at 600) | 400: 58 closes in (to e^-17), 28 doesn't. 600: 82 closes in (to e^-8, still falling), 122 (to e^-15), 28 doesn't |
| Re 400 with K 22 for 16 | 28: +0.0051 (.0018), 58: -0.0199 (.0017). Same N_q |

The copy test is the strongest of these: it uses the full equations, not the linear spread. One start per viscosity; not run at Re 900.

## Where the lines weren't kept
- **One pair of step sizes disagrees.** Re 400, 28 numbers: +0.0155 (.0043) at dt .1, +0.0046 (.0031) at .05, 2.06 standard errors apart (limit 2). Neither is below zero, nor is it at K 22, so N_q = 58 isn't touched. A second pair, Re 600 at 122 numbers (not a deciding cut), is 2.2 apart, both clearly below zero. Read by the strictest letter, "that cell gives no answer" could be taken to drop the whole of Re 400 and 600; then the net has one viscosity and by the lines gives **no answer**. I read "cell" as the one cut. The judge of this should know.
- The .05 runs start from other states than the .1 runs, so they also test the start.
- The programs for lambda were changed after the lines: the disturbances' kz = 0 part is now kept a real field. Without that a round-off part, damped only by viscosity, hides faster decay. It can only raise the measured lambda, so strongly negative values in the first runs (seed 1) are upper limits; no sign near zero depends on it.
- Re 400, K 22: the first start for ordering the waves died, another was used. Two of the starts of one Re 400 run died and were started again, as the lines allow.
- The finer cut for C and D at Re 400 was run at 84, not at the middle of the deciding step (40). It doesn't change N_q.
- I looked at partial values while runs were going, to choose the finer cuts.

## What it can't say
- Nothing about walls with no slip, a log layer, or Re where small swirls are many times smaller than the box. The net is coarse: the swirls holding 99% of its dissipation are about half or more of all its numbers, so s would likely fall further on a finer net, but that was checked only once (Re 400, K 22).
- The followed sets are chosen from four families; a smaller set may exist, so N_q is an upper limit.
- lambda is a time average for single growth of the linearised rest along the true path. It doesn't bound short bursts of growth, and it doesn't say how small the spread stays when the followed swirls are known only roughly.
- A negative lambda was found for the rest *given the exact history* of q. F4 also needs an equation for q that doesn't ask for p. None is given here.
- Nothing here bears on our closure, on any benchmark row, or on a number of our equation.

## What it means
The page's own line "lambda < 0 only with nearly every wave followed" is not what happens. What stands against F4 is its cost: with C = 0 it is the full flow. It becomes worth something only with a cheap way to the rest, or an error bound for a small spread. Neither was looked for.
