JUDGE REPORT  mode=DERIVATION  item="Why is the streak braked harder than the roll?" (push/two-brakes/, Ada-0101-14)  commit=bbf7cb3a
Judge: Hadwisa. [O] my own algebra or run, [R] read in committed files. Box = exact flow, 3:2:1, viscosity .04, net 20.

**VERDICT: UNSOUND as worded; nothing to freeze.** The integrals are right. The reason given for them is wrong in sign. The step from "one size, one life" to "shear alone is wrong" isn't earned, and "swirls four times too flat" misreads the box.

| Claim | Ruling |
|---|---|
| 1. The linear integrals and the table | **upheld** |
| 2. The box's row | **partly**: brakes stand; stress/energy, shape and push need correcting |
| 3a. "Shear alone can give the gap in the box" | **by the letter of the line only**: b = k, last life allowed |
| 3b. "No single life gives all five" | **upheld** for one size, equal lives, round birth |
| 3b. "So shear alone is wrong as an account of the box" | **not upheld** |
| 4. "Undo the flattening, keep the lean" | **not upheld**: a manner of speaking, against the record by size |
| 5. The by-hand reason (second path) | **refuted in the page's own model** |

## FINDINGS, most serious first
1. **DECIDES (5). The second path lowers the streak's brake.** The page says the streak makes `<v'w'>` > 0 and the shear turns that into more drag. Pressure reverses the sign of `<v'w'>`.
   - *On record already:* end_to_end.md section 2, `<vw>` = -(12/35) S g t^2 u0^2. The page's own "push" column is -`<v'w'>`/g and is positive. So `<v'w'>` < 0, and S`<v'w'>` takes drag away. My program in the wide limit at t = .5: .0277 against .0286 from 12/35 [O].
   - *Budget of the brake over the crowd's stress,* b = k, births up to S T = 4 [O; two grids agree to .001]:

   | | slope on w | its pressure | shear on the answer (second path) | its pressure | viscosity | sum |
   |---|---|---|---|---|---|---|
   | streak | 4.10 | -1.48 | **-1.33** | +.23 | -.34 | 1.180 |
   | roll | 4.10 | **-3.04** | 0 | -.05 | -.16 | .855 |

   - The second path is negative at every life I tried (-.14, -.47, -1.33 at S T = 1, 2, 4), and stays so with its own pressure added (-1.11 at 4). The ratio is above 1 *in spite of* it: pressure takes twice as much off the roll's brake as off the streak's.
   - lines.md named this risk ("if pressure undoes the second path"). The output showed it, and page, lab book and ledger still give the path as the cause.
   - "Above 1 and growing" is right as a number. The extra does go roughly as (S T)^2 (.013, .048, .159 at .5, 1, 2). Neither supports the reason.
2. **DECIDES (3b). The sentence names only this form.** Shape and stress/energy don't depend on b/k, so a wrong push number or width can't rescue one size with one life. Other freedoms can. I looked for the best mix, with weights of 0 or more, holding the streak at 1 and viscosity at .04 [O]. Targets: 1.23 +- .09, .82 +- .08, push/roll .36 +- .07, shape -.046 +- .003, stress/energy .247 +- .005.

   | allowed | largest miss, in errors | streak, roll, push/roll, shape, stress/energy |
   |---|---|---|
   | round birth, k = 1, any spread of lives | **16.8** | 1.21, 1.11, .58, -.103, .163 |
   | round birth, sizes .6 to 4, any lives | **2.5** | .99, 1.03, .24, -.055, .234 |
   | birth not round (two kinds of swirl), same sizes | **0** | 1.23, .82, .36, -.046, .247 |

   - A spread of lives doesn't rescue one size.
   - Many sizes bring shape, stress and push near together. Then the *brakes* fail, by 2.5 of their own errors: the opposite of the page's picture.
   - Swirls not born round meet all five. That is a fit with many free weights and says nothing about the flow. It does show that five numbers don't refute "shear alone".
3. **DECIDES (4, and "four times too flat"). The box's shape is a small sum of parts that stand opposite ways.** (too-round/reading.txt; around-a-streak/budget/reading.txt [R]; sums [O].) (v^2-w^2)/energy:

   | | k^2 up to 2 | k^2 above 2 | all | stress/energy, same split |
   |---|---|---|---|---|
   | free flow | +.175 | **-.300** | -.046 | not found / not found / .247 |
   | streak held, slope .25 | +.16 | **-.385** | -.082 | .34 / **.18** / .267 |
   | model, S T = 4 | | | -.322 | .293 |

   The smaller swirls of the box are about as flat as the model's, or flatter, and lean *less*. The largest stand the other way, which round-born swirls never did in my runs. So nothing shows that typical swirls must be rounded while keeping their lean. The project had this: Vivienne-0101-9 ("One number for flatness mixes sizes that stand opposite ways") and push_loop_on_paper_derivation.md finding 8.
4. **DECIDES (4). Not a deduction anyway.** "What is missing" could as well be birth not round, sizes, unequal lives, the box's preferred directions, or organised pushing. That it is "the action of like-sized swirls on each other" is a guess by naming.
5. **LIMITS (2). "About .3" for stress over energy is wrong: it is .247** (.4106/1.662, waves without (0,0,n)). The .37 on record is stress over u0^2, a third of twice the energy. With .247 the matching life is about 2.5, where streak/roll is **1.22**, below the line's 1.3, and the roll's brake .96 against .82 +- .08. So "three numbers come out near the box at once" at S T = 4 falls to two; the third is 19% off.
6. **LIMITS (2). The row mixes two flows.** Brakes, crowd stress and push come from the free flow with its living streak and roll. The shape -.061/.767 comes from a flow with both held at zero, with less than half the energy. The free flow's own shape is **-.046 +- .003**, or about 0 if the waves (0,0,n) are counted. Taken from one flow (streak held at .25, slow weight): roll's brake/stress .90, push/roll's brake .60, shape -.082, stress/energy .267. The streak's brake there isn't on record.
7. **LIMITS (2). The push conversion.** With lift-up S the neutral brake gives (.277 + .04)^2 = .100, not .11; with the measured lift-up .852 it gives .118. No conversion was needed: L_vu = .118 +- .018 is in drag20b.txt, same definition as the brakes. Over the roll's brake (.327) that is .36 +- about .07. Model 1.14: **3.2 times, not "more than three"** within errors. In the held flows the ratio is .60 at slope .25 and .45 at .75, a miss of 1.9 to 2.6. *If this conversion were wrong altogether,* 3b's first half still stands on shape against stress: at S T = 1.2 stress/energy is .150 for .247.
8. **LIMITS (1, 3a). Width and viscosity are tied.** Viscosity was kept at .04 S/k^2 while b/k changed. For swirls smaller than the box's streak the box's own viscosity counts more. Largest ratio for S T up to 4 [O]: **1.38 (k = 1), 1.24 (1.2), 1.15 (1.4), 1.06 (2).** About half of the free flow's energy lies above k^2 = 2. By the page's own line, k = 2 reads "the claim is wrong". So "can give the gap" holds for swirls as wide as the streak or wider.
9. **LIMITS. "Width .5 and .7 change no reading" is false.** At S T = 4 the streak's brake is 1.00 and 1.03, over two errors below 1.23, and the push/roll's brake is 1.43 and 1.36. The run at b/k = 2 is in out.txt and not mentioned on the page: brakes 2.09 and 1.53, far off, push/roll .305, near the box.
10. **LIMITS (1). Are the brakes comparable? Yes for the definition, less so for the state.** L = (integral of the mean answer)^-1 is the steady push per unit with the other part held at zero. That matches a weak part held steadily under steady births, and viscosity is rightly taken off. The roll held as V(z) is rightly driven: both neighbours, ride, slope on w, pressure, mirror waves cancel in the ratio. Differences: the box is nudged about a living streak, so a nudge also changes the crowd's strength at first order; the model's birth rate is fixed.
11. **LIMITS. The line is met at its edge only.** 1.3 is reached between S T = 3 and 4 of an allowed 1 to 4. The life beside the box was chosen after seeing the table (owned). No clock for the box's swirls is given.
12. MINOR. Blindness: page and lines are both in 67d45228 and no blind prediction is claimed. Right. lines.md promised 96 x 192 against 144 x 256 angles; 48 x 80 against 72 x 120 was run, unsaid, and the finer output isn't committed. I ran it: agrees within .4%.
13. MINOR. "The stress is half of what it should be" at life 1.2: .6, with .247.

## Recomputed
My program uses another grid and spacing and solves the pressure for each neighbour anew. At (64, 96) and (128, 200) angles it gives every entry of the page's table to the printed digits for S T = 1 to 4 and 6, and 8 of out2.txt within .002 (one grid there). So the row S T = 6 is converged, though the page shows that only to 4. The author's programs replay out.txt and out2.txt exactly.

| S T | streak | roll | ratio | push/roll | shape | stress/energy |
|---|---|---|---|---|---|---|
| 1.2 | 1.210 | 1.134 | 1.067 | .526 | -.086 | .150 |
| 2.5 | 1.178 | .964 | 1.223 | .924 | -.231 | .252 |
| 4 | 1.180 | .855 | 1.380 | 1.143 | -.322 | .293 |

## Choices
*Owned:* one size, b = k, equal lives, round birth, life read beside the box, roll's feeding of the streak left out. *Not owned:* viscosity tied to b/k; birth rate fixed while the streak acts; shape and brakes taken from different flows; leaving out (0,0,n); one summed number for shape; b/k = 2 run and not told; pressure left out of the reason after the computed answer was in. *Numbers:* nothing fitted enters a rule.

## WHAT THE RESULT MAY CLAIM
- "For linear swirls of one size born round, steadily and with equal lives, viscosity .04 S/k^2, a weak held streak as wide as the swirls is braked 1.05, 1.16, 1.28, 1.38 times harder than a weak held roll at lives S T = 1 to 4. In this model pressure causes it: it takes more off the roll's brake than off the streak's."
- "For swirls smaller than the streak, at the box's own viscosity, the ratio is smaller: at most 1.15 at k = 1.4 and 1.06 at k = 2."
- "No single life of such swirls gives the small box's brakes, push, summed shape and stress per energy together. Shape and stress per energy alone exclude it, whatever the width of the streak."

## WHAT IT MAY NOT CLAIM
- That the shear stretching turned-up swirls is why the streak is braked harder; "a roll has no such second path" as the cause.
- "Shear alone is wrong as an account of the box"; "shear alone can give the gap in the box" without "for swirls at least as wide as the streak, at S T near 4".
- "Three numbers near the box at once"; "about .3"; "swirls four times too flat"; "more than three times too strong" without its error and its flow.
- That something must undo the flattening and keep the lean, or that like-sized swirls do it.
- A blind prediction; a life of the box's swirls; anything for net 40, larger boxes, walls.

NOT CHECKED: the error bars of brakes, stress and shape (read only); net 40; true stress by size in the free flow (not found); whether the box's swirls are born round or how old they get; strong streaks; literature; the best mixes beyond sizes .6 to 4, lives to 8 and two kinds of swirl. `verify_logs.py` wasn't used (.txt programs, replayed directly). requirements.md: read in part.
*Slip to report:* one of my commands named a file under `buckling-sheets/held/sealed/`, which my brief forbids. The permission check refused the command; nothing of it was shown, and I didn't try again. Two readings came back too long and were cut; I didn't open the stored copies. `git status` in the checkout shows roster.md modified; not by me, I wrote only in my folder. Programs there: own.py (table), more.py (budget, mixes), conf.py (finer checks).

Ledger: change Ada-0101-14. judged: "with limits" (integrals upheld; page unsound as worded). outcome: "held in part". cause: "this form only". tested, add: "recomputed by a judge with a second program; brakes split by cause; mixes of sizes, lives and births tried." why: "shown: one size born round with one life can't give the box's summed shape and stress per energy together, whatever the width or push. Not shown: that shear alone fails. Mixed sizes miss by 2.5 errors, births that aren't round by none (a fit, no evidence)." happened: "At S T = 4 brakes 1.18 and .86 of the stress (box 1.23 +- .09, .82 +- .08), stress/energy .29 (box .247, not .3), summed shape -.32 (box -.046 free, -.08 with the streak held at zero), push over roll's brake 1.14 (box .36 +- .07 free, .60 at held slope .25). Ratio of brakes at most 1.15 and 1.06 for swirls 1.4 and 2 times smaller." taught: "The hand reason was wrong in sign: with pressure `<v'w'>` is negative and the shear takes drag off the streak; the gap comes from pressure, which cuts the roll's brake more. Check the sign of a left-out term in the output before telling it as the cause. The box's shape is a sum of opposite parts: swirls above k^2 = 2 are as flat as the model's (-.30) and lean less." Take out "must undo the flattening and keep the lean". open: "how the box's swirls are born, their sizes and ages; the streak's own brake in a held flow; net 40; why the largest waves stand the other way." proof: this report.
