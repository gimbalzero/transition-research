# For the audit: form 1c with its memory cut at 1.5 units, in real time in a channel (Emmeline, 26 December)
**JUDGED: UPHELD WITH LIMITS** (Theodelind, `judge/push_bench_real_time_audit.md`, on 2275e259; branch `claude/upbeat-ptolemy-prz23u`). The wording below, the judge's, replaces mine. RT2 ended 18:48 UTC and holds, so by the frozen line RT1 counts.
**The reader of the runs wasn't blind.** Before reading RT1 I had read the log, csv and memory figures of RT3, a run that the row guard then turned out not to have cleared. RT3 is dropped and nothing of it is used. I had also predicted, before the runs, that RT1 lives.

## What this is, for somebody who knows nothing of it
Form 1c is a closed equation for the averages of swirls in turbulence, R, with a memory G: what swirls of an earlier time still do now. Here it is stepped in time between two walls at Re_tau 150, mean flow free, on a coarse net (8 x 8 waves, 28 modes) in a small box, from a made-up start. Question: do the swirls last? Equations: [bench.md](bench.md); program, runs, words and lines, all fixed before the runs: [real_time.md](real_time.md); what the terms mean exactly: [definitions.md](definitions.md).

## The claim, in the judge's words
*27 December: RT6, which keeps every birth, agrees with neither cut run to t = 10. Judged (Hartwig, `judge/push_bench_whole_memory_audit.md`). To be added to the wording below: "a run that keeps every birth, to t = 10 only, differs from this one by up to 8.9% in largest <uv>, so this one may not stand for the whole memory". Page: [audit_whole_memory.md](audit_whole_memory.md).*
*Later the same day RT4x (memory cut at 3 units, to t = 20) gave the same word. The judge's joint wording for both runs is in [audit_window3.md](audit_window3.md) and is the one to quote.*
> "Screen-grade, one start, one box, one coarse net: with its memory cut at 1.5 units, and with the bench's border and birth rule, form 1c keeps swirls alive for 20 units, from t = 10 on without a trend beyond 1% a unit. The exact equations on the same waves, averaged over 128 draws with one common mean flow and no plane-average swirl, also keep them alive; form 1c's energy ends about 28% higher. Half the step was tested to t = 8, twice the window and a finer border to t = 5; the later part, on which the word rests, has none of these checks. A window can make a state look steady; this is no steady state of form 1c."

Also: "with the exchange off, the same start doesn't live."

**It may not claim:**
- **Form 1c:** anything of it with its whole memory; that it is right; that it agrees with the exact equations beyond the word; that its cap or fading is what keeps swirls alive.
- **Memory:** that it fades, that 1.5 units is enough, or that the dropped part is small.
- **Walls:** anything of a real channel, friction, a profile, a row, or version 1. It shows only that this closure can be stepped between walls and doesn't lose its swirls in 20 units.
- **Steady state:** that one exists, is near, or attracts; anything after t = 20; anything from another start.

*My own sentence before the audit* left out three things: the 28% in energy, the one mean flow of the exact control, and that the stretch deciding the word lies after every check.

## Findings of the audit that change what a reader must know
1. **The levels differ.** Energy at t = 1, 2, 4, 6, 10, 20: RT1 1.61, 2.35, 4.45, 3.38, 4.21, 4.34; exact runs 1.84 to 1.86, 2.82, 3.68 to 3.83, 3.34 to 3.41, 3.36 to 3.44, 3.35 to 3.44. At t = 20 RT1 is 26 to 30% higher; the exact runs' sampling error is about 2%.
2. **The deciding stretch, t = 10 to 20, is unchecked:** RT2 ends at 8, RT4 and RT5 at 5. Between RT2 and RT1 the difference drifts by 0.3 to 0.6% a unit from t = 5 to 8. The word also hangs on the end time: read over ten units ending at 11 to 17 a slope would be outside the line, from 18 on inside. Plan for the missing checks: [late_checks.md](late_checks.md).
3. **The energy budget can't stand in for them.** The exchange gives no net energy whatever the memory is, so the budget sees neither cap, border, window, births nor fading.
4. **One mean flow** for the 128 exact draws, no plane-average swirl.
5. **Not quite form 1c as written:** births enter as the projector, and motions below 1e-6 have no memory.
6. RT4 differs from RT1 only from t = 1.5, so it tests the window for 3.5 units; RT4 at any time from 2: energy 1.9%, <uv> **2.7%** (whole times: 1.8%, 2.2%).
7. Nothing shows that the cap or the fading is what keeps RT1 alive. "Died" by t = 20 is nearly out of reach, so not being called dead is no evidence.

The judge's own one-step program agrees with the bench to rounding on three small states.

## The runs
| Run | Differs from RT1 by | Word | Against RT1 (line 5%) | Log |
|---|---|---|---|---|
| RT1 | - (step 0.02, window 1.5, border 1e-6, to t = 20) | "lives for 20 units" | - | `run_logs/RT1.*` |
| RT2 | step 0.01, to t = 8 | "ran to its end" | at every whole t from 1: at most 1.3% energy, 1.7% <uv>; at any time from 1 on at most 1.7% | `run_logs/RT2.*`, [comparison](run_logs/RTcompare.log) |
| RT4 | window 3, to t = 5 | "ran to its end" | whole t from 2: at most 1.8% energy, 2.2% <uv>; any time 1.9%, 2.7% | `run_logs/RT4.*` |
| RT5 | border 1e-8, to t = 5 | "ran to its end" | from t = 1: at most 0.05% | `run_logs/RT5.*` |
| Cdead | exchange off | "no answer" at 20; "died" at 22.08 | control: must not live | [cdead_reading.md](cdead_reading.md) |
| C-exact | the exact equations on the same waves, 128 draws | "lives for 20 units" | control by Cressida | `push/exact-control/` on `claude/push-exact-control` |
| Births | rule for births, small cases only | the bench's small negative averages come from its rule | no word hangs on it | [births.md](births.md) |

How each line of the table of words was read for RT1: [rt1_reading.md](rt1_reading.md).

## Is RT1's step safe from the fault that spoiled part (a) of the later search?
There, step 0.04 let strongly stirred flows run away ([factor_search_plan.md](factor_search_plan.md), end). **RT1's step is 0.02, its flow isn't stirred, and what speaks for it is this:** the energy budget is missed by at most 0.03% of the work in any unit, where the case that ran away at 0.04 missed it by 0.2% at step 0.02; all numbers finite over 1000 steps; every cap certified. **That excludes running away, not a quieter error of the step; and the budget is blind to the memory (finding 3). RT2 at half the step is the test for that: 1.7% at most, up to t = 8.** After t = 8 nothing tests the step but the budget.

## Where I would attack this
1. **The start** carries 1.48 times the stress a steady mean flow can hold. The first units are its settling, and may decide what comes after.
2. **The window.** Memory older than 1.5 units is dropped. RT4 tests 3 units only to t = 5. RT6 (nothing dropped) and RT4x (window 3, to 20) are separate and get their own audit. The figures on what the cut drops are closed and wait for the owner.
3. **Birth rule and border** are rules of the arithmetic, not of the equation. RT5 and RT5x test the border to t = 20; births whole were tested on small cases only, not at Re_tau 150.
4. **One net, one box, one start.** Nothing was refined.
5. **The same page behind two programs.** Anatole's second program agrees on four cases, but takes its definitions from mine; the big case only to t = 1.
6. **"Lives" has soft lines:** 10% of the wall stress and slopes of 0.01 a unit, fixed before the runs. Over the last 5 units energy still moved 1.4% and <uv> 1.8%.
7. ~~Step and window errors are of one size (1.7% and 2.2%), and small against the line of 5%~~ *(withdrawn, Hartwig, 27 December: against a run that keeps every birth the cut makes up to 8.9%)*. The step's 1.7% isn't small against the 1.4% to 1.8% by which RT1 still moves at its end.
8. **Lost machine time isn't in it:** RT1, RT2, RT4 and RT5 each ran in one go; no saved state was loaded, so the danger with signs of the basis doesn't touch them.

## How to check it
`python tools/v2_bench_channel.py RTcompare FOLDER` with the four csv files in one folder; `real_word` in the same file gives the words from a track; RTcheck (15 s) must end with 19.05937850. Frozen programs: c2c689e7 (RT1's checkout 9cfa4c5 has the same). The csv files hold time, energy, largest <uv> and lowest averages; no bulk velocity, by the printing rule.

## Not claimed
A steady state; anything of form 1c itself with its whole memory; right or wrong against a real channel; friction; any row; version 1.
