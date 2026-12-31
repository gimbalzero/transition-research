JUDGE REPORT  mode=AUDIT  item=push/bench/audit_real_time.md (RT1, RT2, RT4, RT5, Cdead, births)  commit=2275e259  (Theodelind, 2026-12-26)

**VERDICT ON THE CLAIM: UPHELD WITH LIMITS.** The runs are the frozen ones and every word follows from the committed files. The sentence as worded leaves out three things a reader needs: RT1 levels off about 28% above the exact equations in energy; the exact control shares one mean flow; and the ten units that decide "lives" lie wholly after every check of step, border and window has ended. Use the wording at the end.

| Run | Word | Ruling |
|---|---|---|
| RT1 | "lives for 20 units" | UPHELD WITH LIMITS |
| RT2 | "ran to its end"; within 5% to t = 8 | UPHELD |
| RT4 | "ran to its end"; within 5%, t = 2 to 5 | UPHELD; the 2.2% holds at whole times only |
| RT5 | "ran to its end"; within 5%, t = 1 to 5 | UPHELD |
| Cdead | "no answer" at 20, "died" at 22.08 | UPHELD |
| Births | in the small cases the negative averages come from the bench's birth rule | UPHELD, for those cases only |

## 1. Frozen: yes
- Words, lines and program stand in c2c689e7 (08:04:16 UTC). Launches: RT2 08:11:14, RT4 08:11:20, RT1 08:11:34, RT5 10:06:32. The program files are the same in 7ce8d209, c2c689e7 and 9cfa4c5. Section 3 of real_time.md hasn't changed since.
- One launch each, none resumed; logs and csv files equal those on the runs' branches. Later additions (extension, window, guard rule, subject) only narrow what may be said.
- **RT3.** Every line and word is over four hours older than its reading (12:32), so it can't have shaped them. The rule that dropped it (12:33) came after the reading, but no word needs RT3. What is lost: the only second start. Nothing may be said about other starts. When things were read is the author's statement; the commits agree with it but can't prove it.

## 2. Words rebuilt from the csv files
RT1, t = 10 to 20: slope of ln energy +0.0016, of ln largest <uv> +0.0019 (line 0.01). Largest <uv> 0.640 to 0.657. Last 5 units: energy moves 1.4%, <uv> 1.8%, so not "came to rest". Reading that band as plus or minus 0.5% changes nothing. After t = 1 the lowest average is -1.9e-8 of the largest.
- **Other readings.** At t = 20 I found none that gives another word. But the word hangs on the end time: the same lines on ten-unit windows ending at 11 to 17 give a slope outside 0.01 each time; from 18 on it is inside. Twenty was frozen, so the word stands. It is a word about t = 10 to 20, not a property of the whole run.
- RT2 against RT1, any time from 1: energy 1.6%, <uv> 1.7%. RT5: 0.05%. RT4, any time from 2: energy 1.9%, <uv> **2.7%** at t = 4.34.

## Findings
1. **[limits] The levels differ.** Same start; energy in RT1 against the three exact runs:

   | t | 1 | 2 | 4 | 6 | 10 | 20 |
   |---|---|---|---|---|---|---|
   | RT1 | 1.61 | 2.35 | 4.45 | 3.38 | 4.21 | 4.34 |
   | exact | 1.84 to 1.86 | 2.82 | 3.68 to 3.83 | 3.34 to 3.41 | 3.36 to 3.44 | 3.35 to 3.44 |

   At t = 20 RT1 is 26 to 30% higher; the exact runs' sampling error is about 2%. "As they do" is true of the word only. The page doesn't give the gap.
2. **[limits] The deciding stretch is unchecked.** The word is read from t = 10 to 20. RT2 ends at 8, RT4 and RT5 at 5. From t = 5 to 8 RT2's energy moves against RT1's from -1.1% to +1.0%, about 0.6% a unit (0.3% from 6 to 8), and is still rising at the end. That is more than RT1's own late slope. Most of it looks like a shift in time of 0.08 units (0.25% is left then), harmless in a flow at rest. That is a reading, not a test.
3. **[limits] The energy budget can't stand in for those checks.** The exchange gives no net energy whatever the memory is. In my own program, halving the memory or dropping half its ages changed the exchange by 21 to 78%, and its net energy stayed at 1e-16. So the budget sees neither cap, border, window, births nor fading. The cap therefore makes no energy, but a wrong transfer that keeps swirls up would pass. The page's "after t = 8 nothing tests the step but the budget" is right, and the budget tests little.
4. **[limits] One mean flow.** The control's own audit asks for "without plane-average swirl, one mean flow for 128 draws" beside its result. The claim drops it. The comparison is otherwise fair: a closure of averages also has one mean flow, and 128 draws stand in for its average.
5. **[limits] Not quite "form 1c".** As written, form 1c takes births whole; the runs use the projector, and motions below 1e-6 have no memory. The effect looks small: RT5's border, a hundred times lower, moves energy by 0.05% to t = 5, and the second program, births whole, agrees at Re_tau 150 to t = 1. After t = 5 it is untested. The subject must name the bench's border and birth rule.
6. **[limits] RT4 tests little.** It equals RT1 until t = 1.5, so it tests the cut for 3.5 units, in the swings. The frozen window wording asks for "the figure that missed"; the claim should say that RT6 and RT4x aren't in.
7. **[limits] Nothing shows what keeps RT1 alive.** There is no real-time run without cap or fading. "Lives" credits the exchange (Cdead), not form 1c's memory rule.
8. [minor] rt1_reading.md: "never under 0.41" is wrong; the lowest is 0.403, at about t = 1.2. No word changes.
9. [minor] The table gives RT2 "at any time" but RT4 at whole times, unmarked; the draft book_entry.md repeats 2.2% and drops "on average". searches.md still calls the real-time runs "waiting for a judge".

## 3. Slow trends
Energy has a hump of 4.31 at t = 12, a dip of 4.27 at 14, then rises to 4.34; in the last unit it grows 0.17% and <uv> 0.24%. No sign of dying. Carried on in a straight line that is 3 to 5% more at t = 40, but a line isn't evidence: the mean flow's slowest viscous time is about 60 units, three times the run, and the bulk velocity isn't shown. No sign of error building up in the budget (at most 3e-6 of the work a unit late in the run), within finding 3.

## 4. Births
With births whole no step went negative in four small unstirred runs to t = 2; with the projector 173 of 600 did. An earlier judge replayed one. That is a sufficient cause there. It isn't shown for RT1, though it fits: after t = 1 RT1 is below zero (by at most 2e-8) at every step, RT5 never. No word hangs on it.

## 5. Power of the controls
- **"Lives" can fail.** Cdead fails it clearly: <uv> under 10% before t = 3, slopes -0.099 and -0.18.
- **"Died" by t = 20 is nearly out of reach.** Even with no exchange it comes at 22.08. So RT1 not being called "died" is no evidence; the evidence is the level and slope of <uv>.
- A decay slower than 1% a unit would also be called "lives".

## 6. My own check
My own one-step program: all waves with both signs, no mirror blocks, plain sums over trios, my own basis, pressure kernel and stepping. Two first-user states (Re_tau 20, energy 60; window not full, and full) and case D (Re_tau 60, energy 1). Row guard clear.
| Against the bench | Largest difference |
|---|---|
| Linear operator; exchange; fading at all ages | 1.5e-13; 1e-14; 2e-14 |
| One full step: averages; their change; mean flow; memory | 8e-15; 1e-13; 4e-15; 3e-13 |
| Energy budget of the step | same to three digits |
| Cap, 730 maps on my own conditions for the least change | met to 1e-13; survivors over R by at most 2e-10 |
| Survivors by a solver of my own, 18 maps | 6e-5 (mine not fully converged) |

I took the bench's cap maps and tested them; I didn't replace that solver throughout. The stirred first user, stepped to t = 3, gives energy 17.09, 17.15, 17.17 at steps 0.04, 0.02, 0.01. **So the program solves the equations on its pages.** It says nothing on those equations, or on the big net.

## WHAT THE RESULT MAY CLAIM (widest safe wording)
> "Screen-grade, one start, one box, one coarse net: with its memory cut at 1.5 units, and with the bench's border and birth rule, form 1c keeps swirls alive for 20 units, from t = 10 on without a trend beyond 1% a unit. The exact equations on the same waves, averaged over 128 draws with one common mean flow and no plane-average swirl, also keep them alive; form 1c's energy ends about 28% higher. Half the step was tested to t = 8, twice the window and a finer border to t = 5; the later part, on which the word rests, has none of these checks. A window can make a state look steady; this is no steady state of form 1c."

Also: "with the exchange off, the same start doesn't live."

## WHAT IT MAY NOT CLAIM
- **Form 1c:** anything of it with its whole memory; that it is right; that it agrees with the exact equations beyond the word; that its cap or fading is what keeps swirls alive.
- **Memory:** that it fades, that 1.5 units is enough, or that the dropped part is small.
- **Walls:** anything of a real channel, friction, a profile, a row, or version 1. It shows only that this closure can be stepped between walls and doesn't lose its swirls in 20 units.
- **Steady state:** that one exists, is near, or attracts; anything after t = 20; anything from another start.

## Before "screen-grade" could go
Half step, longer window, finer border and births whole, each through the stretch the word is read from; the run with nothing dropped, read and judged; a second start; a finer net in waves and in modes, and a larger box; a second program into the late stretch; a run well past the mean flow's viscous time, with its rate of change shown; the 28% explained or stated; the runs replayed.

## NOT CHECKED
No production run was replayed (hours each), nor verify_logs.py. Bulk velocity and row guard answers: taken from the logs. That every cap in the runs was certified: from the word, no count is printed. RT4x and RT6 are pushed or running; I opened neither. Births: not replayed by me. Closed files and everything of RT3: not opened. The exact control: its audit, report and reduced tracks only. My scripts are in w/ beside this report. No control refused anything; nothing outside this folder was changed.
