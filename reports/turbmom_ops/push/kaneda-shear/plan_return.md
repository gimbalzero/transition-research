# How much does the longest streak get back in the exact flow? (plan, third version, Ermengild, 29 December 2026)
**Status, 30 December: GO WITH CONDITIONS** ([third gate, Isolde](../../judge/push_kaneda_return_gate_3.md)); conditions F and G met below. Program, known answers and pilot are done; the main run is done, result in `page.md` 3h (this text is as it stood before the run, aa6b201). Before: [first gate, Roswin](../../judge/push_kaneda_return_gate.md), not testable; [second](../../judge/push_kaneda_return_gate_2.md), cleared with conditions. Roswin made exact returns of their own to size the errors, wrote none down and deleted them. My pilots' files hold exact returns too; I printed errors and places of bad numbers only. Nobody can check that from the repository.
**Why.** On the stirred flow at shear 1 (page 3f) the form keeps too much u2 in the streak k = (0,0,1), pairs too little. Page 3g sorts each closure's balance of u2² into gain, loss (with the streak's own C22) and return (with C21: the streak's u1 bends smaller waves, and they feed u2). Return over R22: form .25, pairs .13. Only the exact flow can say which is nearer (Ealhswith's candidate, `push/v3-motion/streak_miss_22.md` on branch `claude/v3-motion`).
**Known to me when writing:** all closure numbers of 3g; the draws' averages R; no return of the exact flow, in any form.

## 1. What is measured
Flow of R5: net 17.5, shear 1, stirring .03, viscosity .10, exact cut equations. s(t) is the streak's amplitude, u' all other waves. Exactly:

    X22 = 2 Re < s2* N2(u',u') >          N2: the exchange term of the streak's u2 equation

In a window [t0, t] follow beside each draw two more fields, j = 1, 2, on all waves but the streak:

    dw_j/dt = L w_j + 2 N(u', w_j) + M(s) w_j + M(s_j e_j) u' ,     w_j(t0) = 0

M(s) u' is the exchange of the streak with the other waves, both orders; s_j e_j is its j-th component alone. A wave that comes in or leaves does so for w_j as for u'. In words: w_j is the change of the smaller waves if the push they get from the streak's u_j is raised by a small fraction, from t0 on, the streak itself held as it was. With the look-back age a = t - t0:

    return(a) = 2 Re < s2* 2 N2(u', w_1) > ,    loss(a) = - 2 Re < s2* 2 N2(u', w_2) > ,    gain(a) = X22 + loss(a) - return(a)

**The closures are read the same way:** the same sums of page 3g with the memory integral over the last a only, from the settled state; gain again as what is left.
**The parts add up by definition;** so X22 is printed twice, from the trios and as 2 nu K² R22 - f, and must agree within 3 standard errors, those under 5% of 2 nu K² R22. If not: no word, the fault is looked for.
2 N(u', w) means N(u',w) + N(w,u'); s_j e_j goes in with its conjugate.

## 2. One age, fixed now, and one word
**The word is read at the look-back age a = 2, and nowhere else.** Chosen from two things only: both closures are there within .005 of their last value (Roswin's runs, return/R22, form and pairs: a = .5: .204, .162; 1: .241, .150; 1.5: .244, .136; 2: .245, .131; 4.5: .245, .127), and the draws' error grows fast with age (one standard error with 2048 draws: .0089 at 1, .014 at 2, .020 at 3, .028 at 4, .084 at 6). Every sentence says "looking back 2 units of time".
r = return / R22, a ratio of means over all windows and draws; its error from the spread over batches of 8 draws, each batch's windows averaged first (jackknife). **e = 3 standard errors + step change** (section 4). *Near* a closure: |r - closure| <= e + .03. *(A)* The figures used are **form .2447, pairs .1325** (Isolde's run at whole times); before the main run the committed programs give them again from the state settled as in R5, and those are written here: **form .2448, pairs .1326; gap .112, so the limit stays .025** (`programs/logs/ret/cut_A.log`, `cut_P.log`). For **e > .025 there is no word** ("too noisy" if 3 standard errors are the larger part of e, else "step too long"; neither says anything about the flow). r is near both only from e = .026 on, so every pair (r, e) has one word. *If the recomputed gap is under .112, the limit is gap/2 - .031.*
*Beside, does it level off?* From the draws' own differences, D = rate(3) - rate(2) with its error: |D| + 3 errors < .03 "level from 2 to 3"; |D| - 3 errors > .03 "still moving at 2"; else "can't be told". The word at a = 2 stays in each case; with "still moving" it is added that the number belongs to this age and says nothing about longer memory. Ages .5 to 4 by .5 are printed with errors.
**Which closure numbers:** form with reading A, and pairs, net 17.5, step .1, as scored in R5; memory cut at the last 2 units; read at whole times (the draws' windows start at whole times too), last period of the settled state. Beside: reading B (differs by about .004), and the whole spread over a period (form about .011, pairs .003).

## 3. Known answers, before any run on the flow
1. *Weak streak that changes in time,* s_1 and s_2 different given functions, u' stirred without exchange among themselves. Second order is exact: return and loss equal an integral of linear answers, done by a separate program in another language. Ages 1, 2, 4. Pass: within 3 standard errors, those under 2%. (A streak read at the wrong time fails.)
2. *w is the derivative, through the main run's own code (D).* A test switch in the main program, so the streak is read from the flow by the very lines the main run uses. Beside u and w, a copy v of the smaller waves lives in the same draw, with its own full exchange, its streak set at every stage to u's; its push from s_j is raised by the relative amount 1e-3, then 5e-4, then 0. Windows 1 and 3 (so the new start of w is tried too), j = 1 and 2, ages .5, 2, 4. Pass: with 0 the copy equals u to 1e-10; (v - u)/push equals w_j within 1%; the miss halves with the push within 20%. *In test 1 the given functions change by a tenth within one step,* so that a streak read one step late misses the 2%.
3. *The contraction:* 2 N2(u',w) against [N2(u'+dw, u'+dw) - N2(u'-dw, u'-dw)]/(2d). Pass: 1e-6 of it.
4. *The flow is untouched (B):* a run of its own before the main one, 2000 draws, step .05, seeds 101 on, to t = 40, that prints energy, stress and R22 only (no parts). Pass: within 3 joint errors of R5's draws (step .025).
5. *Closures' cut:* at full age page 3g's sums (.0339, .0124; means over a period) within .001; at .5, 1, 1.5, 2 Roswin's above within .003.
**How they came out** (30 December, `programs/logs/ret/known*.log`, `cut_*.log`): all five pass.
- *1:* at step .025, 64 000 draws: six numbers within 1.3 errors, three errors .2 to 2.0%. Not at the first go, and said so: with my first given streak (parts that swing in sign; in no log) the errors were far over 2%; I took a turning one, s_j ~ exp(2it) with two phases. Draws at step .05 lie .2 to 2% under the quadrature at .025, those at .1 up to 3%; a quadrature at their own step agrees with them (judge), so it is the step, but not of clean second order. *The quadrature uses the same step as the draws,* also for when waves enter the net; with step .00625 it moves by .3 to .9% (loss at age 2: 1.8%), beyond the draws' errors but inside the 2%.
- *2 and 3:* 64 draws: miss .02 to .33% at push 5e-4, twice that at 1e-3; contraction 1e-12.
- *4:* energy, stress, R22 off by +.6, -.5, +1.2 joint errors.
- *5:* form .205, .241, .245, .245, pairs .162, .151, .136, .131 at ages .5 to 2; sums at full age .0339 and .0124.
**One fails: no main run until the cause is found, written down, and the test passes.**

## 4. Runs
- *Main:* step .05, start .02, settling to t = 16, then six windows of 4 to t = 40. **16 000 draws, once,** in 8 parts with seeds 1 to 8, each part's log saved and pushed; nothing is added afterwards. Expected standard error at a = 2: .005.
- *Step:* 2000 more draws, seeds 9. *(Changed 30 December, no rate looked at: step .1 ran off in 7 of 32 batches of the pilot, so the pair is now .025 and .05, not .05 and .1.)* The flow runs at step .025; from each window's start the same state is also run at .05 under the same stirring *(E: normals are drawn by wave label (n1,n2,n3), for all labels that are stirred at any time in the window, at every fine half kick, before any projection. A coarse half kick's normals are the sum of those of the two fine half kicks it covers over sqrt 2, by label; then projected with the wave's k at the coarse time and used where |k|² <= 3.2 then)*. *(F, G, and changed towards the safe side after the third gate:)* **Step error = 2 |r(.05) - r(.025)| at a = 2.** That is the main run's error if the scheme's error falls only in proportion to the step; were it of second order, 4/3 would do, but known answer 1 doesn't bear that out (waves enter the net at whole steps). e uses this number. If three standard errors **of this same number** are over .015: no word. *Not covered:* the step's effect on the state at the window's start; it is in no error here. Known answer 4 sees it in strengths only (energy to about 2%, R22 to about 5%).
- *Size of the step run:* the paired error can't be foretold. A pilot of 256 draws (seed 201) prints **that error only, no rate and no change**; if three errors would come out above .015, the number is raised before the main run, to at most 6000. After that nothing is added. *Done: three errors of twice the change .0063 expected at 2000 draws; 2000 it is* (`programs/logs/ret/pilot.log`).
- *A draw that runs off* (a number that isn't finite): how many is always printed. In the step run: no word. In the main run: that run is thrown away whole, its rates unread, and made again at step .025 with 8000 draws, seeds 11 to 18; the step error is then once the change, not twice. If that runs off too: no word. No single draw is ever taken out. (At .05 none of 250 batches ran off so far, at .1 more than half.)
- **The commands are `programs/run_return.sh`, no others,** and `return_read.py main` reads only their files, checks step, seeds and number of draws, and gives the word.
- Cost: about 2 core hours together. After the carrying exam.

## 5. Outcomes, all with "looking back 2 units, this flow, this net"
| Outcome | Word | What we do |
|---|---|---|
| X22 disagrees | no word | look for the fault |
| e > .025, or the step change not resolved | "too noisy" or "step too long": nothing about the flow | return isn't used as an argument until a better way of measuring it is found |
| r near the form's | "the form's return isn't seen to be off by more than e + .03" *(C)* | nothing is placed elsewhere: a return lower by that much would still take away 40 to 70% of the form's excess of R22; the share is worked out from r and e and printed with the word |
| r near pairs' | "the form gives back more than the flow, pairs aren't seen to be off" *(C)* | fits the candidate's half about the form, not its half about pairs; whether duration or lean makes it is open |
| between the two, near neither | "the form gives back too much, pairs too little", sizes *(C)* | the signs both halves of the candidate need; not that the return makes the miss |
| above the form's or under pairs', near neither | "both too small" or "both too large", sizes | against the candidate's half with that sign |

Loss and gain are printed with the same ages and errors, beside, without a word: three parts can be off together and cancel. *Return over (- R12)* also beside, each state with its own R12, without a word; if the draws' value lies nearer the other closure than the rate does, both are said.

## 6. What it can't show
- *Cause,* and whether the candidate holds as a mechanism. All three states have their own lean (-1.77 draws, -2.04 form, -1.66 pairs), and more lean gives more return.
- *"The exact return"* without its definition: streak held, push raised, looking back 2 units.
- *The same thing in both.* The exact number keeps, draw by draw, the tie between the streak's history and the small waves' answer; a closure multiplies two averages. A difference may come from that.
- That a mean answer doesn't exist at long ages: there it is only too noisy to see (few draws carry much of the sum).
- Other nets (the next one moves energy and stress by about 3%), shears or flows. The stirring also feeds the streak itself (.030 a unit time into u2², beside the form's gain .017 and return .034).
- *Converged* in the sense of research rule 7: the limit here is .03 on a rate of .1 to .3, not 2%. The number stays a description and enters no score.
**Choices, none forced by an equation:** holding the streak; both orders of the exchange in w; which waves count as "smaller" (all others); age 2; .03 (a quarter of the closures' gap); windows from a common start; whole times; the return *per R22* as the measure; reading A; the closures' step .1; what e is made of. One program by one hand. No result enters any form.
