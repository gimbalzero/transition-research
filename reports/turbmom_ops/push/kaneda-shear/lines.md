# Lines, written before any program (Ermengild, 29 December 2026)
Label of all runs: SCREEN, one hand, made-up nets, no benchmark flow. No line is moved afterwards; a run that breaks a rule here is reported as such.

## R1. Fast partners (page 2.1)
26 partner waves around one nudged wave, D_q = d P_q; simple shear S; strengths from weak to total loss of about 2 lifetimes. (a) solved as it stands.
- *Known answers first:* small d: (a) and the second-order kernel agree, the miss falling as d² or faster; uniform partner: no change to 1e-10; two sizes of the piece net and two steps within 1e-3.
- *Reported:* each way's miss over the largest linear answer, at S = 0 and in shear. **No line for closeness, and no way is preferred for being nearer.** A way counts as forced only if it is exact (within the numerical error) at every strength. By hand I expect none.

## R2. A settled state in shear, small net
**Net.** Waves n of a cubic box, moving with the shear, alive while |k(t)| <= W; a wave comes in empty and leaves for good. The exact equations cut to the same waves are the yardstick, by draws; their averages are possible by construction. Stirring drawn anew at each moment, f P_k on waves with |k(t)|² <= 3.2.
**Cells.** S = 0 (control), weak (S x lifetime about .5) and moderate (about 1.5); exchange strong (partners' loss above viscous loss). One control at weak exchange in shear.
**Known answers before any word:** S = 0 with everything round stays round; weak exchange in shear agrees with the draws within 3 of their errors plus 2%; exchange sum 1e-10 of the total or less; no exchange gives the linear answer.
**Settled:** energy and stress, averaged over one shear period (one lifetime at S = 0), change by less than 2% between the last two periods.
**What stops the form** (brief): in a settled state, a lowest eigenvalue of any R_k at or below -.001 of the total energy, at least 3 times larger than its changes under half the step, 1.5 times the last age, and W + 1, and present in the last two periods. For the form as taken; with bent swirls moving linearly it is run as well and reported beside it.
- Below zero but smaller than that: "slightly impossible", reported with its size.
- No settled state while the draws have one: "no settled state", if it shows at both steps and all last ages. Not in the brief's list of stops: goes to Ada.
- Unsettled in any of the changes: "can't tell".
**Beside every pass:** total energy, stress <u1 u2> and the largest wave's error, form against draws, each with its size. Being off isn't a stop.
**Budget.** 15 core hours for all; stop and ask at 12.

## R3. One shear flow without walls
Written 29 December, before any run of it, while the last check of R2 was still running. Used only if that check doesn't stop the form, and after Ada has had it judged.
**Flow.** Uniform shear with **no stirring**: the shear alone feeds the swirls, viscosity takes the energy out. Same moving net and same two programs, f = 0. The energy level is then the flow's own answer, where R2 had it largely set by the stirring.
**Question it decides.** Has the form a settled state that lives on shear alone, with possible averages? If not, it can't be carried to walls, where nothing stirs.
**Pilot, exact draws only, no form run beside it:** S = 1, viscosity .05, .03, .02, .01, start .02 and .2, net 10.5, to t = 60. Taken: the largest viscosity at which the draws keep a settled energy from both starts, and the next smaller one. If none keeps one, the net is raised to 17.5; if still none, R3 can't be done on such nets and Ada is told.
**Known answers first:** without stirring and exchange, the linear answer; the draws' energy balance (gain from the shear = viscous loss) within their errors in the settled state.
**Settled,** for form and draws: energy and stress averaged over 5 shear periods change by less than 2% (draws: 2% or 3 errors) between the last two such stretches.
**What stops the form:** as in R2, word for word, "the last two periods" being the last two stretches. Two starts must lead to the same settled state within 2%; if not, both are reported and the form is "not unique".
**Not a stop, goes to Ada:** the form dies out or runs off while the draws settle, at both steps and both memories. Below zero on the way from the start is reported with size and time.
**Moved:** step .05 and .025; last age 4.5 and 6.75; net 10.5 and 17.5; both starts.
**Beside every pass:** energy, stress, stress over energy, and the longest streak, form against draws. No line for closeness.
**Cost:** draws under 1 core hour; the form about 6. With R2 that stays under 12.

## Numbers for R2, fixed before its programs exist
Loss by viscosity nu .05. Simple shear U = S y. Net |k(t)|² <= 10.5 (122 waves), checked with 17.5. Stirring f = .03 for the strong cells (aimed at a speed of about 1 a component and a lifetime of about 1.5), .0005 for the weak one. S = 0, 1/3, 1. Step .05 and .025, last age 4.5 and 6.75. A path is shifted by every partner in the net, also where k + q lies outside ("leaky"); a run that drops those partners is made as well, since on a cut net this is a definition. Start: round, .02 of the settled energy's order in every stirred wave.
**Lifetime:** where the energy-weighted size of G has fallen to 1/e at S = 0. If it is off 1.5 by more than a factor 1.5, S stays and the true S x lifetime is quoted.

**Change, before any comparison of form and draws was read:** the weak cell as set (viscosity .05, f .0005, S 1) isn't weak and doesn't settle by t = 40: its long streaks keep growing in the draws. Replaced by viscosity .3, f .003, S 1. Only this control changes; no line.

**Added after S = 1 (first run only) was read; no line, for scale:** S = 1 without the scattered part (S and Z off: main flow only outside the loss); shear S = 2, form and draws. The draws for S = 2 run to t = 15 like the others.

**R3, pilot done (draws only) and one line corrected, before any run of the form (29 December, 15:10 UTC).**
- *Taken by the rule above: viscosity .02 and .01.* At .05 and .03 many draws die out. At .02 and .01 the energy is flat from t = 36 to 120 and the same from both starts (1.122 +- .013 and 1.127 +- .012; 1.491 +- .007 and 1.491 +- .007; 1000 draws each).
- *Wrong in my plan:* "gain from the shear = viscous loss". Waves that leave the net carry energy out: 44% of the gain at viscosity .02 and 66% at .01, falling to 22% and 41% on a net of 26.5. The line now reads: **gain = viscous loss + carried out**, for draws and form. The draws meet it (left over: -.0006 of .317, -.0001 at half the step).
- *What that means for the word of R3:* the level is set partly by where the net ends. Form and draws share that edge, so they can be compared, but neither is a fluid at that viscosity. Viscosity .02 is the main cell; .01 is the harder one.

**R2, one run extended (reported as such):** the half step at shear 1/3 was planned to t = 9 and wasn't settled there; run on to t = 15, same as before up to 9. No line moved.

# R2 repeated and R3, as they will be run (29 December, 17:20 UTC; before any run of the form with the right memory)
**Why repeated.** The memory run in R2 isn't that of the cut equations (page 3c). Deciding runs now use `net = 2`, forced at second order; chosen by derivation and not by nearness. What I knew when writing this: R2's old results for `net = 1` and `0`, and for `net = 2` single runs at shear 1 up to t = 6, looked at to test the program (nothing below zero).

**For both.** *Total energy* means E, the kinetic energy on the net (what the program prints as energy). All lowest values are over E from now on, in line, program and page; the line stays at -.001, now over E, which is twice as strict as over 2E. *Word:* "same-time averages of single waves". Beside it, without a line: the two-time bound, lowest of R(t) - G R(s) G^T. The program prints gain, viscous loss, carried out and stirred since the start; what is left over must be below 1% of the gain plus stirring. Draws: half a kick before and after each step.

**R2 repeated:** shear 1/3 and 1, nothing else moved: base, half step, last age 6.75, net 17.5, all to t = 15 (half step at shear 1 to 9). Lines of R2 as they stand.

**R3, the seven conditions of the judge**
1. *Question:* has the form, **on these nets**, a settled state that lives on shear alone, with possible same-time averages of single waves? Neither outcome says anything about walls, about a fluid at that viscosity, or about a flow without a net's edge. The sentence on walls in the plan above is withdrawn.
2. Total energy: as above.
3. *Fixed:* deciding runs `net = 2`. Beside them, no word hangs on them: `net = 1` and bent swirls moving linearly, base numbers only, to t = 40. Base runs and second start (.2) to t = 60; half step, last age 6.75 and net 17.5 to t = 40 and compared with the base over 30 to 40. A run that isn't settled at its end goes on once, by half its length; then it counts as unsettled.
4. The program prints the account; this version is committed with this page, before R3.
5. A stop or a pass is worded only if both nets agree. The share carried out stands beside each number.
6. The word is as above; the two-time bound is printed beside it.
7. Draws at step .05 and .025, 1000 each, from the same start, read over the same stretch as the form, with step error beside scatter.
*Also:* that the form dies out or runs off while the draws settle, at both steps and both memories, is worded "no settled state on these nets".
*Correction to the pilot:* "many draws die out" at .05 and .03 is my reading of falling averages; no log counts draws. The rule used only the settled energies.
**Cost:** used so far about 7 core hours; R2 again 3; R3 about 12. Ada's limit is now 25; I stop and ask at 22.

**Change, 17:26 UTC, before any run of the form that decides:** deciding runs use `net = 3` (true paths, page 3c, A) in place of `net = 2`, in R2 repeated and in R3. Reason: the trio's memory, by derivation; found by a second hand, not from a result. *What I had seen by then:* the first part of four runs with `net = 2` (shear 1 to t = 10, 1/3 to 7, larger net to 3.5; nothing below zero); no comparison with draws read; nothing run with `net = 3` but the weak-start check. Those four runs are finished and reported beside. In R3 the run beside is `net = 2` in place of `net = 1`, which is known to be wrong. No line moves.

# After the verdict on 3c (17:37 UTC)
**R2 repeated:** base and larger net only, `net = 3` and `net = 2` side by side; neither reading is forced. Their spread is the size of the edge's say. More than 2% in energy or stress on a net: that net can't speak for a fluid, and no half steps are spent on it (Ada). **R3 is off as planned.**

# R4. A flow whose net is good enough (exact draws only; the form isn't run)
**Looked for:** (i) shear 1 without stirring, (ii) shear 1 stirred as in R2 (f = .03 on |k|² <= 3.2), each with a viscosity and a net where all of this holds:
1. *It lives:* energy averaged over t 40 to 60 and 60 to 80 the same within 3 errors or 2%; for (i) from both starts, .02 and .2.
2. *The edge takes under 10%:* carried out over (gain + stirring), over the same stretch.
3. *The net is enough:* energy and stress change by less than 3 errors + 2% on the next larger net.
4. The account closes to 1%; half the step moves energy by less than 3 errors + 2%.
**Order:** nets 26.5, 40, 60, 90 as far as cost allows; viscosity from .02 upward for (i), from .05 upward for (ii). The *smallest* net that meets 1 to 4 is taken, and on it the smallest viscosity. For (ii) the shear must give at least a third of the input, or shear decides too little there.
**Then the cost of the form there,** from timed runs of its program of a few steps, with the mirror symmetry in z, steps of .1, and last age by lifetime. Sent to Ada as a cost; no run.
**Limit:** 3 core hours of draws. If nothing meets 1 to 4, that is the answer.

**R4, a second measure, and a prediction (18:23 UTC).** The edge's share of the energy isn't enough: at shear 1/3 on net 10.5 it is only 7%, and yet the two readings differ by 7 to 15%. What separates them is the carrying by partners that lead out. From draws alone (`programs/dropped.py`): x = its mean square rate over that of the pressure loss, energy-weighted, squared ratio of the printed rates. x = .36 (shear 1) and .35 (1/3) on net 10.5; .19 and .15 on 17.5.
*Seen so far:* spread at shear 1 falls from 12 and 14% (energy, stress) to 7 and 8% as x falls from .36 to .19: about in proportion.
*Predicted, before the last run is read* (shear 1/3, net 17.5; true paths at t = 9.75 now): spread 3% in energy and 6 to 7% in stress. If it is off by more than a factor 1.5, x is no guide and isn't used.
*Use:* only to choose a flow and a net whose edge has little to say, never in the equation. A fourth demand on the flow looked for: predicted spread under 2% in energy and stress.

*Correction (18:25 UTC): that prediction isn't blind.* Status lines of both runs at t = 9.75 had been on my screen before I wrote it (energy 1.834 and 1.760, stress -.189 and -.178, so about 4 and 6%). I only noticed afterwards. It counts as a fit to three spreads and a check on none. A real check needs a flow whose spread nobody has seen.

# R5. The form on the flow found in R4 (plan, 19:02 UTC; not started, Ada decides, judge first)
**Flow.** Shear 1, stirring f = .03, viscosity .10, net 17.5, checked with 26.5. **Both readings side by side,** always.
**Runs, each with A and B:** step .1 to t = 20; start .2 for .02; step .05; last age 6.75 for 4.5; net 26.5. Read over t 10 to 20. Draws as in R4, read over 40 to 80 where they are steady.
**Known answers first:** the energy account closes to 1%; both starts end at the same state within 1%.
**Predicted, truly unseen:** A over B 1.7% in energy, 1.9% in stress on net 17.5, about .5% on net 26.5. Off by more than a factor 2: x is no guide.
**What each outcome makes us do**
- *Stop,* as in R2 (a same-time average of a single wave at or below -.001 of E, settled, in both readings, at both steps, both ages, both nets): Kaneda's step isn't carried further in shear without a new idea.
- *No stop, spread under 2%:* the miss against the draws is then the closure's own on this flow (Kaneda's step together with the listed gaps), reported with its size. If it is over the spread plus 3 errors in both readings, the next work is on that miss, by hand, starting with the longest streak (3b).
- *Spread over 2% on 17.5 but under it on 26.5:* the word rests on net 26.5. Over it on both: no word.
**Not decided by it:** anything on walls, on shear alone, or on high Reynolds number.
**Cost:** 3 core hours. Used so far about 14 of 25.

**R5, added after Ada's yes under one condition (19:16 UTC; nothing of the form has been run on this flow but timing runs to t = 7, whose results went unread).**
*Teeth, from exact draws* (`programs/teeth.py`, `logs/r5/teeth.log`; Ada's line: at least 20%). Settled on net 17.5: energy 2.41, stress -.618.
| | Energy | Stress | Share of the energy in unstirred waves |
|---|---|---|---|
| exact | 2.41 | -.618 | 18% |
| linear motion, no exchange | 10.04 (**+317%**) | -1.889 (**+205%**) | 2% |
| all waves equal, same energy | 2.41 | 0 | 91% |

Condition met. (The weak cell of R2 moves by 4 and 7%: no teeth, as the judge said.)
*Yardstick beside every run:* the ordinary pair closure on the same net, with its own two-time averages (`programs/pairs.cpp`), to t = 20, steps .1 and .05, nets 17.5 and 26.5. Checks: `logs/r5/pairs_checks.log`.
*What counts against the form.* Draws' scatter: .7% in energy, 1.1% in stress. Allowed: the spread between A and B, taken as at least 2%, plus three times the scatter. So **a miss over 4% in energy or 5.5% in stress, of the same sign in both readings and on both nets, counts as a miss of the closure itself** (Kaneda's step with the listed gaps). Below that: "no miss seen at this size".
*What we'd do then.*
- Miss, and no smaller than the pair closure's: on this flow Kaneda's step has earned nothing over pairs in shear; no larger nets for it; the work goes to the endless box, where both can be compared without an edge, and to the longest streak by hand.
- Miss, but smaller than the pair closure's in both energy and stress and both readings: reported so, one flow, no more; the endless box next.
- No miss: the same flow at viscosity .07 on net 26.5 is proposed as the harder one.
- A stop (impossible averages): as written above.
Nearness chooses neither A nor B, nor any term.
*Cost with the yardstick:* 4 core hours.

# R5 as it is run (after the gate, `judge/push_kaneda_shear_r5_gate.md`; its six conditions and Ada's rulings; written before any run of the form on this flow)
Where this differs from the two R5 sections above, this holds.

**What is scored (4).** Shear 1, stirring f = .03 on |k|² <= 3.2, viscosity .10. Averages over whole shear periods t = 10 to 20.
| Net | Scored run, each for A and B | Beside it |
|---|---|---|
| 17.5 | step .05, last age 4.5, start .02 | step .1; start .2 and last age 6.8, both at step .1 |
| 26.5 | step .1, last age 4.5, start .02 | step .05 isn't run (about 6 core hours); its step error is taken as net 17.5's between .1 and .05 |

The same runs for the pair closure, on 26.5 also at step .05. *Settled:* mean over t 15 to 20 against 10 to 15 within 2% in energy and stress. *Step error:* the difference between steps .1 and .05, printed beside form and pairs. For the draws: .05 against .025 on net 17.5, 1.5 +- 1.1% and 3.1 +- 1.9%; at .025 the judge puts it at 1 to 2% at most. On net 26.5 draws are made again at half the step (.0125) before anything is worded there.
At step .1 the stirring gives 2.2% less than at step 0, at .05 .9% (judge). That is part of the step error, and falls on form and pairs alike.

**Which net speaks (2; Ada).** A net speaks if A over B differs by under 2% in both energy and stress. If both speak, 17.5 is worded first, and 26.5 stands beside it with its own word. If only one does, that one. If none, there is no word.
**Limits for a miss (3).** Net 17.5: 4% in energy, 5.5% in stress. Net 26.5: 5.5% and 8.0%. (2% for the spread, plus three times the draws' scatter.) On a net that speaks, a quantity is *missed* if A and B are both off by more than its limit, to the same side.

**Every outcome's word (1)**
| Outcome on the net that speaks | Word | What we do |
|---|---|---|
| Neither quantity missed by the form, nor by pairs | "none seen at this size"; **nothing earned over pairs** | no harder flow on nets; endless box |
| Form misses neither, pairs miss at least one | "none seen at this size, where pairs miss by ..."; one flow | endless box, with pairs beside |
| Form misses one or both, pairs neither | **"pairs are nearer here", said first and plainly** | what a path reading earns where nothing is carried far, by hand; endless box |
| Both miss, form smaller in energy *and* stress by the margin | "smaller miss than pairs on one stirred flow at low speed" | endless box |
| Both miss, any other mixture, or within the margin | "nothing earned over pairs" | endless box |
| Only one reading misses, or A and B miss to opposite sides | "the reading decides, not the closure": no word on it | none on this net |
| Energy missed and stress not, or the reverse | the missed one is named; it counts as a miss | as above |
| The two nets speak and differ | both words are given; nothing is concluded beyond 17.5 | Ada |

*Margin:* 2% in energy, 3.3% in stress on 17.5; 3.6% and 6% on 26.5 (three times the draws' scatter).
**Stop** (impossible averages): as in R2, over E: lowest at or below -.001, settled, in all runs of both readings on both nets. *In some runs only:* "impossible in some runs", with size and place; not a stop; goes to Ada before anything else is worded.
**Not settled at t = 20:** run on once to 30. Then "not settled", no word. **Runs off:** "no settled state" for that run. **Two starts differ by more than 1%:** "not unique", both given, no other word.
**Account:** what is left over must be under 1% of gain plus stirring, for form and pairs.

**pairs.cpp (5): mended.** A wave that had come in counted half at its first moment in its own memory and fully in its partners'. Now fully in both. R2 cell, t = 15, left over: .41 to .023 (step .1), .20 to .001 (.05); energy and stress moved by .4 and .3%. Last age 4.5, and 6.8 beside it. *Its known limit:* read at fixed places, it counts being carried along as forgetting.

**Beside every pass (6),** by `programs/read_r5.py`: wave-by-wave distance with the draws' own noise in it, share of the energy in unstirred waves (draws .177), the longest streak. **A pass is worded** "none seen at this size in total energy and stress", never "right" or "confirmed": simple wrong closures with one number set by hand also pass (judge).

**The prediction (truly unseen), four numbers:** A over B 1.7% in energy and 1.9% in stress on 17.5, .5% and .5% on 26.5. Each is judged alone: within a factor 2 or not. It tests the guide x, not the closure.
**Choices, none of them a number in the equation, none forced:** stirring .03 on |k|² <= 3.2 and shear 1 (from R2); total energy and stress as the measure; reading at whole shear periods; the floor of 2%, a convention, about the size of the step errors; three times the scatter; pairs in their fixed-place form as yardstick; the margin.
**Never, from any outcome:** shear without stirring (stirring gives 53% of the input), walls, higher speed, an endless fluid beyond the spread, or a choice between A and B.
**What I know when writing this:** the draws; pairs and form on the R2 cell (pairs within 1% of the draws there, A 13 to 17% and B 2 to 3% off, net 10.5). Nothing of form or pairs on this flow.

**R5, first reading, 20:45 UTC (net 17.5; net 26.5 not read).** The form isn't settled at t = 20 by the line: 2.0% in energy and stress between the halves (A 2.04 and 2.02, B 2.01 and 2.04). So its scored runs, the runs at step .1 and those on net 26.5 are run on once, to t = 30. *Not said before, fixed now with the first reading known:* the stretch is then t = 20 to 30, its halves 20 to 25 and 25 to 30. Pairs are settled (.1%) and stay as they are.

**R5, net 26.5: which draws count (20:48 UTC; pairs read there, the form not).** Not said before. The draws at step .0125 count: energy 2.512 +- .034, stress -.656 +- .015. Those at .025 stand beside: 2.476 +- .029, -.639 +- .013; the two agree within their scatter. The limits stay 5.5% and 8.0%; three times the new scatter plus 2% would be 6.1 and 8.9%, and a miss between the two is worded "at the edge". *Pairs on net 26.5* (step .05, settled): energy .915, stress .831 of the draws: a miss, larger than on 17.5 (.944, .869).

**R5, reading A runs off on net 26.5 (21:32 UTC).** At step .1 it breaks at t = 14: its oldest answers grow about sixfold a unit of time from t = 10 on. Word by the lines: *no settled state for that run*; without A there is no spread, so **net 26.5 doesn't speak**. A diagnosis, not a scored run: the same at step .0667 to t = 16. If the growth goes away or slows clearly, it was the step; if it comes at the same time and rate, it is the closure's memory, and that is said on the page as a fault of reading A.

# C1. SUPERSEDED BY C2 (gate: not testable as written, `judge/push_kaneda_flow_c_gate.md`). The form on version 10's flow C, endless box, weak shear (29 December 2026, 20:21 UTC; written before the form's answer is computed for it)
**What I know when writing this.** The draws' errors, from version 10, and no value. A rough answer of the *form* to t = .4 from a first program test (page `endless_box.md`, top). Linear motion: sigma = .1314 .2180 .2744 .3100. Not read: version 10's plan (but for two sections), pilot, gate report, audit.
**Flow.** Decaying round Gaussian start U ~ k² exp(-2k²/9), <u'^2> = 1, viscosity .03, uniform shear from t = 0, first order in the shear.
**Compared:** (a) all by the form. (b), the exact E(k,t) put in, isn't in the program and decides nothing.
**Who:** the form (`endless.cpp`, mode 0) and the pair closure (`endless_pairs.cpp`), both as committed at aacd4be. No reading A or B here.

**Runs, for each.** Scored: dk .25, largest label 21, step .025. Beside: dk .5; dk .125 at step .05 with its partner at dk .25; step .05 and .0125; largest label 28 at dk .5 with its partner. *Numerical error* = the sum of the sizes of the three changes (size, step, largest label) nearest the scored run. It must be under 1% of sigma at both times, else the scored run is refined first.

**Errors of the draws (version 10, audited), per cent**
| t | .4 | .8 | 1.2 | 1.6 |
|---|---|---|---|---|
| sigma: scatter, box, together | .6, 2.1, 2.2 | 1.1, 3.7, **3.8** | 1.3, 4.1, 4.3 | 1.3, 4.0, **4.2** |
| <u'^2> | .1 | .4 | .9 | 1.5 |

Memory on bare paths, now t = 1.6: 2.3 to 2.7% of its value at age 0. The shear in the draws is 1e-5, so there is no error from a finite one.

**What decides: total sigma at t = .8 and 1.6.** Limit = twice "together": **7.6% and 8.4%** of the draws' value. The numerical error is added to it.
| Outcome | Word |
|---|---|
| Inside both | "no miss seen at this size (7.6 and 8.4%)". Not "right" |
| Outside both, same side | "misses sigma in weak shear by so much" |
| Outside one, inside the other | The two times are nearly one test (their errors go together, about .8). So: "a miss at t = ..., at the edge of what can be told", **counted as no word**, unless it is over three times "together" (11.4%, 12.6%), then as a miss at that time |
| Outside both, opposite sides | "wrong course in time", counts as a miss |

**Teeth.** If linear motion without exchange is itself inside both limits, the flow can't tell anything about the exchange: *no word* on form or pairs from sigma, whatever they give.
**Form against pairs.** The draws' error is common to both. One is called *nearer* at a time only if the draws' value lies on its side of the midpoint between the two by more than twice "together". Nearer at both times: "nearer". Otherwise: "can't be told apart here", which counts as **nothing earned over pairs**.

**Beside it, no word hangs on them:** <u'^2> at the four times, with twice its error (.2, .8, 1.8, 3%); memory at ages .4, .8, 1.2, 1.6 with 5.4% of its value at age 0; sigma by size when version 10 has it. *One use:* if sigma misses and <u'^2> is outside its limit too, the miss may come from the energy and not from the shear's part, and that is said.

**What each outcome makes us do**
- *Miss, pairs none, or pairs nearer:* said first, plainly. The path reading costs momentum in weak shear; the work goes to which term does it, by switching the scattered part off, by hand and on this flow, as a diagnosis.
- *Miss by both:* the parts they share are looked at first: three memories multiplied, and trios built from two-time averages alone.
- *No miss, not nearer than pairs:* nothing earned over pairs in weak shear. The next flow must be one where carrying is strong (a wide range of sizes), since that is where reading on paths should pay; its plan is new.
- *No miss and nearer than pairs:* one decaying flow; next the same with strong carrying, then shear beyond first order.
**Never, from any outcome:** strong shear, streaks, a settled state, walls, high speed; that a term is right; or that Kaneda's step alone is to blame.
**Order.** These lines pushed; a judge; the runs; the answer pushed; the commit named to version 10; only then the draws' values.
**Choices, none forced:** the two times (agreed with version 10); twice the error; the edge rule for one pass and one miss; the midpoint rule; pairs in fixed-place form as yardstick.
**Cost:** about 1.5 core hours.

# C2. The form on version 10's flow C, endless box (replaces C1; after the first gate; nothing run on the flow with exchange on since my first program test)
**Known to me:** the draws' errors; no value. My first program test: a rough answer of the form to t = .4. Linear motion .2180 at t = .8, .3100 at 1.6. So the run is blind to the draws, not to the form's early course.
**Flow and programs** as in C1: start U ~ k² exp(-2k²/9), viscosity .03; form `endless.cpp` mode 0, pairs `endless_pairs.cpp` mode 0, linear motion mode 1.

**The draws' value, fixed before my answer is passed on:** commit 32815fb872697e8cb4e63f784c6ed97e5753cd44 of version 10, `yardstick/bed_C2.log.txt`: hash b1a0196640bd12d5489c872a99e25a62189a80154694ab345d9a671c8be68b60 over the file of values, rebuilt from the draws by version 10's auditor. I took the hash by pattern and have read nothing else there. *Which number:* the mean of sigma over the 12 draws in the box of 4 pi, each draw's known deviation in the exchange-free part taken out by regression; **not corrected for the box**. *Box error:* the size of the difference between 40 draws in a box of 2 pi and those 12 (1.9 and 1.3%), plus that difference's own standard error (1.8 and 2.7%). So it is mostly scatter of the small box, an upper figure, and leans to the generous side. The correlation of the two times (.8) was computed from the draws by the auditor, for scatter and box difference alike. Error: scatter, box and grid (.01%) added in quadrature, by version 10. "Together" E = 3.8% at t = .8, 4.2% at 1.6.

**Runs, the same six for form and pairs**
| | dk | number of sizes N | largest label | step |
|---|---|---|---|---|
| R0, scored | .25 | 84 | 21 | .025 |
| R1 | .125 | 168 | 21 | .05 |
| R2 | .25 | 84 | 21 | .05 |
| R3 | .25 | 84 | 21 | .0125 |
| R4 | .5 | 56 | 28 | .05 |
| R5 | .5 | 42 | 21 | .05 |

Numerical error at each time: n = ( |R1 - R2| + |R0 - R3| + |R4 - R5| ) / R0. **Nothing is refined afterwards.** n is added to the limits. If n is over 2% at either time, that program is "not converged" and gets NO WORD.

**One verdict for each program.** d(t) = R0 / draws - 1 for total sigma. Limits: L = 2E + n (7.6% + n, 8.4% + n); far limit F = 3E + n (11.4% + n, 12.6% + n). Linear motion gets its own d and L with its own n.
| In this order | Verdict |
|---|---|
| 1. |d| > L at both times (either side), or |d| > F at one | **MISS** |
| 2. |d| > L at exactly one time, not over F | **NO WORD** (at the edge; the two times are nearly one test) |
| 3. |d| <= L at both, and linear motion is outside its L at one time or both | **NONE SEEN**, for the times at which linear motion is outside |
| 4. |d| <= L at both, and linear motion inside at both | **NO WORD** (no teeth) |

Teeth can take away a NONE SEEN, never a MISS: a flow that can't credit the exchange can still convict it.

**One consequence for each pair of verdicts**
| Form | Pairs | What is said first | Next work |
|---|---|---|---|
| MISS | NONE SEEN | "The form misses where the plain pair closure doesn't." | Diagnosis on this flow: the ways in which the form differs from pairs, switched one at a time (scattered part; C = G R; where the shear enters) |
| MISS | MISS | "Both miss", with sizes and sides | Diagnosis by hand of what they have in common first: one Gaussian trio source, a product of memories |
| MISS | NO WORD | "The form misses; pairs can't be told." | As in the first row |
| NONE SEEN | MISS | "No miss seen where pairs miss. One decaying flow." | A flow with strong carrying, new plan |
| NONE SEEN | NONE SEEN or NO WORD | "No miss seen; nothing earned over pairs." | The same flow with strong carrying, since that is where reading on paths should pay; new plan |
| NO WORD | any | "This flow can't tell for the form", and pairs' verdict | Nothing more on this flow; strong carrying, new plan |

**Nearer or not** is one extra sentence and changes no verdict and no work. One closure is called nearer at a time if the draws' value lies on its side of the midpoint of the two by more than 2E of the draws' value plus both n. If pairs are nearer at both times, that is said right after the first sentence.

**Beside it, without a verdict:** <u'^2> at four times; memory at ages .4 to 1.6; sigma by size when version 10 has it. They explain nothing away: a MISS stays a MISS whatever <u'^2> does.

**Words.** *May:* "the form as coded, in total sigma at t = .8 and 1.6, on this one decaying flow, at first order in the shear, is (not) outside 7.6% + n and 8.4% + n". *May not:* right, confirmed; that reading on paths, Kaneda's step or any one term is right or to blame (form and pairs differ in more than one way); anything from sizes, memory or energy; strong shear, streaks, a settled state, walls, high speed, any other flow or viscosity; "blind" without the first paragraph.
**Choices, none forced:** the two times; 2E and 3E; the edge row; 2% for n; the midpoint rule; pairs at fixed places as yardstick.
**When the values are opened** I check that their hash is the one above; if not, NO WORD for both and version 10 is told. If version 10's repeat run changes total sigma, the values under this hash still count.
**Order:** version 10's commit written in (done, 20:42 UTC); second gate; the twelve runs and linear motion; answer pushed; version 10 told; values opened.
**Pair closure, checked since C1:** its whole first-order rates dC/dt and dG/dt against full tensors at finite shear, 2e-10 (`logs/endless_pairs.log`); stepping on a made-up start: sigma(.8) .23932 .23926 .23925 .23924 at steps .1 to .0125.
**Cost:** 2 to 3 core hours.

**C2 after the second gate** (`judge/push_kaneda_flow_c_gate_2.md`: frozen with limits, "can run as it stands"; 20:58 UTC, before the runs). No verdict changes. Added, from its findings:
- A claim names only the times its row in the table gives. "Form misses where pairs don't", or the reverse, is not read as the two being told apart unless "nearer" says so.
- A run that fails or isn't finite: "not converged", worded as a numerical failure and not the flow's. A negative energy in any size is reported beside the verdict.
- The box error is the largest that 2 pi against 4 pi allows, assuming the step to the endless box is no larger. It is no measurement of the box's effect. The draws' step error isn't named by version 10. Nobody outside version 10 has checked their errors.
- Diagnoses after the values are open are no evidence.
- Scoring: `programs/score_c2.py`, committed with this, before the runs.

# D1. Diagnosis: which term makes the energy fall too fast without shear? (22:25 UTC, before the runs; SEEN flow, so no evidence, only a pointer)
**Fact to explain:** on flow C without shear the form's <u'^2> is .3, 4.0, 8.7, 11.2% low at t = .4, .8, 1.2, 1.6; pairs within .6%.
**What there is without shear.** A = 0, so B_w = -nu (w² - k²): our added terms are only viscosity on the bent swirl (S, with m) and on the partner (Z, with q). The rest is Kaneda's published step, with C = G R.
**Runs,** dk .25, 84 sizes, step .05 (numerical error under .1% there): (0) all; (2) Kaneda's published step alone, S and Z off; (3) S kept, Z off; (4) Z kept, S off. Read: <u'^2> at the four times, and the memory at t = 1.6.
**What each outcome says**
- (2) as low as (0), within a quarter of the miss: it is Kaneda's step, at this speed and age.
- (2) inside twice the draws' error: our viscous terms do it.
- In between: both, with shares given; (3) and (4) say which of the two terms.
**No form is changed because of this.** Dropping an exact second-order term for being nearer would be tuning.

**D1, result (22:45 UTC).** Kaneda's published step alone: .3, 4.8, 10.8, **14.3%** low; with our viscous terms: .3, 4.1, 8.8, **11.3%**. So the fault is in the step, and our terms make it smaller; that case wasn't among my outcomes. S does nearly all of it, Z little. Mode 0 repeats the scored numbers.

# D2. The same fault on a published bed? (22:45 UTC, before the runs)
**Bed:** Gotoh, Rogallo & Herring (1992), RIMS Kokyuroku 800, 129-146, open copy, table 1, run A: decaying round turbulence, E(k) = 32 (2/pi)^(1/2) k_p^-5 k^4 exp[-2 (k/k_p)²], k_p = 4.75, viscosity .01187. Their simulation and their *Markovianized* Kaneda theory (MLRA): sum of <u²> at t = .86: 3.0 at the start, then **1.23** and 1.19; enstrophy 84.9, then **58.9** and 57.1. Other runs: 2.8 and 4.6% low in energy. I have seen these numbers.
**Runs:** `endless.cpp` modes 0 and 2, `endless_pairs.cpp`, 80 sizes of .75, step .02; and once more at 60 sizes of 1 with step .02 for the numerical error.
**What it says.** Kaneda's step more than 3% low in energy with pairs within 3%: the fault is confirmed on a bed made elsewhere. Kaneda's step within 3%: it depends on the flow, and that is said. Pairs off by more than 3%: my programs or the bed are in doubt first. (3%: the table is given to three figures; its box and scatter aren't stated.) A simulation used as a check; nothing in any equation follows from it.
