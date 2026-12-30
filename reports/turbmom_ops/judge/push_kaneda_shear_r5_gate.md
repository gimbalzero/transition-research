JUDGE REPORT  mode=GATE  item=plan R5, push/kaneda-shear (repeat item)  commit=1e52e21df3f2f93a0cf3fe0ab035e83506efd488   Judge: Ingithora
**VERDICT: CLEARED WITH CONDITIONS (6, below; all to be in lines.md and committed before the form runs).** Gate terms: FROZEN WITH LIMITS once they are met.
The flow, draws and yardstick stand up to own programs. As written, some likely outcomes have no word, the lines are wrong for net 26.5, and a pass says less than "317%" suggests.
How checked: H = by hand, O = own program, T = their program, L = log or page read. The form was not run on this flow, nor was the pair closure.

## Conditions
1. **Every outcome gets a word.** Missing: neither form nor pair closure misses; a miss in only one of energy and stress, one reading or one net; opposite signs; better than pairs in one quantity only; a stop in some of the runs only; not settled at t = 20, running off, or two starts that disagree; "smaller than the pair closure's" has no margin.
2. **One rule for a miss.** The plan has two ("spread plus 3 errors in both readings"; "at least 2% plus 3 times the scatter, both nets"). With spread over 2% on 17.5 and under it on 26.5 "the word rests on 26.5", yet a miss needs both nets. Say which holds.
3. **Limits per net.** 4% and 5.5% belong to net 17.5. By the plan's own rule net 26.5 has 5.5% and 8.0%.
4. **Name the run that is scored** (step, last age, start), and "settled" for t 10 to 20. Step error stands beside scatter, for form, pairs and draws.
5. **pairs.cpp: energy leaks when waves come in** (ruling 4). Mended, or its account printed beside it and held to the same 1% as the form. Its last age is stated.
6. **Wave-by-wave distance and the unstirred share stand beside every pass,** and a pass is worded as in ruling 7.

## Rulings
**1. Frozen and testable? Mostly; not every outcome [decides].** (H, L) Fixed: flow, nets, runs, starts, reading times, stop line. Forks: conditions 1 to 4. The most serious is "neither misses". It isn't far-fetched: on the R2 cell (shear 1, viscosity .05, net 10.5) the pair closure gives 2.93 to 2.96 and -.656 to -.662 (T, steps .1 and .05) against draws 2.939 and -.666 (L), so there it has no miss at this size. The plan then only names a harder flow. "Stop", "miss" and "no miss" do lead to different work.

**2. Teeth? Yes for "is there an exchange at all"; weak for "is it the right one" [decides for wording].**
- No-exchange answer redone (O): 10.06 and -1.890 on both nets, theirs 10.04 and -1.889. +317% and +205% are right. Ada's line of 20% is met.
- It is the wrong measure of what a pass proves. Energy and stress aren't independent: shear times stress = viscous loss + carried out - stirring (H). Own crude closures, each with ONE number set by hand, net 17.5 (exact 2.411, -.618, unstirred share .177):
| Simple wrong closure | Energy | Stress | Unstirred share | Inside 4% and 5.5%? |
|---|---|---|---|---|
| every wave drawn to equal share at rate .22 | 2.488 | -.586 | .137 | yes, just |
| one-time trios, one fixed memory .54 | 2.324 | -.650 | .193 | yes, just |
| one-time trios, memory 1/sum(nu k² + .26 k u') | 2.402 | -.599 | .190 | yes; also on 26.5 (2.453, -.619) |
  The last with .26 replaced by 1, i.e. nothing tuned: 10.7 and -2.68, far off. All waves equal: stress 0, fails.
- So an untuned closure that passes has got the overall strength of the exchange right. That is something, but not its form, nor where shear sits in the memory (page 3: .3% there).

**3. Limits and draws. Draws good on net 17.5, not shown on 26.5 [decides, condition 3].**
- Own draws, other scheme (fourth order, step .025, 336 draws, t 16 to 80, all phases) (O): 2.430 +- .016, -.625 +- .007, against 2.411 +- .016, -.618 +- .007. Agree.
- Scatter is taken over independent blocks of 8 draws, each averaged over time, so correlation in time is counted rightly (H, L). Starting state: steady from t = 16 on; stretch 40 to 80 sound.
- Step: .05 against .025 moves energy by 1.5 +- 1.1%, stress by 3.1 +- 1.9%; not resolved by them, and in no limit. My run puts the step error of .025 at no more than about 1 to 2%.
- Net 26.5: 200 draws, scatter 1.2 and 2.0%, one step only (at .05 it blew up, table.log). R4's own demand 4 isn't shown there.
- Form and pairs at step .1 get 2.2% less stirring than at step 0 (.666 against .681 a unit time; .675 at .05, .680 at .025) (O), a bias of the size of the lines. The 2% floor is a chosen number; no reason is given for it.

**4. pairs.cpp. The right closure, comparison fair; one slip at the edge [limits].**
- Own solver from the general triad form, all waves, full memory, net 3.2 (O): shear 0, shear 1/4, and shear 1 until waves come in: same to all 6 decimals. So the kernels are right. It is exactly the pair closure of the cut equations: waves that leave drop out, as they must (H).
- Slip: for a wave that has just come in, its own memory integral takes half weight at its birth, its older partners take full weight. The trio's three legs then differ, and energy is lost, first order in the step. On the R2 cell the account misses by .59 (step .1) and .29 (.05) of about 25 (gain and stirring): 2.3 and 1.1%, over the plan's own 1%. With even weights in my copy: .034 and .001. Settled energy and stress move by only .4 and .25%. `pairs_checks.log` has no strong case with waves coming in, so doesn't show it.
- Same net, stirring and edge as the form; at the edge it needs no reading A or B. A last age 1.5 times longer changes nothing (1e-5, T, R2 cell).
- Known limit, to be said beside it: read at fixed places, it counts being carried along as forgetting.

**5. Is the A-over-B prediction blind? As far as files show, with limits [limits].** No committed result of the form on this flow. But timing runs to t = 7 were made here, their output isn't committed, and that it went unread rests on the author's word (the last such prediction was withdrawn). The factors .4 and .45 are read off four spreads, declared. "Off by a factor 2" doesn't say for which of the four numbers. It tests the guide x, not the closure.

**6. Choice of flow: made for a reason stated beforehand [sound].** Rule at 25898116, fourth demand (spread under 2%) at a3410d94, both before the R4 tables (23c1af02). Followed (H, L): 10.5 fails at every viscosity; on 17.5 viscosity .07 fails (x = .10), .10 passes, just. Only draws were used, no closeness of the form. Small departure: order was nets 26.5 upward; 10.5 and 17.5 were run too.
*Missing from the choices (rule 11):* stirring .03 on |k|² <= 3.2 and shear 1, taken over from R2; energy and stress alone as the measure; reading at whole shear periods; the 2% floor; 3 times the scatter; the pair closure in fixed-place form as yardstick. None is a number in the equation; list them.

**7. What may be said**
- *Stop:* "this form, in both readings, gives impossible same-time averages on this stirred flow and these nets." Not: Kaneda's idea is dead, or anything on another flow.
- *Miss:* "this closure, with its listed gaps, misses here by so much." Not which gap does it, nor that Kaneda's step itself is off.
- *Smaller miss than pairs:* one stirred flow at low speed. Not "better in shear".
- *No miss:* "none seen at this size in total energy and stress." Not: right, confirmed, or the shear's place in the memory settled. If pairs don't miss either: nothing earned over pairs.
- *Never, from any outcome:* shear without stirring (here stirring gives 53% of the input), walls, higher speed, an endless fluid beyond the spread between A and B, or a choice between A and B.

## Minor
"19:25 UTC" and "19:10 UTC" stand in commits made at 19:17 and 19:02. The draws' data files aren't committed, so teeth.py couldn't be replayed as it stands.
## Not checked
settle.cpp anew beyond one R2-cell run (energy 3.313 at step .1 against 3.334 logged at .05, t = 12; it was judged before); own draws on net 26.5; costs. The pair closure's likely outcome here. Nothing refused, no closed file opened, repository unchanged. Programs in this folder: own.cpp, dia.py, pairs_w.cpp.
