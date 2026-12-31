JUDGE REPORT  mode=GATE  item=push/bench/late_checks.md and tools/v2_bench_channel.py  commit=bc0313fe  (Theodelind, 2026-12-26)

**VERDICT: RT2x GO WITH CONDITIONS. RT5x GO WITH CONDITIONS. RT1w GO WITH CONDITIONS.** The runs' program needn't change. All three may start as soon as conditions 1 to 6 stand committed on the page; I needn't see it again.

## Program: right
- **Stepping unchanged.** Between c2c689e7 and bc0313fe only the births option, the memory figures and a skipped fading for ages that don't exist yet touch it. My replay: RTcheck gives 19.059378496634217, sha 49a59b5f, as on the page.
- **Births whole** is the option of births.md, the 1 of equation.md (4), as in ruling 10 of push_direct_search_gate.md. It is chosen by the run's name, so a resume keeps it. RTcheckw: 19.0558, nothing negative.
- **Clock.** 08:20 UTC is a fixed time; it reads nothing of the flow. The guard is asked and "stopped by the clock" is printed. The same command again takes no further step.
- **Load check** only refuses. "Only the end time changes" is true in the table of runs. RT2x without RT2's state stops by itself.
- **Gap:** a run stopped by the clock isn't tested for "averages went negative", nor its last part unit for the budget.

## Findings
1. [decides, wording] **real_time.md forbids this:** "no other run of form 1c is extended", and 07:30 UTC as the end. The page doesn't say so.
2. [decides, wording] **5% alone doesn't check "lives",** which is a line on slopes. A run falling 1.4% a unit from t = 10 can stay within 5% of RT1 to t = 17. RT2x gets no word before 20, so its slope must be read.
3. [decides, wording] **RT1w's word "counts" only if it differs,** and as "one run, no half step". That is a choice by outcome. By the frozen rule a word without its half step doesn't count.
4. [decides, wording] No outcome for: over 5% only before t = 10; RT2x at 20 with another word; an end between 12 and 20.
5. [limits] A miss of RT2x is treated more mildly than in the frozen page, where RT1 "didn't count".
6. [limits] **Shift in time: handled honestly.** From 10 to 20 RT1 moves by 3.3% in all, so a shift alone can't break 5% there. Before 10 it can: RT1 moves by up to 53% a unit.
7. [limits] **Written after RT1, RT2 and the audit.** The 5% is the old line, but RT2 and RT5 were known to lie well within it, and the guess of 3% isn't blind. These are checks of a known result, not predictions. They can weaken RT1's word; they can't make it a blind one.

## Conditions, exact text
**1.** "The gate allows RT2x and RT5x as an exception to 'no other run of form 1c is extended', and 08:20 in place of 07:30 UTC for these three runs. They are checks of RT1; they give RT1 no new word. This page was written after RT1, RT2 and the audit were read: the runs are checks of a known result, not predictions."
**2.** "Nobody stops, restarts or changes a run because of its numbers. Every stop and launch is listed with its reason. No csv is compared before the run has ended with 'row guard: clear' and its WORD line. For a run stopped by the clock the lines for 'averages went negative' are read from its csv; its budget counts to its last full unit, and so does the comparison."
**3.** "Beside the 5%: the straight-line slopes of ln(energy) and ln(largest <uv>) from t = 10 to the end T, for the run and for RT1 over the same times. If either differs by more than 0.01 a unit, the outcome is as for 'over 5%'. Below T = 15 the slopes are printed, but the run is called 'too short to check the slope'." *(0.01 is the frozen line; 15 is my choice, made without a result. This may be worked out from the csv after the starts, by a program committed before any csv is compared.)*
**4.** "RT2x ending at T, 12 <= T < 20: 'tested at half step to t = T; from T to 20 at step 0.02 only'. It isn't said that 'lives for 20 units' holds at half step. RT2x reaching 20 with another word than RT1: as 'over 5%'. RT2x over 5% from t = 10 on: 'depends on the step; no answer': by the rule of real_time.md RT1 then doesn't count, and 'lives' is said only as the history of that run."
**5.** "Over 5% only between t = 1 and 10: 'differs in the first swings', with size and time; it may be a shift in time. The late outcome stands on t = 10 onwards. From 10 on no shift is taken as an excuse."
**6.** *In place of the two lines on RT1w "over 5%" and "another word":* "RT1w's word is given beside RT1's in every case, and neither replaces the other. RT1w is the nearer to form 1c as written, but it has no half step, finer border or longer window of its own, so its word never stands alone. Over 5%, or another word: 'depends on the birth rule', both words given, nothing said of form 1c. Within 5% and the same word: 'births whole gives the same word to t = 20'."

**If all three hold,** the audit's sentence changes only in its checks: "half the step was tested to t = T, a finer border and births whole to t = 20, twice the window to t = 5". One change at a time was tested, never two together.

**Ran:** RTcheck, RTcheckw and RTcheckc (twice), all at Re_tau 20 behind the row guard; RT2x without a state; arithmetic on RT1.csv. **Not checked:** loading RT2's or RT5's real state; run times; the launcher on the three machines. Nothing at Re_tau 150 was run and nothing closed was opened.
