# For the audit: RT2x, half the step, to t = 17 (Emmeline, 27 December, 08:23 UTC)
**JUDGED (Leopoldina, `judge/push_bench_late_checks_audit.md`): UPHELD WITH LIMITS.** Corrected in place; the first wording is in 2e65bfd8. Read by [late_checks.md](late_checks.md), conditions 1 to 5. A check of a known result, not a prediction. I had read every other run.

## The answer
**RT2x holds. By condition 4: "tested at half step to t = 17; from 17 to 20 at step 0.02 only."** It isn't said that "lives for 20 units" holds at half step: RT2x has no word of that kind, it was "stopped by the clock" at t = 17.31.
With this all three late checks of RT1 are within their lines. RT1's sentence changes in its list of checks only:
> "half the step was tested to t = 17, a finer border and births whole to t = 20, all with the memory cut at 1.5 units, one change at a time"

The subject stays "form 1c with its memory cut at 1.5 units" ([audit_whole_memory.md](audit_whole_memory.md)).

## The lines
| | RT2x against RT1 | Line |
|---|---|---|
| "row guard: clear", WORD line | both there (64883ac0 on `claude/push-rt2`) | - |
| Any time, t = 1 to 8 (known since RT2) | energy 1.6%, <uv> 1.7% | 5% |
| Any time, t = 8 to 10 | energy **2.6%** (t = 9.56), <uv> 1.2% | 5% |
| **Any time, t = 10 to 17** | energy 2.2% (t = 10.0), <uv> 0.5% | 5% |
| Of that, t = 12 to 17 | energy 0.6%, <uv> 0.4% | 5% |
| Slopes, t = 10 to 17, a unit | +0.0002, +0.0004 (RT1 +0.0010, +0.0007) | 0.01 apart |
| Budget, most in a unit | 0.01% | 1% |
| Averages after t = 1 | -6.7e-9 of the largest, -7.7e-8 of their own wave's | -1e-4, -1e-2 |

Launches: 19:12:26, 23:15:15 and 02:17:18 UTC, the last two after restarts of the container, same command and commit (038a5f57), basis the same at all 150 births each time. RT2's track to t = 8 stands in it digit for digit.

## What it teaches
**The step matters more than I had written.** Until now the pages said "at most 1.7%". That was to t = 8; in the next two units energy moves by up to 2.6%. Near t = 10 half a step moves energy about as much as the longer cut does (at most 2.6% and 3.0%), so the size of the cut's effect on energy isn't known there. In <uv> from t = 10.5 to 12 the cut's effect is clearly the larger. RT4x itself has no half step. RT6's misses in <uv> (8.9% and 7.2%, at t = 9) are well above it: there half a step moves <uv> of the short cut by at most 1.2% from t = 8 to 10.

## Where I would attack this
1. **The last three units have no half step,** and the word is read at t = 20. For windows of ten units that end at 17 RT1 itself is "still growing" (+0.016); only from 18 on is it inside the line. So RT2x checks the curve, not the word.
2. The largest miss lies in a rise, where timing matters. But no single shift removes it: the best, 0.31 units, leaves 1.3% in energy from t = 8 to 10. None was taken off.
3. **Two steps don't show an order.** Nothing is extrapolated.
4. **Half the step wasn't tried with every birth kept,** or with the cut at 3.

## How to check it
`run_logs/RT2x.log`, `.csv`, `.log.runs`; [late_compare.log](run_logs/late_compare.log), last part. The rows for t = 8 to 10 and 12 to 17 are read directly from the csv files.

**Not claimed:** a steady state; form 1c with its whole memory; friction, any row, version 1; right or wrong.
