JUDGE REPORT  mode=GATE  item=push/strong-shear-test/plan.md  commit=c6aced4f  (Osgood)

**VERDICT: GO WITH CONDITIONS** (FROZEN WITH LIMITS once 1 to 9 are committed in the plan, before the first S tau0 = 8 draw). The problem is well posed and the main line can kill. As written, one of the two required forms is wrong at second order, E isn't fully defined, and four controls can wipe out a clear miss.

## What I found
1. **Problem and equations [limits].** Well posed: linear answer of a flow kept on course by a force that doesn't feel the nudge. My own program (`mine2.py`; one pair, S = 4, nu .02, a gain, age .6) against (3) to (8) with B_q + g'/g: miss 2e-8 and 2e-9; without g'/g .02 and .82. "The nudge bends the partners too" agrees with (3) to (8): leave b.grad v out of the exact side and the miss is .44 and .87.
2. **C_q = G_q R_q is wrong here [decides].** G_q is the answer to a nudge and doesn't feel the gain; the partners do. As written the second-order miss is .055. With C_q(t,r) = [g(t)/g(r)] G_q(t,r) R_q(r) it is 3e-7 (`nog.py`, `weakfull.py`).
3. **0/0 [minor].** k = (1,0,1) is itself a partner, so m = 0 occurs. The exact contribution of that pair is zero (1e-9), also when a zero wave is nudged.
4. **E [decides].** "Noise's upward push taken off" isn't a rule.
5. **The lines** were chosen after a neighbour gave .68 and .29. Acceptable: they are round, and .29 would have been "no decision". It must be said.
6. **Controls [decides].** C1 can cancel a miss of .7 because 13 pairs gave 1.2. C2 cancels by a hair's breadth. C4 cancels a miss that only grows after 1.5 tau0, which is the author's own first prediction. C3: if two exact answers with the same pair averages differ by D, a rule misses one of them by D/2; so .25 proves only .125. And the form is built for Gaussian partners, so C3 can't excuse a miss on them.
7. **No control for strength [decides].** If the form misses as badly at S = 0, shear isn't the cause.
8. **"17 others" [limits].** With C_q given, "partners full or linear" is no switch, so the count is wrong there. The fixed-place form has no equation anywhere.
9. **Draws: enough. Net: the weak spot [decides].** Another wave, k = (1,1,1), S = 8, 40 pairs of partners, held (`noise.py`, `noiseL.py`): noise scaled to 200 pairs is .03 to .07 (from 4 and 8 pairs of draws, so rough). Halving the step from 160 changes nothing. Single pairs, 24³ against 40³, rms: .04 at age .75, .11 at 1, .17 at 1.25, .37 at 1.5, .44 at 2; 32³ against 40³: .16 at 2. Means of 4 pairs differ by .28 at age 2; whether that averages away isn't known. Known answer 4 ("mean within .05 on 20 pairs") would probably fail by scatter alone. 16³ is of no use at this shear.
10. **Known answers [decides].** None tests S and Z with full answers.
11. **Cap [limits].** The start spectrum of the extra field is a free choice, and an average read on paths isn't the form's R_k(t). A bound handed over exactly can show that a cap does *not* help; it can't show that the form's own cap does.
12. **Cost [limits].** `truth.py` stores all partner fields: about 4.7 GB for 10 draws at 32³ and 150 steps; two of my runs died of this. By my count (not timed) all choices at all S don't fit 25 minutes.

## Conditions, in exact words
1. "C_q = G_q R_q is run as C_q(t,r) = [g(t)/g(r)] G_q(t,r) R_q(r) for t >= r. A pair with m = 0 contributes nothing; the zero wave moves by exp(-A t) and has no scattered part."
2. "E is read at ages .25, .375, ... 2 tau0; stretch is the largest singular value of the real part. *Plain* reading: from all pairs. *Two-half* reading: age and the two directions of the largest miss are picked on one half of the pairs and read on the other, then swapped, and averaged. Lower end of E: two-half miss over plain exact peak. Upper end: plain miss over two-half exact peak. Ends are the 2.5% and 97.5% points of 2000 redraws of (v, -v) pairs within each half. The bar is half the distance between the ends."
3. "20 pairs are run at 24³ and 32³ with the same draws. The 95% upper end of the mean difference, over the exact peak, is the net error; it is printed apart and must not change the word when E's ends are moved by it either way. Ages where it exceeds .15 don't count." This replaces "mean within .05".
4. "The strong-shear word needs E at S = 0, same strength, upper end <= .25. Otherwise a miss is called: 'misses at this strength; shear not shown to be the cause'."
5. "C0 to C3 never change the main word; each adds its own sentence. C4 may cancel only 'not killed here', never a miss. C3's sentence needs a lower end >= .5 for the difference of the two exact answers over the exact peak: 'No rule that sees only pair averages comes within .25 of both kinds of partners.'"
6. "Fat tails: an age stops counting, with all later ones, if leaving out the two strongest of 200 pairs moves the mean by more than .1 of the exact peak, or if the two halves differ there by more than twice the bar of their difference. If less than 1 tau0 is left: no decision. A draw is rerun at half the step if its stretch exceeds 5 or isn't finite, until two steps agree within .01; the number of reruns is printed."
7. "tau0 is the first crossing of 1/e, straight line between ages .05 apart, from one S = 0 run of 100 pairs with a committed seed. tau0, S and strength are committed before the first draw with shear at this wave."
8. "The form program must first give the reference case below to .001, all entries, both averages."
9. "Beside every word stands: 'The lines .5 and .25 are our choice, made after a neighbouring case had been seen.'"

**Reference case** (`full.py`, my own full solve; its second-order part agrees with the exact one to 3e-7; last step refinement moved 2e-6). S = 2, nu = .05, partners ±(0,1,1), ±(1,-1,0), each start average .5 P_q, g = exp(-.4 t²), k = (1,1,1), born at 0, read at age 1; waves |n_i| <= 1 solved, beyond linear, printed choice. Rows of G:
- C given: (.29671 -.17883 -.11788), (-.07145 .12798 -.05653), (-.36816 .30681 .06135)
- C = [g/g] G R: (.31577 -.18819 -.12758), (-.07442 .14163 -.06721), (-.39019 .32982 .06037)

## Must, may, cut
**Must before the first draw:** 1 to 9, known answers, programs and seeds committed. **Must beside it:** S = 0 for form and exact, net check, C3. **May:** C1.
**Cut, in this order:** cap and its field; S tau0 = 1, 2, 4 and k = (0,0,1); C0; C2; ages to 3 tau0; the other choices (later, on the saved exact answers, they are hints). Form at 20 against 40 ages instead of 40 against 80, if within .05. My estimate of what remains, partly counted: 90 to 110 minutes on 4 cores.

## Allowed sentences
- **Miss (lower ends >= .5, condition 4 met):** "On 40 given partner pairs, at one strength and one wave, the answer equation (3) to (8) as printed, without cap, misses the exact average answer at S tau0 = 8 by at least half its largest stretch. As a general rule for strong shear this choice is dead." One clear counterexample is enough for that. *Not:* that the form with cap, another choice, the "meets twice" idea, or a flow with its own partners fails; nothing about walls.
- **Upper ends <= .25:** "Not killed here: one wave, one shear, one strength, given partners, up to age 2 tau0." *Not:* right, bounded, supported, good at walls.
- **Anything else:** "No decision", with the reason. No leaning either way.
- **Cap, if run anyway:** lower end >= .5: "Even a bound handed the exact average doesn't save it here." Otherwise: "Nothing follows for the form's own cap."

## Not checked
The decisive setting, and S tau0 = 4 at that wave (not run, as told). `truth.py` beyond reading it and using it; its log for second order isn't in the folder. The net's systematic error over many pairs. C1 to C3 programs (don't exist yet). The other choices. Cost of the form in C. Kaneda's constant, novelty, section 9 of the plan.
**An incident:** the shared disk was full at about 03:16 to 03:18 UTC. One of my files, the 32³ case (k = (1,1,1), S = 8), was cut short (248 of 324 numbers) and its log was empty. I deleted it and reran the whole case; every 32³ number here is from the rerun. All my other result files have their full length. The 40³ file was rewritten whole after those minutes. Two earlier runs of mine ran out of memory and were killed; the kernel log names only my own two processes. Nothing was refused. Repository unchanged.
