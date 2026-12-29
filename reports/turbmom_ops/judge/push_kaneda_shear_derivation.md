JUDGE REPORT  mode=DERIVATION (section 2), AUDIT (section 3), GATE (plan R3)  item=push/kaneda-shear (Aldona)  commit=2d5df3b1cf16ee8fd20a13db9db9bb6d2749b62d
**VERDICT: section 2 SOUND WITH LIMITS. Section 3 UPHELD WITH LIMITS. R3: CLEARED WITH CONDITIONS (7).**
The main equation (a), the settled runs and the program stand up to a second hand. The summed equation (c) isn't exact as printed. "Possible averages" is shown only for same-time averages of single waves. R3 can't decide what its question says it decides.
How each was checked: H = by hand, O = own program, R = their program rerun, L = their log read.

## Claims
**1. Fast partners. (a), (b) SOUND; (c) NOT SOUND as printed [decides for (c)]**
- (a), (b): each step followed (H): the particle's frame, no drift from <(u.grad)u>, the path term zero because D q = 0, uniform ride zero. Conditions the page leaves out: partners are imposed, alike everywhere and random in the Gaussian sense, and don't react to the nudge. "Nothing is assumed" is too strong.
- (c): the sum over m leaves a piece *along m* that (5)'s projected h_m drops (H). It vanishes under P_k only for the unbent piece. Exactly, h_m has [m+q - 2m (m+q).q/m²] q^T where (5) has (P_m q)(P_m q)^T. On random pieces (O) the part across m agrees to 1e-15; the part along m is missed.
- Test on their own exact equation with two partner pairs (d .004):

| net | S 0, (c) as printed | S 0, with the part along m | S 1, as printed | S 1, with it |
|---|---|---|---|---|
| 3 | 3.4e-5 | 4e-7 | 2.2e-5 | 1.4e-7 |
| 4 | 3.4e-5 | 1e-8 | 2.2e-5 | 4e-9 |

  So the miss isn't the net's edge. On the page's 26 symmetric partners the term is tiny, which is why `fast.log` didn't show it. "Known answers met: (c) holds", and (c) in the lab entry, need the correction. f_m is right.
**2. No listed way exact; two demands exclude each other. SOUND**
- H: without shear and viscosity every way that keeps B as in (8) falls back to dG/dt = -h_k G, while (a) has the loss of the wave where the piece is. That covers all ways on record with B as in (8). Forgetting put into B fails by its feeding (H; L: .5 to 4%).
- [limits] It shows only that *this* case forces none. Another exact case might.
- [limits] R1's own line (net and step within .001) is missed by both cells whose net was checked: .0012 and .0093. "Met only for the weaker cells" is wrong. Shear 2 and age 2 were dropped after they blew up; the page says "step too long", not that the range shrank.
**3. Hand results**
- Weak exchange, right at leading order: **SOUND** (H), and now shown. Own draws with shared noise, weak cell: exchange shifts energy by -.00120 +- .00002 and <u1u2> by +.000287 +- .000012. The form (O): -.00118 and +.00028.
- Unstirred swirl keeps a possible same-time average at leading order: SOUND (H), if it was never stirred. "Any shear" needs the exchange weak against all losses.
- "At the next order ... as it must", "wrong at the first correction": argued in words, no order counted on the page. Plausible, not shown.
- Uniform ride, no shear, energy sum: SOUND (H; energy sum 1e-11, L).
**4. Pairs from one particle. First half SOUND, second half NOT SOUND [decides for 2.4]**
- They contain (a) exactly for imposed fast partners (H).
- "Every gap closes there together" fails. Three memories multiplied is still there; it comes from random couplings, which nothing forces. By the audit at 477655bd, that form in a small flat flow leaves unstirred swirls about 30% short of energy against 6% for ordinary pairs, since the particle's own speed is counted as forgetting. The page must point to that.
**5. No average below zero, settled. UPHELD WITH LIMITS**
- *Second hand:* own solver typed from (3) to (8), other time scheme, no shared table. S 1, step .05, t 15: energy 3.1073, <u1u2> -.7266 (theirs 3.1084, -.7268). S 1/3: 1.8937 (1.8940). Lowest never below zero. **The program equals the page's equations.**
- Another start (.3 for .02) leads to the same state; steady to t = 30 at 3.10 (O). The page has one start only.
- [limits] **Only same-time averages of one wave were tested.** With C = G R, the bound next-form's cap enforces, R(t) - G R(s) G^T not below zero, is broken in the settled state: -.0072 of 2E at S 1 (longest streak, age .3, 9% of that wave's energy; steps .05 and .1 alike), -.0009 at S 1/3 (O). It follows by hand: at small age it is -age (L R + R L^T), negative wherever shear feeds a streak faster than viscosity drains it. This is no exact demand on path-read averages wave by wave, so it is no stop. The sum over all waves, which is exact, holds (O). But "possible averages" without "same-time" isn't shown.
- [limits] *Does it say anything with stirring?* Something, not much. At S 1/3 the shear gives about 8% of the input, the stirring the rest; at S 1 about half. Stirred waves are pushed up in all directions. At S 1, 8 to 13 of about 73 waves hold less than .001 of 2E, so they could never meet the stopping line. The unstirred waves and S 1 are the real test, and nothing went below zero there.
- Lines followed: yes for half step, age, net and linear bent swirls. The extended run is what "can't tell" asks for: fair. Replaced weak cell: declared, its reason lies in the draws alone; that nothing had been compared rests on the author's word.
- [limits] The weak control has no teeth: without any exchange the answer is 1.003 and 1.028 of the draws, inside the same line.
- [limits] "Total energy" is used two ways: -.00189, -.0054, -.0191 are over 2E, "-.0010" at S 2 is over E (-.0005 over 2E). The line doesn't say which.
**6. Stress and energy against draws. Numbers UPHELD WITH LIMITS; "sits elsewhere" NOT UPHELD as worded**
- [limits] Their draws add the whole kick after each step, so energy is too high: 1.0% at S 0 and 1/3, about 2% in the weak cell (R with half kicks; own draws 1.959 at S 1/3, 2.948 at S 1). "The draws' own error is .2 to .6%" leaves this out. Energy becomes about .98, .97, 1.07; stress .93 and 1.11. In the weak cell the ".990" was the draws' error, not the form's.
- Settled for long (draws t 25 to 40, form to 30): 1.06 and 1.10 at S 1. The page's ranges stand within about 1%. The larger net wasn't redone.
- [limits] The .3% (O: .3%) is for *one* choice, linear bent swirls. Forgetting put into B, also on the page's list, moves energy by +2.3% and stress by +3.4% at S 1, and by .9 and 3.6% at 1/3 (O, step .1). C = G R and the three memories weren't varied.
- [limits] Partners that lead out of the net are kept in the loss, though their bent swirl is dropped. Without them S 1 is 1.004 and 1.018 (L): the whole miss is as large as this definition. At S 0 it goes from .97 to .94 (O). So the miss at S 1 can't be laid on Kaneda's step.
- [minor] "Waves that vary along the flow are within 5%" holds for their sum only; (1,0,0) is 8.5% off in u2².

## Choices (2.2, rule 11)
- Missing: the second-order *rate* used at all ages, h acting on G at the present time; trios at the start dropped; partners' full or linear answers in S and Z; the answer inside j; label at the earlier time; partners leading out of the net (moves energy 3 to 6%, stress 8%); a net where waves come in empty and leave with their energy.
- Called forced and isn't: "read on nudged paths" rests on C = G R, which the same table calls a gap. No number is fitted and I saw no choice made by a result.

## R3
- Pilot logs agree with lines.md (L), and the lines were pushed before it. The form hasn't been run; nor did I run it.
- **It doesn't decide its question [decides].** 44 and 66% of the gain leaves over the edge, and the level moves with the net (viscosity .01: 1.49, 1.10, 1.04; .02: 1.12, 1.13, 1.39). The edge is a drain that no fluid and no wall has. So a stop says "not on these nets"; "it can't be carried to walls" doesn't follow. The author's wording of a pass is right, with "same-time" added.
- Outcomes: a stop takes away the only settled evidence without stirring; a pass allows no word on walls or closeness. Dying out or running off has no verdict, only "goes to Ada".
- The rejection of .03 is defensible, but "many draws die out" is in no log and not in the rule.
**CLEARED WITH CONDITIONS**, all written into lines.md before the form runs:
1. The question reads "on these nets"; no conclusion about walls from either outcome.
2. "Total energy" is defined (E or 2E), and is the same in line, program and page.
3. Fixed: partners leading out kept or not in the deciding run, the other run beside it; run length; whether linear bent swirls are run.
4. The form's program prints gain, viscous loss and carried out; this version is committed first and meets the balance. It doesn't print them now.
5. A stop or pass is worded only if both nets agree; the share carried out stands beside each.
6. The word is "same-time averages"; the two-time bound is printed beside it, without a line.
7. Draws also at half step; form and draws compared over the same late stretch, with step error beside scatter.

## May be said
- "For imposed partners that forget at once, (a) and (b) are exact at any strength and uniform shear. No way on our list is exact there, so this case forces none; it can't be met together with Kaneda's theory without shear."
- "At weak exchange the form is right at leading order; own draws confirm it in one cell."
- "On small stirred nets, settled at shear 1/3 and 1, no wave's same-time average is below zero, by two programs; half step, longer memory and larger net by the author's."
- "Stress is about 7 to 10% low at shear 1/3 and 10 to 16% high at shear 1 on these nets; moving bent swirls linearly changes energy by .3%."
## May not be said
- That (c) is exact as printed; that nothing is assumed; that averages in general, or two-time averages, stay possible.
- That pairs from one particle close the gaps; that the miss sits in Kaneda's step or isn't in the open choices.
- That a pass or stop of R3 says anything on walls, on a fluid at that viscosity, or without a net's edge.
## Not checked
Larger net, half step and memory 1.5 by own program; shear 2; next-order statements of claim 3; page's prior-art line (from memory there too); replay of `fast.py` as a whole and of `settle.cpp`; whether R3's form settles. About 1.4 core hours. Nothing refused, no closed file opened, repository unchanged. Programs and logs: this folder (own.cpp, own2.cpp, mydraws.cpp, d_half.cpp, c_check.py, algebra2.py).
