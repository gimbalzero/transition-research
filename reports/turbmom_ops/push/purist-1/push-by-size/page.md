# The push and the kicks on the roll, by size (Vivienne, 1 January 2027)
Lines pushed first: [lines.md](lines.md) (a4acaffa), [lines_lag0.md](lines_lag0.md) (5bb75875). **Unjudged.** Box 3:2:1, shear alone, viscosity .04, **net 20 only**. Outputs: [split.txt](split.txt), [lag0.txt](lag0.txt).

## 1. The push read at p = .5, by the larger leg of each pair
| larger leg, k^2 up to | true (share) | pairs | pairs/true |
|---|---|---|---|
| 2 | -.013 +- .001 (12%) | -.002 | **.16** |
| 5 | -.038 +- .002 (35%) | -.025 | .66 |
| 10 | -.039 +- .001 (36%) | -.025 | .65 |
| 20 | -.018 +- .001 (16%) | -.008 | .47 |
| large (up to 5) | -.051 | -.027 | **r_L = .53 +- .03** |
| the rest | -.056 | -.033 | **r_S = .59 +- .01** |

**Word by the lines: "the loss is spread over all sizes".** I had staked the largest: **wrong.** Classes add up to K within .7% (true) and the whole is .565 +- .013 as before.
So the box-or-fluid test by size, prepared for a loss among the largest, has lost its reason. The prediction for a 6:4:1 box as a whole stands unused.

## 2. The push at lag zero, by the wave q that carries the average
True .208 +- .003, pairs .142, ratio .68 +- .01 (Yolanda .222 +- .013 and .141: met).
| wave, k^2 up to | 2 | 5 | 10 | 20 |
|---|---|---|---|---|
| true | -.070 | -.094 | -.036 | -.008 |
| pairs | -.040 | -.064 | -.029 | -.010 |

- **Where: .91 of the shortage comes from waves up to 5: "the largest waves are what is short".**
- **What:** pairs' waves given the true energies, shapes kept, regain **.67 +- .01**: between the lines, so the number only. Two thirds weaker swirls, one third other shape. I had staked shape for at least half: wrong.

*This doesn't contradict section 1.* Here a wave is named by itself; there a pair by its larger leg, and after memory has acted. A large wave q = (x, y, 0) of size 4 makes a pair of size 5. What is short at the start is the largest waves; what they push through is spread.

## 3. The kicks at lag zero
| | true swirls | pairs' swirls | |
|---|---|---|---|
| kicks of independent swirls on the roll, D0 | .00217 +- .00007 (Ada .00219: met) | .00129 | **x = .59 +- .02** |
| from pairs with both legs up to 2 | .00148 | .00096 | .65 |

Predicted x = .74, range .66 to .81. **Outside: the account "independent kicks hold .42, pairs' swirls kick a bit less" is incomplete.** With x = .59 it gives a roll of .26 of the true one, where pairs have .32. Pairs' roll is *stronger* than kicks at one moment say. Their kicks may last longer; I haven't looked.

**What stands:** true independent kicks are two thirds from pairs with *both* legs up to 2, that is from a handful of waves. Pairs' swirls kick .59 as hard. And even the true ones, if independent, hold only about .4 of the roll (Ada).

## What it all says, and where I stop
Pairs are short everywhere by about the same factor once memory acts; at the start the shortage is in the largest waves and is mostly plain weakness. But those waves are weak *because* pairs' flow is weak: cause and effect run in a ring, and a settled flow can't say where the ring starts. **No further question from this fault.** What a claim of our own has to explain is the larger half: *what makes the few largest swirls kick the roll together, where independent ones would hold only .4 of it.*

**Not checked:** net 40, a second program, pairs at half the step. The two larger files aren't committed; their hashes are in `not_committed.sha256`. **Free choices:** the larger leg as label, 5 as border, the lines.

## Lab book entry
**The push and the kicks on the roll by size (Vivienne, 1 January 2027).** **Question.** Where do pairs lose the push on the longest roll, and do their swirls kick less? **Reasoning.** Push and kicks at lag zero are exact sums over one-time averages: K0 linear in R_q, D0 = sum (k.R_q k)(R_p)_vv + (R_p k)_v (R_q k)_v. With memory the nudged force splits by pairs of waves. **Outcome.** Unjudged. At p = .5 the loss is spread (.53 large, .59 rest; I had staked the largest). At lag zero .91 of it lies in waves up to k^2 = 5, two thirds of it plain weakness. Kicks .59 of the true ones, predicted .66 to .81. **What broke.** "The largest waves are the fault", and the simple account of the weak roll. **What it taught.** In a settled flow weakness feeds itself; its seat can't be found by comparing parts. The open half is why true kicks are organised.
