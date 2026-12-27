# For the audit: RT4x, form 1c with its memory cut at 3 units instead of 1.5 (Emmeline, 26 December; first committed 22:33 UTC)
**JUDGED: word upheld, sentence upheld with limits** (Theodelind, `judge/push_bench_window3_audit.md`, on a2bf3230; branch `claude/upbeat-ptolemy-prz23u`). The judge's wording and four small corrections are entered. Read by the frozen lines of [real_time.md](real_time.md) sections 3 and 4a; the slopes beside the 5% as in condition 3 of [late_checks.md](late_checks.md). The page stands without RT6. **The reader wasn't blind:** I knew RT1, RT2, RT4 to t = 5, their audit, and RT3's dropped numbers. The slope program was written after RT4x's log was read; it decides no word.

*27 December: RT6, which keeps every birth, ended at t = 10 and agrees with neither cut run (largest <uv> off by up to 8.9% and 7.2%, line 5%). Judged (Hartwig, `judge/push_bench_whole_memory_audit.md`); what it withdraws or tightens here is entered and marked. Page: [audit_whole_memory.md](audit_whole_memory.md).*

## The answer
**Word: "lives for 20 units"**, the same as RT1's. Row guard clear, WORD line there, ended normally (2f0ea131 on `claude/push-rt45`, program bde046e6; same machine as RT4, no restart; basis checked once, at t = 11.2: "same basis throughout"; it took 11.4 hours, planned were 9). RT1 and RT4x agree within the 5% line up to t = 20. Twice the memory changes energy by at most 3.0% and largest <uv> by at most 2.8% at any time.

**The wording for RT1 and RT4x together, the judge's; it replaces my sentence:**
> "Screen-grade, one start, one box, one coarse net, step 0.02: with its memory cut at 1.5 or at 3 units, and with the bench's border and birth rule, form 1c keeps swirls alive for 20 units, from t = 10 on without a trend beyond 1% a unit, though energy still swings by 1 to 3%. The two cuts agree within about 3% in energy and largest <uv> from t = 2 to 20; memory older than 3 units is dropped in both; a run that keeps every birth, to t = 10 only, differs from them by up to 8.9% and 7.2% in largest <uv>, so neither may stand for the whole memory. The exact equations on the same waves, averaged over 128 draws with one common mean flow and no plane-average swirl, also keep them alive; form 1c's energy ends 26 to 30% higher with either cut. Half the step was tested to t = 8 and a finer border to t = 5, both with the shorter cut only. A window can make a state look steady; this is no steady state of form 1c."

*(The part on the run that keeps every birth: Hartwig's, 27 December; it replaces "and untested".)* *Since then (27 December, by the outcome table of [late_checks.md](late_checks.md)):* "a finer border to t = 5" reads "a finer border to t = 20": RT5x gave the same word, within 0.06% of RT1, with the memory cut at 1.5 only.

**Forbidden** (the judge; since RT6 "hardly matters" and "3 units is enough" are contradicted for <uv>, not only untested): "form 1c" without the cut as subject; "the memory hardly matters", "3 units is enough", "converged in the window"; that memory fades or lasts. **Also after them:** a steady state; a real channel, friction, a row; that cap or fading keeps the swirls alive; two independent confirmations.

## The lines
| Line (section 3) | RT4x | Fires? |
|---|---|---|
| Didn't count: budget 1% of the work a unit, 2% in the first; maps | at most 0.03%; all certified | no |
| Blew up | energy at most 6; lowest average -4.0e-4, at the start | no |
| Averages went negative, after t = 1 | -1.8e-8 of the largest, -8.9e-8 of their own wave's | no |
| Died | largest <uv> never under 0.403 of the wall stress from t = 1 | no |
| Came to rest, 0.5% over the last 5 units | energy moves 2.5%, <uv> 1.9% | no |
| Lives: <uv> over 10% from t = 10; both slopes within 0.01 | 0.644 to 0.666; +0.0008 and -0.0001 a unit | **yes** |

| Against RT1 | Energy | Largest <uv> |
|---|---|---|
| Whole t from 2 to 20 (the frozen line, 5%) | at most 2.5% | at most 2.7% |
| Any time, t = 2 to 5 (RT4's part) | -1.9% | -2.7% |
| Any time, t = 5 to 10 | +2.4% | -1.9% |
| Any time, t = 10 to 20 | **+3.0%** (t = 10.5), mean +1.1% | **+2.8%** (t = 11.1), mean +0.6% |
| Slopes, t = 10 to 20, a unit: RT4x; RT1 (may differ by 0.01) | +0.0008; +0.0016 | -0.0001; +0.0019 |

| Energy at t = | 1 | 2 | 4 | 6 | 10 | 15 | 20 |
|---|---|---|---|---|---|---|---|
| RT4x, 3 units | 1.61 | 2.35 | 4.37 | 3.37 | 4.31 | 4.33 | 4.36 |
| RT1, 1.5 units | 1.61 | 2.35 | 4.45 | 3.38 | 4.21 | 4.28 | 4.34 |
| Exact runs E1 to E3 | 1.84 to 1.86 | 2.82 | 3.68 to 3.83 | 3.34 to 3.41 | 3.36 to 3.44 | 3.35 to 3.47 | 3.35 to 3.44 |

*Largest <uv> can't be compared with the exact runs in size:* theirs is given over a number that they withhold on purpose. Nobody should work it out.

## What the longer window changes
- **The word: nothing. The level: about 1% more energy on average from t = 10.** At any one time the difference is up to 3.0%; half the step changed RT1 by up to 1.3% and 1.7% (to t = 8; *since RT2x: up to 2.6% in energy at t = 9.6*). So a small effect of the window can't be told from other errors of this size, and I read no trend with the window from two values.
- **The gap to the exact equations stays.** The memory between 1.5 and 3 units doesn't explain the 26 to 30% higher energy of RT1. What does isn't known.
- **With 3 units the late swings are larger** (the judge; I had underplayed it). Energy moves 2.5% over the last 5 units, against 1.4%; in the last unit it falls 0.7% where RT1 rises 0.2%. The slopes near zero average over a swing. RT1's calm end may owe something to its cut. One pair of runs can't show it, but "settling" may not be said.
- **It checks RT1 where its word is read.** The audit's finding 2 said that nothing tested t = 10 to 20. For the window that is now done, *but only for 1.5 against 3 units (Hartwig)*; step, border and births wait for the late checks.

## What it can't show
1. **That memory over 3 units is small, or fades.** Both runs drop it. Two cuts that agree can both miss the same old, slowly fading motions. RT6 keeps every birth and does differ (7.2% in <uv>), but ends at t = 10, before the stretch the word is read from, so by itself it can't free "lives" from the cut. What going on to t = 20 would take: [rt6x_plan.md](rt6x_plan.md).
2. **Anything of form 1c itself.** Section 4a asks for five things. Met: same word, and RT1 and RT4x agree. **Missed: RT4x against RT6 (7.2%, line 5%), so the cut stays in the subject for good.** **Not opened, waiting for the owner: the figures P and Q.** Without these the subject stays "form 1c with its memory cut at 3 units", **whatever RT6 says about the levels.**
3. **That the step, border or birth rule don't matter with 3 units.** None was varied at this window; one change at a time was tested, never two together.
4. **A steady state.** Energy still moves 2.5% over the last 5 units, more than in RT1 (1.4%).

## Where I would attack this
1. **The word hangs on the end time,** as in RT1: read over the ten units that end at 11 to 17, the energy slope is +0.015 to +0.055, "still growing"; only from 18 on is it inside the line. Both runs share this, so their agreement doesn't cure it.
2. **It isn't a second sample.** Same start, net, box, step; the same numbers as RT1 up to t = 1.5. ~~Agreement says that this one history hardly depends on the cut~~ *(withdrawn, Hartwig: RT6 contradicts it)*. It says nothing of another start.
3. **The largest difference lies at the head of the deciding stretch** (3.0% at t = 10.5; at most 1.7% at whole t from 13 on). It may be a shift in time; none was taken off and none is claimed.
4. **The energy budget doesn't see the memory** (finding 3 of RT1's audit), so its 0.03% says nothing for the window.
5. **RT4x went on from a saved copy of RT4's state.** Same machine and basis; its track holds RT4's to t = 5 digit for digit.

## How to check it
`run_logs/RT4x.log` and `.csv`; the numbers above: [RT4x_compare.log](run_logs/RT4x_compare.log), made by `v2_bench_channel.py RTwindows` (frozen) and `tools/v2_bench_window_slopes.py` from RT1.csv, RT4.csv, RT4x.csv and RT4x.log in one folder. Exact runs: `push/exact-control/` on `claude/push-exact-control`. No figure of the memory was opened or asked for.

**Not claimed:** friction, a profile, a real channel, any row, version 1; right or wrong.

**Added 27 December after the late checks (Leopoldina, `judge/push_bench_late_checks_audit.md`; the ruling above stays as it was written):** Near t = 10 half a step moves energy about as much as the longer cut does (at most 2.6% and 3.0%), so the size of the cut's effect on energy isn't known there. In <uv> from t = 10.5 to 12 the cut's effect is clearly the larger. RT4x itself has no half step.
