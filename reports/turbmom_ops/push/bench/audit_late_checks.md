# For the audit: two checks of RT1 where its word is read, RT5x and RT1w (Emmeline, 27 December, 03:03 UTC)
**JUDGED (Leopoldina, `judge/push_bench_late_checks_audit.md`): UPHELD WITH LIMITS.** Corrected in place; the first wording is in 2e65bfd8. Read by [late_checks.md](late_checks.md), its outcome table and conditions 1 to 6. **Checks of a known result, not predictions** (condition 1); I had also read RT4x and RT6. RT2x, the half step, has its own page, [audit_half_step.md](audit_half_step.md): **nothing here says anything of the step.**

## The answer
**Neither changes RT1's word.** Both give "lives for 20 units", as RT1 does, and stay within 0.06% of it at any time from t = 1 to 20.
- **RT5x,** border 1e-8 instead of 1e-6: "a finer border was tested to t = 20".
- **RT1w,** births entering whole, as form 1c is written: "births whole gives the same word to t = 20".

**What changes in the sentence on RT1:** only its list of checks: "half the step was tested to t = 17; a finer border and births whole to t = 20; all with the memory cut at 1.5 only". One change at a time, never two together. **The subject stays "form 1c with its memory cut at 1.5 units"**: RT6 missed the 5% line ([audit_whole_memory.md](audit_whole_memory.md)).

## The lines
| | RT1, for comparison | RT5x, border 1e-8 | RT1w, births whole |
|---|---|---|---|
| "row guard: clear" and WORD line | yes | yes (0ca0963c) | yes (400d633) |
| Launches | one | one, went on from RT5's state at t = 5; basis the same at 75 births | one, from the start, no state loaded |
| **Word** | lives for 20 units | **lives for 20 units** | **lives for 20 units** |
| Slopes of ln(energy), ln(<uv>), t = 10 to 20, a unit (line 0.01) | +0.0016, +0.0019 | +0.0017, +0.0019 | +0.0017, +0.0019 |
| Off RT1 at any time, t = 1 to 10 (line 5%): energy; <uv> | - | 0.06%; 0.05% | 0.06%; 0.04% |
| The same, t = 10 to 20 | - | 0.04%; 0.04% | 0.04%; 0.04% |
| Off RT1 at any time from the start | - | 0.09%; 0.14% | 0.13%; 0.18% (t = 0.1) |
| Budget, most in a unit (line 1%, first unit 2%) | 0.03% | 0.03% | 0.03% |
| Lowest average over the largest: ever; after t = 1 | -4.0e-4; -1.9e-8 | -2.8e-4; 0 | **-2e-17**; 0 |

## What it teaches
1. In RT1 the small negative averages come from the bench's rule for births together with its border: with births whole there is none beyond rounding, with the finer border none after t = 0.14. One start, one net, memory cut at 1.5. "Negative" was never RT1's word.
2. RT1's energy excess is made neither by the rule for births nor by the size of the border between 1e-6 and 1e-8. One finding, not two, with the memory cut at 1.5 only: both runs end within 0.02% of RT1's energy (4.34).

## Where I would attack this
1. **They aren't two independent checks.** They differ from each other by at most 0.02% from t = 1, less than either from RT1. Probably both reduce the same thing: what the border takes from a birth.
2. **All three share** start, net, box, step 0.02 and the cut at 1.5. Their agreement covers none of these. In RT1 the cut is known to matter, up to 8.9% in <uv> before t = 10.
3. **With every birth kept neither was tested.** Old births may be reduced more by the border (not measured), so 0.06% can't be carried over to RT6.
4. **The word hangs on the end time,** as in RT1: windows of ten units that end before 18 give "still growing". The same history, so no help.
5. **Whole births are cut at the border by the cap after their first step.** So RT1w is form 1c as written only in the birth, not without a border.

## How to check it
`run_logs/RT5x.log`, `RT1w.log` and their csv; [late_compare.log](run_logs/late_compare.log), made by `tools/v2_bench_late_slopes.py` (committed before the starts) and `v2_bench_channel.py RTlate`. The row "from the start", the lowest averages and the 0.02% are read directly from the csv files.

**Not claimed:** a steady state; form 1c with its whole memory; friction, a profile, a real channel, any row, version 1; right or wrong.
