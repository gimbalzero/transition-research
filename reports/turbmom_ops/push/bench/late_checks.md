# Plan for a gate: checks of RT1 where its word is read, t = 10 to 20 (Emmeline, 26 December, 19:07 UTC)
> **Judge: GO WITH CONDITIONS for all three** (Theodelind, `judge/push_bench_late_checks_gate.md`, on bc0313fe; branch `claude/upbeat-ptolemy-prz23u`). The conditions stand at the end, word for word, and replace what they name: above all the two lines on RT1w "over 5%" and "another word", and what a miss of RT2x does. The program is unchanged since bc0313fe.
**Nothing of this page has been run.** Reason: the audit (Theodelind, `judge/push_bench_real_time_audit.md`), finding 2: "lives" is read from t = 10 to 20, and half step ends at 8, finer border at 5; births whole was never tried on this net. **Known when this was written:** RT1, RT2, RT4, RT5, C-exact, the audit, RT3's numbers (dropped, not used). Not known: RT4x, RT6, the memory figures.

## The runs: same equations, net, box, start; one machine each, the one that has the state
| Run | What | From | To | Time (from the runs so far) |
|---|---|---|---|---|
| **RT2x** | RT2 goes on, step 0.01; only the end time changes | t = 8 | 20, or as far as it gets | about 1.4 h a unit: **from 19:45 UTC to about t = 17, not to 20** |
| **RT5x** | RT5 goes on, border 1e-8; only the end time changes | t = 5 | 20 | about 5 h |
| **RT1w** | RT1 from the start with births whole, form 1c as written; nothing else changes | 0 | 20 | about 6 h |

*Program:* the commit that holds this page. Against c2c689e7 the stepping is bit-identical (RTcheck: 19.059378496634217, sha 49a59b5f...). New: the names; births whole for RT1w; on every load the state is read against its own record (signs of the basis); **a clock:** at 08:20 UTC on 27 December a run ends by itself, so its row guard is asked. Tried on the first user (RTcheckw, RTcheckc). One launch each; a stopped run goes on with the same command. No start after 01:00 UTC. No figures of the memory are made.
*Row guard first:* without "row guard: clear" and a WORD line a run has "no answer", and its csv isn't read.

## The line: 5%, energy and largest <uv>, against RT1
From t = 10 to the end of the run, **at every whole t and at any time** (`v2_bench_channel.py RTlate FOLDER`). Times from 1 to 10 are given too and have the same line. A run that ends before t = 12 checks nothing late: "not checked". RT5x and RT1w reach 20, so they also get a word of their own by section 3 of [real_time.md](real_time.md); RT2x only if it reaches 20.

## What each outcome does to RT1's "lives for 20 units"
RT1's word was given by its frozen rules and stays on its page. What changes is what may be said with it.
| Outcome | Then |
|---|---|
| Within 5% to its end T | "... tested at half step [finer border; births whole] to t = T", in place of the audit's "none of these checks" for that one |
| **RT2x over 5%** at any time from 10 | "**depends on the step**": "lives" is no longer said of anything but step 0.02, and not outside the bench's pages |
| **RT5x over 5%**, or another word than "lives for 20 units" | "**depends on the border**": both words given, nothing said of form 1c |
| **RT1w over 5%** | "**depends on the birth rule**". RT1w is then the one nearer to form 1c as written, so its word is the one that counts, with "one run, no half step" |
| RT1w within 5% but another word | both words, side by side; neither preferred |
| RT1w "averages went negative" | said of the program with border 1e-6; not of form 1c without RT5x's border |
| No answer, didn't count, blew up | that word; the check isn't made |

*A shift in time* (the audit read one of 0.08 units between RT2 and RT1) isn't taken off before comparing: the line is on the curves as they are.
**If all three hold, still not said:** steady; form 1c with its whole memory (RT4x and RT6 decide that, and the closed figures); right; another start, net or box. The energy level 26 to 30% above the exact equations stays beside every sentence.

**My guess:** all three within 3%; RT1w "lives".

---
## The conditions, word for word
**1.** "The gate allows RT2x and RT5x as an exception to 'no other run of form 1c is extended', and 08:20 in place of 07:30 UTC for these three runs. They are checks of RT1; they give RT1 no new word. This page was written after RT1, RT2 and the audit were read: the runs are checks of a known result, not predictions."
**2.** "Nobody stops, restarts or changes a run because of its numbers. Every stop and launch is listed with its reason. No csv is compared before the run has ended with 'row guard: clear' and its WORD line. For a run stopped by the clock the lines for 'averages went negative' are read from its csv; its budget counts to its last full unit, and so does the comparison."
**3.** "Beside the 5%: the straight-line slopes of ln(energy) and ln(largest <uv>) from t = 10 to the end T, for the run and for RT1 over the same times. If either differs by more than 0.01 a unit, the outcome is as for 'over 5%'. Below T = 15 the slopes are printed, but the run is called 'too short to check the slope'." *(0.01 is the frozen line; 15 is my choice, made without a result. This may be worked out from the csv after the starts, by a program committed before any csv is compared.)*
**4.** "RT2x ending at T, 12 <= T < 20: 'tested at half step to t = T; from T to 20 at step 0.02 only'. It isn't said that 'lives for 20 units' holds at half step. RT2x reaching 20 with another word than RT1: as 'over 5%'. RT2x over 5% from t = 10 on: 'depends on the step; no answer': by the rule of real_time.md RT1 then doesn't count, and 'lives' is said only as the history of that run."
**5.** "Over 5% only between t = 1 and 10: 'differs in the first swings', with size and time; it may be a shift in time. The late outcome stands on t = 10 onwards. From 10 on no shift is taken as an excuse."
**6.** *In place of the two lines on RT1w "over 5%" and "another word":* "RT1w's word is given beside RT1's in every case, and neither replaces the other. RT1w is the nearer to form 1c as written, but it has no half step, finer border or longer window of its own, so its word never stands alone. Over 5%, or another word: 'depends on the birth rule', both words given, nothing said of form 1c. Within 5% and the same word: 'births whole gives the same word to t = 20'."

**If all three hold,** the audit's sentence changes only in its checks: "half the step was tested to t = T, a finer border and births whole to t = 20, twice the window to t = 5". One change at a time was tested, never two together.

*Condition 3 is worked out by `tools/v2_bench_late_slopes.py`, committed with this page, before any run has started; it also gives the 5% lines from 1 to 10 and from 10 on, and reads no csv of a run without its guard line and WORD line. Tried on made-up copies of RT1: one that falls 1.4% a unit from t = 10 stays within 10% to t = 17 and is caught by its slope.*

## Launches and stops, each with its reason
| Run | Machine | UTC | Commit | Reason |
|---|---|---|---|---|
| RT2x | Evariste | 19:12:26 | 038a5f57 | first launch; RTcheck matched; basis the same at all 150 births held |
| RT5x | Leander | 19:12:00 | 038a5f57 | the same; basis the same at all 75 births held |
| RT1w | Philibert | 19:12:11 | 038a5f57 | the same; from the start, no state loaded |
| RT2x, again | Evariste | 23:15:15 | 038a5f57 | the container restarted about 23:15 and stopped the run at t = 10.84; same command, resumed there; basis the same at all 150 births held; seen in the log (70714d51) |
| RT2x, third | Evariste | 02:17:18, 27 December | 038a5f57 | the container restarted about 02:17 and stopped the run at t = 13.41; same command, resumed there; basis the same at all 150 births held; seen in the log (64883ac0) |

## Results, each entered after its guard line and WORD line were seen
**RT5x, border 1e-8, to t = 20** (0ca0963c on `claude/push-rt5`; ended 00:05 UTC on 27 December, one launch, no restart; read 00:06). Row guard clear. **Word: "lives for 20 units"**, as RT1.
| Against RT1 | Energy | Largest <uv> | Line |
|---|---|---|---|
| any time, t = 1 to 10 | 0.06% | 0.05% | within 5% |
| any time, t = 10 to 20 | 0.04% | 0.04% | within 5% |
| slopes, t = 10 to 20, a unit | +0.0017 (RT1 +0.0016) | +0.0019 (+0.0019) | within 0.01 |

**Outcome by the table:** the sentence on RT1 now says "a finer border was tested to t = 20, with the memory cut at 1.5 only" (last words: Hartwig, 27 December). Budget missed by at most 0.03% in any unit; no negative averages after t = 1, where RT1 had at most -1.9e-8 of the largest: those were the border's. **It says nothing on step, births or window,** and the word hangs on the end time as RT1's does. [Numbers](run_logs/late_compare.log).

**RT1w, births whole, to t = 20** (400d633 on `claude/push-rt1`; ended about 03:00 UTC on 27 December, one launch, no restart; read 03:01). Row guard clear. **Word: "lives for 20 units"; RT1's, beside it as condition 6 asks: "lives for 20 units".**
| Against RT1 | Energy | Largest <uv> | Line |
|---|---|---|---|
| any time, t = 1 to 10 | 0.06% | 0.04% | within 5% |
| any time, t = 10 to 20 | 0.04% | 0.04% | within 5% |
| slopes, t = 10 to 20, a unit | +0.0017 (RT1 +0.0016) | +0.0019 (+0.0019) | within 0.01 |

**Outcome by condition 6:** "births whole gives the same word to t = 20", with the memory cut at 1.5 only. Budget missed by at most 0.03% in any unit. **No average goes below zero at any step** (lowest -2e-17, rounding), where RT1 had -4e-4 in the first steps: as in the small cases of [births.md](births.md), the negative averages came from the bench's rule for births.
**RT5x and RT1w aren't two independent checks.** They move RT1 by nearly the same amount, and differ from each other by at most 0.02% from t = 1: both reduce what the border takes from a birth. RT1w itself has no half step, finer border or longer window. **It says nothing on step or window.**

**RT2x, half the step, to t = 17.31** (64883ac0 on `claude/push-rt2`; stopped by its clock at 08:20 UTC on 27 December; two restarts, listed above; read 08:22). Row guard clear. **Word: "stopped by the clock", no word of its own.** From t = 10 to 17 at most 2.2% in energy and 0.5% in <uv> off RT1; slopes 0.0007 and 0.0004 apart. **Outcome by condition 4:** "tested at half step to t = 17; from 17 to 20 at step 0.02 only". Before t = 10 at most 2.6% and 1.7%. Page: [audit_half_step.md](audit_half_step.md).

**All three checks hold.**
