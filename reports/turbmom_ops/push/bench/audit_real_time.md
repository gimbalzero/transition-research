# For the audit: form 1c with its memory cut at 1.5 units, in real time in a channel (Emmeline, 26 December)
**State: ready for the audit (18:55 UTC). Not judged.** RT2 ended 18:48 UTC and holds, so by the frozen line RT1 counts.
**The reader of the runs wasn't blind.** Before reading RT1 I had read the log, csv and memory figures of RT3, a run that the row guard then turned out not to have cleared. RT3 is dropped and nothing of it is used. I had also predicted, before the runs, that RT1 lives.

## What this is, for somebody who knows nothing of it
Form 1c is a closed equation for the averages of swirls in turbulence, R, with a memory G: what swirls of an earlier time still do now. Here it is stepped in time between two walls at Re_tau 150, mean flow free, on a coarse net (8 x 8 waves, 28 modes) in a small box, from a made-up start. Question: do the swirls last? Equations: [bench.md](bench.md); program, runs, words and lines, all fixed before the runs: [real_time.md](real_time.md); what the terms mean exactly: [definitions.md](definitions.md).

## The claim, word for word
> "In form 1c with its memory cut at 1.5 units the swirls last for 20 units, as they do, on average over 128 draws, in the exact equations on the same waves. From this start, in this box, on this net; screen-grade. Past t = 8 at step 0.02 only. A window can make a state look steady; this is no steady state of form 1c."

The condition for saying it, fixed before the runs: RT2 within 5% at every whole t it reaches from 1 on, and at least to t = 3. Met.

## The runs
| Run | Differs from RT1 by | Word | Against RT1 (line 5%) | Log |
|---|---|---|---|---|
| RT1 | - (step 0.02, window 1.5, border 1e-6, to t = 20) | "lives for 20 units" | - | `run_logs/RT1.*` |
| RT2 | step 0.01, to t = 8 | "ran to its end" | at every whole t from 1: at most 1.3% energy, 1.7% <uv>; at any time from 1 on at most 1.7% | `run_logs/RT2.*`, [comparison](run_logs/RTcompare.log) |
| RT4 | window 3, to t = 5 | "ran to its end" | from t = 2: at most 1.8% energy, 2.2% <uv> | `run_logs/RT4.*` |
| RT5 | border 1e-8, to t = 5 | "ran to its end" | from t = 1: at most 0.05% | `run_logs/RT5.*` |
| Cdead | exchange off | "no answer" at 20; "died" at 22.08 | control: must not live | [cdead_reading.md](cdead_reading.md) |
| C-exact | the exact equations on the same waves, 128 draws | "lives for 20 units" | control by Cressida | `push/exact-control/` on `claude/push-exact-control` |
| Births | rule for births, small cases only | the bench's small negative averages come from its rule | no word hangs on it | [births.md](births.md) |

How each line of the table of words was read for RT1: [rt1_reading.md](rt1_reading.md).

## Is RT1's step safe from the fault that spoiled part (a) of the later search?
There, step 0.04 let strongly stirred flows run away ([factor_search_plan.md](factor_search_plan.md), end). **RT1's step is 0.02, its flow isn't stirred, and what speaks for it is this:** the energy budget is missed by at most 0.03% of the work in any unit, where the case that ran away at 0.04 missed it by 0.2% at step 0.02; all numbers finite over 1000 steps; every cap certified. **That excludes running away, not a quieter error of the step. RT2 at half the step is the test for that: 1.7% at most, up to t = 8.** After t = 8 nothing tests the step but the budget.

## Where I would attack this
1. **The start** carries 1.48 times the stress a steady mean flow can hold. The first units are its settling, and may decide what comes after.
2. **The window.** Memory older than 1.5 units is dropped. RT4 tests 3 units only to t = 5. RT6 (nothing dropped) and RT4x (window 3, to 20) are separate and get their own audit. The figures on what the cut drops are closed and wait for the owner.
3. **Birth rule and border** are rules of the arithmetic, not of the equation. RT5 tests the border to t = 5; births whole were tested on small cases only, not at Re_tau 150.
4. **One net, one box, one start.** Nothing was refined.
5. **The same page behind two programs.** Anatole's second program agrees on four cases, but takes its definitions from mine; the big case only to t = 1.
6. **"Lives" has soft lines:** 10% of the wall stress and slopes of 0.01 a unit, fixed before the runs. Over the last 5 units energy still moved 1.4% and <uv> 1.8%.
7. **Step and window errors are of one size** (1.7% and 2.2%), and small against the line of 5%, but not against the 1.4% to 1.8% by which RT1 still moves at its end.
8. **Lost machine time isn't in it:** RT1, RT2, RT4 and RT5 each ran in one go; no saved state was loaded, so the danger with signs of the basis doesn't touch them.

## How to check it
`python tools/v2_bench_channel.py RTcompare FOLDER` with the four csv files in one folder; `real_word` in the same file gives the words from a track; RTcheck (15 s) must end with 19.05937850. Frozen programs: c2c689e7 (RT1's checkout 9cfa4c5 has the same). The csv files hold time, energy, largest <uv> and lowest averages; no bulk velocity, by the printing rule.

## Not claimed
A steady state; anything of form 1c itself with its whole memory; right or wrong against a real channel; friction; any row; version 1.
