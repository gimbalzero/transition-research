**Status (coordinator, 28 December 2026):** stored word for word. Question A: readings, no lined verdict (the author's own control went wrong). Question B: by lines fixed first. **AUDITED (Ortlind, [report](../../judge/push_held_trios_audit.md), whose wordings bind): upheld with limits.** Holds on one net (S5), not two; "h settles" is no decision; 1B as printed is a reading, not a verdict.

EXAMINER REPORT  mode=LINE, then EXAMINE  commit=8d2c70eb0e84e5e409ef9c476ceb261ad7180485
# Does the exchange exist without a last age where whole trios can be held? And does 1B rest on its floor? (Adelgard, 28 December 2026)
**Closure on small nets, mean shear held; no flow of the benchmark. Lines hashed 01:23:32 UTC (bc597ba3...), first march 01:24:31, no line changed.**

## Result
1. **Question A has no lined verdict: void by my own rule.** My control F1 (made-up state, two whole trios held) had to read "depends on T" and read .016 where .10 was asked. I stopped the verdict there. What follows are readings.
2. **Whole trios along the stream are held in solved states, mostly without effect.** What is held is the spanwise velocity of waves without variation across the span. Three such legs exchange exactly nothing. In those cells the exchange needs no last age at all (change 0 to 7e-9).
3. **But a held trio that does exchange occurs in solved states too:** two nets, 6 motions, nu .005. There an *in-plane* motion of (2,0) (in one net also of (1,0)) is held beside the spanwise ones. The exchange then swings with the last age. On S5 it goes on without weakening to the last age run, at two steps: .1% of the whole, .5% in the worst wave. On S2 it is 1 to 2% and 4 to 7%, but its late course isn't converged: at half step the in-plane legs die by 4T. **So "a solved state's exchange needs no last age" isn't true as an exact sentence.** As a sentence "to within 1%" it holds on one of the two nets, not surely on the other.
4. **h with a held partner:** settles if the partner varies along the stream, because the main flow mixes its phases over the heights (tail about a^-1/2). It grows without end if the partner doesn't vary along the stream. Seen in a made-up state only.
5. **Question B: 1B as programmed: no decision, right at the line.** Doubling the floor moves the settled exchange by .050 and .051 (.049 at half step) where .05 is the line. **1B as printed is above the line** (.066). Halving moves it by .4 to 1.6% only.
6. **A steady state exists with 1B in all four cells tried, and the memory ends in each,** also in the one where the cap leaves an exchanging trio held. Its state differs from the cap's by 3 to 4%.

## 1. Question A: the cells
Residual <= 1e-5 at the age of solving, every R possible, energy per trio <= 1e-14, total stirring .3, one start. S1: unit (.5,1); S2: (.3,1.2); S5: (.25,1.5) without (3,0). S1 and S2 hold (1,0), (2,0), (3,0) and slanted waves. T = 8 longest lifetimes, 16 if a wave is held. cT, cW: largest departure of the exchange over [2T,4T], all waves and worst wave.

| net, nu, motions | held at 4T | whole trio held | does it exchange? | cT, cW |
|---|---|---|---|---|
| S1 .005, 4 and 5 | none | no | - | 0, 0 |
| S2 .005, 4 | (1,0) (2,0) (3,0), spanwise | yes, two | **no, exactly** | 0, 0 (also to 8T) |
| S2 .005, 5 | the same | yes, two | no | 2e-9, 7e-9 |
| **S2 .005, 6** | the same + **in-plane (1,0), (2,0)**, slanted (1,1) for a time | yes | **yes** | **.016, .059** |
| - half step | the same to 2T; in-plane ones gone by 4T | yes, then no | yes, then no | .011, .039 |
| - second program, over T to 2T | as mine at 2T | yes | yes | .020, .070 (mine there .016, .049) |
| **S5 .005, 6** | (1,0) spanwise, **(2,0) both kinds**, slanted (2,1) | yes | **yes** | **.0012, .0052** |
| - half step | the same | yes | yes | .0012, .0053 |
| S1, S2 .002, 5 | none | no | - | 0, 0 |
| N1, N2 .005, 5; N1 .002, 6 (known cells) | (1,0), spanwise | no | - | 0, 0 |
- *Against the lines, if the control had passed:* S2 with 6 motions lies between them (no decision). All others read INDEPENDENT, S5 included: its swing is real but below my line.
- *S5 is the cleaner case.* The swing is the same over T to 2T and 2T to 4T and at both steps, at a frequency of .30. The trio is (1,0) + (1,0) = (2,0), two spanwise legs carried by one in-plane leg.
- *S2, 6 motions, is not converged in its late course.* The state solved at age 29 has residual .0011, .0035, .0026 when marched to T, 2T, 4T. Solved anew at T it moves by .45% (worst wave 1%, residual 4e-4). At 2T it didn't get below 1.3e-3 in 10 rounds; I don't claim that no steady state exists (my line asks for 100 rounds, two starts and real time). To 8T the total change falls to .007, the worst wave stays at .065. The two programs agree to .15% at age 47 and differ by 2% (worst wave 7%) at age 94, 3% (9%) at 187.
- *How it begins:* the late in-plane growth of (3,0) rises with motions: -.95 (4), -.02 (5). With 6 the in-plane motions of (2,0) and (3,0) are up at T, that of (1,0) at 2T. **More motions lead towards the bad case,** as in push/solved-averages. With 7 no state was found in the time (residual .74): no statement.
- *Quick looks* (residual <= 1e-3): S3 (S1's waves on unit (.25,1)) with 4 and 5 motions, S5 with 4: spanwise legs held only. A net with (3,+-1) at unit (.3,.8): none.

## 2. By hand
- *Why three spanwise legs exchange nothing.* Without variation across the span, u.grad w' with u = (0,0,w) is w d/dz w' = 0. The same product feeds nothing into the plane. So among such waves the spanwise velocity is a dye: a trio needs an in-plane leg to exchange. In the programs: coefficients 0, against .5 to 1.5 for "in-plane carries spanwise".
- *Why the main flow doesn't feed it.* Spanwise motion takes nothing from the shear, so L alone kills it. It is held by h alone, whose sign is free. This is Heilwig's (1,0), now with its kind named.
- *Three held legs* x exp(-iwa) give the exchange a part exp(-i(w_k - w_p - w_q)a). With a mismatch it swings by rate/mismatch and has only a mean, no limit; without one it grows as T. F1 and S5 swing. With main flow and memory taken away (nothing swings) F1's state departs by .14, then .24, worst wave .36, then .43: the reading does see a dependence.
- *Partner in h.* The factor a U' exp(ik_x U a) is a height derivative of exp(ik_x U a)/(ik_x), so it can be moved onto smooth functions. What is left mixes, slowest at the centre line, a^-1/2. For k_x = 0 nothing mixes and the factor a stays.

## 3. h with a held partner
- Solved, S2, 4 motions: h departs over T-2T, 2T-4T, 4T-8T by .056, .055, .041 in the worst wave (0,2); size unchanged (4.8). By the letter just over my .05 for "settles", so *no decision by the line*, but no growth. In waves (1,0), (2,0), (3,0): 2e-8 or less. S5: .05 to .07.
- Made-up, (0,1) held by an added growth: |h| on (1,0) goes 4, 8, 46, 170 at T, 2T, 4T, 8T. Then nearly every wave is held and the exchange changes by .28 (worst .75) at the last doubling. **A held wave with k_x = 0 would be the truly bad case.** I found none in a solved state, but one look at S2, 6 motions, at age 376 (state not solved to the line) showed (0,1) still up.
- **The height grid fails here (matters for earlier work).** Late swings are finer than its points (by count from age 25 or so in N1 with 5 motions), and h gets a false wobble: in F1 .17 to .19 in the waves along the stream over 2T-4T, with 192 points .004 to .006. I project the swings exactly on the grid's polynomials: 48 points then agree with 192 to 4e-13. Heilwig's three held cells, done again so, stand unchanged (survivors .069, .027, .061).

## 4. Controls
| | must | reads |
|---|---|---|
| F1 made-up II, S1, 4 motions, (1,0), (2,0), (3,0) given growth 1 | depend | .0034, .016; to 8T .005, .026: **wrong** |
| F2 made-up II, N1, .002 | .1607, .3119 | .1607, .3119 |
| memory and cap off, solved R, 7 cells | be independent | 0, 0 |

**Was F1 wrong because its trios exchange nothing? No.** In F1 the in-plane part of (1,0) is held (.086) and carries spanwise (2,0) and (3,0), so the trio does exchange, at 4e-4 of the whole per unit of time. But growth 1 is too little to hold the in-plane parts of (2,0) and (3,0), and what is left swings. I had taken "held" for "matters". *After the fact, no line:* with growth 3 all in-plane parts are held, and the reading gives .039, .16, then .054, .25 to 8T: DEPENDS. So the reading isn't blind; my made-up state was.

## 5. Question B: 1B, floor as given, halved, doubled
Each solved anew. dX: change of the exchange, all waves (worst wave), against floor x 1.
| cell | floor x .5 | floor x 2 | x 2, R held | 1B x 1 against the cap: exchange, R, energy |
|---|---|---|---|---|
| N1 .005, 5 | .013 (.016) | **.0504** (.066); half step **.0487** | .048 | .040, .037, -3 to -4% |
| N2 .005, 5 | .004 (.005) | .031 (.039) | .052 | .027, .026, -2 to -3% |
| N1 .002, 6 | .009 (.014) | **.0512** (.074); half step **.0487** | .059 | .037, .033, -3% |
| S2 .005, 6 (extra) | not run | not run | - | .036, .039, -3 to -4% |

- *Line:* above .05 in any cell = rests on the floor; <= .02 (worst wave <= .05) in all = doesn't. **As programmed: NO DECISION.** Two cells stand at .0504 and .0512, and at half step both at .0487: the step decides on which side they fall. Not "doesn't rest on it" either, since .05 is far above .02.
- *Lopsided:* halved, the rule leaves the slowest motion of most waves alone (growth with and without it equal). Doubled, it acts on the slowest motion of every wave and shortens lifetimes by 5 to 25%.
- **Which 1B:** I programmed the author's programs (clock dD/da = -hq D/2, no viscosity in the floor's partners), as my lines say ("as in its floor.py"). The page prints -hq D and has viscosity there. I learned of the difference from Ada at 03:28, after my numbers. The printed form, run then as a reading by the same line: N1 .005: x .5 **.016**, x 2 **.066** (worst wave .087; half step .064); N2 .005: .006 and .044 (.055). At floor x 1 the two forms' exchanges differ by .003 and .002. Both have steady states and end. N1 .002 not run as printed.
- *End:* residual <= 1e-5, exchange moves by 1e-12 or less from T to 4T, all growths of L - h - m at -.24 or lower at floor x 1. The outer answer never ran away. In S2, 6 motions, 1B removes the held trio altogether.
- Told by Ada from a judge's ruling, not checked by me: where 1B acts its late rate is exactly the floor, on about three quarters of motions. That fits how much doubling matters.

## 6. Verdicts
| Form | Verdict | What broke |
|---|---|---|
| Cap: "a solved state's exchange needs no last age" | **no lined verdict (control wrong).** Reading: exact where only spanwise legs are held; contradicted as an exact sentence by two nets | "a trio always has a dead leg" |
| Cap, same, "to within 1%" | NO DECISION (S2, 6 motions) | - |
| 1B: has a steady state, ends its memory | holds in 4 of 4 cells, 3 nets | - |
| 1B: free of a chosen number | programs' form: NO DECISION, at the line. Printed form: above the line in one cell at both steps: FORM DEAD as a form without chosen numbers, if my line is taken to cover it (it was written for the programs' form) | "the floor doesn't matter once settled" |

Core not hit in either. Worth another look: the cap if a net with 7 or more motions can be solved; 1B if its floor were derived instead of assumed.

## 7. What small nets can't say
Whether the swing survives many waves: a continuous sum over trios with different mismatches can cancel it, a net can't show that. Whether the in-plane hold stays with more motions (nothing converged in motions). Anything on a real mean flow, a thin wall layer or high speed. Main flow held, one stirring.

## 8. Not done, slips
- Lined but not run: .001; .002 with 6 motions on S1, S2; 3 motions; second start; heights doubled in S2 with 6 motions; S3 only as quick looks; half step for the cells with exchange exactly 0; real time with whole history (its age of 200 is out of reach). S5 wasn't in the lines: added while searching. For cells solved with `cellF.py` "solved anew at T, 2T, 4T" was replaced by the residual there.
- Printed 1B: N2 floor x .5 ran with a longer last age than x 1 (harmless, both ended).
- For about 3 minutes four of my processes ran, and two early ones without the one-thread setting; twice a short third one. S1 with 4 motions used the old height grid (nothing held there).
- Solves: about 900 marches. Row guard asked first: clear for .02, .005, .002, .0002. Nothing refused, no closed file opened, nothing changed outside my folder on purpose (the guard call may have left a Python cache in the worktree's tools/, ignored by git).
- I learned at 01:47 from Ada of another audit's finding on spanwise legs; my S2 cell had shown the held trio at 01:41, its kind I read afterwards.
- **Files:** `lines.md`, `times.log`, `prog/` (`mine.py` marches, `own.py` second program, `cellA.py`, `cellF.py`, `look.py`, `kinds.py`, `f1.py`, `f3.py`, `cellB.py`), `logs/`.
