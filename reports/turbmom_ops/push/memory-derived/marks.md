# Marks: a derived law for the memory of three swirls under shear
EXAMINER REPORT  mode=LINE  commit=d8825d7. Lothar, 2026-12-26. Written for a class of laws, before any card. No program was run; only arithmetic on committed numbers.

**Known to me beforehand, so not blind:** every number in the brief and the ten pages it rests on; Kaneda's Ko 1.72; the skewness mark (`pieces.md`); form 1c's own box numbers (`judge/small_box_part1.md`); and, met while looking up marks, parts of `pieces.md`, `theory_book/README.md` and Ansgar's card, measured energy shares and -uv/k of uniform shear among them (unused here). Two word searches I ran over the folder weren't fenced off from all closed files; no line and no file name from one was shown. I don't know the law, nor any number of it.
**Words.** *Law*: what the card proposes. *Memory*: how the average of three swirls depends on age. *Pass, kill, between, no answer*: as in `ideas/round_4/marks.md` ("R4"). *C1, C2*: momentum and direction in small swirls in weak shear; *Sigma* = C1 + C2. *t_N* = (e k²)^(-1/3).
**Kept from R4 unchanged:** section 0 (what a card hands in); 1.1, 1.3 to 1.7, 1.12; pass and kill numbers of 2.1 to 2.3; section 5. **No answer here:** 1.8 to 1.11 and section 3 (no wall; the card says in words what it would need there), 2.4 and 2.5 (no exact partner may be run). **Added:** all below. **Verdicts.** A kill ends the form as written. The claim dies only by an exact result against the claim itself, or three forms built differently failing for one reason. No line moves after a number.
## 1. Exact demands, on made-up waves
**Setting.** One net of 3 waves and one of 6, with their opposites; random complex strengths, no symmetry, 5 draws. Main flows: straining, turning, plane shear, plane shear with frame rotation of +S/2 and -S/2. S t = 0.5, 2, 10. Tolerance is relative to the largest single term. A case with every term zero doesn't count. The tester rederives 1a, 1c, 1e from the law's words, not from its algebra.

| # | Demand; what is computed | Pass | Must fail; must hold |
|---|---|---|---|
| 1a | **No exchange** (B): coupling between swirls set to zero, then pairs *and* trios are followed. Both must move by exact linear motion alone; no loss is left over | 1e-8, or falling with the step at the method's order | a fading rate that contains the size of S; matrix exponentials wave by wave |
| 1b | **Uniform carrying** (C, R4 1.3): add a uniform velocity; then fixed energy at swirls 30 and 300 times larger | 1e-10; effect falls at least tenfold | loss of k times total velocity; exact equations |
| 1c | **Large slow partner** (C): a Gaussian, very slow, uniform gradient of strength a, counted (i) as main flow and averaged over draws, (ii) in the pair averages. Change of the hand-down and of the pairs, to second order in a, straining and turning apart | (i) - (ii), per unit a², at least halves when a² is quartered, and ends under 2% of the effect | the same without the half-sigma'' term (error stays: 0.28 in the judge's small closure); the judge's full set of terms (0.0031, then 0.0008) |
| 1d | **Energy** (D, R4 1.4): sum over the three legs, each trio alone, sheared state included; pressure's part of the main-flow terms sums to zero over directions | 1e-10 | a different memory for each leg; exact equations on a cut net |
| 1e | **Possible averages** (D, R4 1.5): lowest eigenvalue of every pair average, against the start, over all S t | no lower than -1e-8 | no loss at all (known: -0.12, with given stirrers); averages over real draws |
| 1f | **Turning of the axes** (G, R4 1.6): flow, waves and frame rotation turned together; mirrored; and the same flow described in rotating axes with Coriolis | 1e-10 | fading by the size of the whole velocity gradient in the rotating axes; exact equations |
| 1g | **Early time, no exchange** (F): k^(-5/3), endless range: C1 = (2/9) Ko t/t_N, C2 = (8/45) Ko t/t_N; over all sizes d(-uv)/dt = (4/15) S K | 1% | pressure left out of the shear's action; exact linear motion |
| 1h | **Early time, exchange on**: round start, shear switched on at t = 0. (i) The first slope of -uv is still that of 1g. (ii) The first rate of change of the trio average, in proportion to S, is exact linear motion of the round trio average and nothing else | (i) 1%; (ii) 1e-8 | a memory that jumps to its sheared value at t = 0; exact equations |
| 1i | **No hidden number** (A, R4 1.1): numbers and assumptions counted by the tester | none beyond the card's list | |

**Why 1h holds** (mine, unjudged; to be rederived first): at t = 0 every average is round, so swirl-on-swirl can't yet give -uv, nor any lopsided push on a trio. New shear effects in the fading can enter the trio average only from S t² on.
**Misses.** 1a, 1b, 1d, 1f, 1g: kill of the form. 1i: kill of "derived". 1h: kill of a form that says it holds from a start; *no answer* for one that says "settled shear only", which then has no answer in 2.1 either. 1e: kill if the card says averages stay possible; no kill if it says they may not. If it is silent, that is the one repair.
**1c is no stop.** A miss reads "demand C unmet": the law can't go to a judge as an answer to question 2, but section 2 is still computed for question 1. If the claim *is* "large swirls act as main flow", a miss outside the law's own approximations hits the claim. **When a claim is hit:** 1a, if the claim is that shear itself, without swirls, makes trios forget. 1b, 1d: if it needs them broken.
## 2. Weak shear
**Bench:** `judge/shear_and_memory_eighth_examine.md`: first order in S, S = 0.5, S t = 2 (t = 4), its energy, sizes and viscosity, its stirring *size* held. Two settings, both always: **A** stirring kept on, **B** stirring stopped when the shear starts. The simulation's stirring isn't known, so neither is "the right one".
**Controls first.** Form 1c's fading returns 0.245/0.133 in A and 0.385/0.052 in B, within 2%. Kaneda's memory in the endless range, held: -0.21, 0.58 within 3%; changed, as printed: -0.120 and 0.009 within the paper's errors. 1g within 1%. A control that misses: no decision for anything in 2 to 4. Two grids and two steps within 2%.

| # | Quantity | Pass | Kill | Otherwise |
|---|---|---|---|---|
| 2.1 | C1 at S t = 2 | 0.44 to 0.76 in A **and** B | outside 0.28 to 0.92 in A **and** B, same side | no decision |
| 2.2 | C2 at S t = 2 | 0.12 to 0.28 in A **and** B | outside 0.04 to 0.36 in A **and** B, same side | no decision |
| 2.3 | Sigma | reported against 0.56 to 1.04 (sum of the pass lines); simulations 0.76 to 0.81 | none | |
| 2.4 | Settled (S 25 times weaker) | reported: finite, and what happens to C2 | none: nothing measured has this setting | |

**What this respects.** "Both settings" is there because stirring moves C1 by 0.14 and C2 by 0.08 for form 1c. ±0.16 is scatter between shells of one field, not the error of a mean (that is about 0.035, an estimate). The kill numbers stand at twice the scatter. A miss is therefore never "refuted by experiment", only "outside this one simulation in both settings". The curve "S = 0.5, S t = 1" is a duplicate and isn't used. **By these lines form 1c is itself "no decision" in C1** (0.245 is beyond the kill number in A, 0.385 isn't in B). Its earlier "fails" was against the pass line in A. Both statements stay true.
**A law that doesn't change the memory at first order** (its shear effect goes as S², or as the size of S). Its C1 and C2 are those of its round memory. It **can pass by accident**, if that round memory comes from another family: several older cards gave 0.45 to 0.76. It **can fail by accident**, though its shear part may be right in strong shear. So its result counts for the round part only; for the shear part the word is *no answer*, whichever way it goes. Test for it: C1 at S, S/2, S/4. A change that halves with S is an effect of the size of S; it can reach 0.19 to 0.48 of the answer at this bench's sizes, so then the limit S to 0 *and* the value at S = 0.5 are both printed, and the marks are read only if both give the same word.
## 3. Round state, no main flow
The law itself with S = 0, not a constant taken from elsewhere.

| # | Quantity | Pass | Kill |
|---|---|---|---|
| 3.1 | Ko (R4 2.1) | 1.45 to 1.79 | outside 1.28 to 1.96 |
| 3.2 | -skewness near R_lambda 285 | 0.52 to 0.62 | outside 0.42 to 0.72 (one more width of the band on each side; my choice) |

No decision: energy handed down differs by more than 1% between sizes inside the range; two grids or two memory lengths differ by more than 2%. Kaneda (1.72; 0.61) must come out within 1% and 0.01. A miss hits the form's round part, never the claim about shear. A pass is no evidence for the shear part. No wall slope is worked out from a memory here.
## 4. The deciding line: does the shear part do the work?
**Four runs on the bench, in A and B.** *Full*: the law. *Moved*: the round memory at every age, moved by exact linear motion, no shear effect in the fading (Solvei's "T held"). *Held*: the round memory, untouched ("OWN held"). *Twin*: form 1c with one factor c on its fading, chosen so that its Ko equals the law's: c = (Ko/1.724)³.
- **Shear part: D = Full - Moved**, for C1, C2 and Sigma. Length and shape: L = Moved - 0.245 (A) or 0.385 (B). Moved - Held is what exact motion does by itself; form 1c has that already, so it earns nothing.

**What length can buy, known:** Ko 1.79 allows c = 1.12, and C1 is then about 0.26; at the kill edge 1.96, c = 1.47 and C1 about 0.33 (between the table's points). So with Ko in its mark, one factor on the length gives at most 0.02 of the 0.195 that is missing in A. In B 0.055 is missing and the effect of c isn't known: that is why A and B are both needed.

| Word | Needs, in A and in B |
|---|---|
| **The shear part does the work** | Ko passes; D(C1) at least 0.07; D(C1) at least half of Full - (0.245 or 0.385); Full above Twin by at least 0.07 |
| ... and **adds** response | also D(Sigma) at least 0.07 |
| ... but only **moves** it between C1 and C2 | D(Sigma) below 0.07. Kaneda's is of this kind in A: C1 +0.09, C2 -0.07, Sigma +0.02 (its columns "T held", "T changed") |
| **Length only** | D(C1) below 0.035, whatever C1 is, even inside its mark |
| No decision | all else; A and B give different words; Moved can't be formed from the law |

0.035 is the estimated chance error of the simulation's mean; 0.07 is twice that. **A second sign of length:** C1, C2 and Ko rise together with c. C1 up with Ko outside its mark is length, not shear. "Length only" kills the claim that *this law's* shear effect cures weak shear; it doesn't touch the claim that shear acts on memory. The lines of section 2 say whether the answer is right, this one says why. Neither replaces the other: a law can do the work and still miss.
## 5. The small, strongly sheared box
**Only after the words of 1 to 4 are written down and handed in**, so that it can choose nothing. The law's own program, viscosity 1/20, nets 2.5 and 3, start, step and window (S t = 60 to 120) of `small_box_part1.md`; Full and Moved. Control: form 1c returns 0.920 and 0.980 within 1%. Lowest pair average and energy budget are printed.
- **May be said:** "in this box the law's -uv is x times form 1c's"; up, down, or *unchanged* (under 10% on either net, since the net alone moves it by 7%); alive or not; settled or not.
- **For question 1, one conditional sentence:** "if both gaps were due to memory, this law would move them [both the right way / one / none]." Right way: C1 up by at least 0.07 in A and B, box down by at least 10% on both nets. A common shorter memory is known to raise both, so it can't do this in form 1c. That is a statement about closures, not about turbulence.
- **May not be said:** any ratio of the law to the exact run, printed or implied; nearer, better, right; that memory causes the gap; that the pattern supports the law. **No mark, no pass, no kill.** No form, number or repair is chosen from it, and the inventor's reply is written before it is run.
## 6. A card that says "no"
| "No" | Counts only if it shows |
|---|---|
| **It can't be derived** | the listed demands and assumptions; the exact equation up to the step that doesn't close, with the unknown named; and **two explicit laws, or two explicit motions, that meet all of them with the same pair averages and give different answers** at a stated order. A search that found nothing shows nothing |
| **Two faults** | for a stated class of memories, a proof that none turns both the right way, Ko in its mark; then a fault outside memory named by its term. Trying many memories is a hint, not a proof |
| **Can't be told** | two worked examples, one with a single cause and one with two, that both fit all *allowed* facts; and which measurement would separate them |

**Tests of a "no".** (1) Rederive the step. (2) Compute the two examples on the nets of section 1; they must pass 1a to 1i and differ by more than 100 times the rounding. (3) Try one law the card didn't consider: a memory of another shape in age, one that starts with the shear, one that knows the main flow's history. If it meets the premises and escapes, the "no" falls. (4) **Control:** use the argument where the answer is known to exist: no exchange; exchange taken to second order only; Kraichnan's random-coupling model, whose pair equations are exact (from memory). An argument that forbids those is wrong.
**Too wide:** "no law for the memory can exist"; "pair averages can't do it" (unless rings are computed, not cited); "memory is, or isn't, the fault"; anything resting on the box; "one length fails, so length fails" (one common factor was tried). **Right size:** "from demands A to G and assumptions 1 to n, at order m, the memory isn't fixed, because these two laws both meet them." A refuted "no" kills that argument, not the suspicion. A proved "no" goes to the judge.
## 7. Would these lines kill a theory that works?
| Line | Kaneda's | Classical eddy-damped |
|---|---|---|
| 1a | holds with its shear term; fails with memory held | pairs hold, trios fail: its memory ignores shear. **Changed:** for a law outside this class a trio miss is only "no shear in the memory" |
| 1c | not known | expected to fail; form 1c's relative, the seventh, fails for turning. **Changed:** no stop |
| 1h | its settled version may fail (shear at every age). **Changed:** no answer if "settled only" | (i) holds; (ii) as in 1a |
| 2.1, 2.2 | A: 0.377/0.054, held 0.285/0.128: no kill; B unknown | A: 0.42/0.046, B: 0.496/0.005. C2 in B alone would kill it. **Changed:** both settings needed |
| 2.3 | 0.43: outside | 0.47 and 0.50: outside. No known closure is inside, so no kill |
| 3.1, 3.2 | 1.72; 0.61 (published 0.66): lives | its Ko is set by its one number: 1i kills it as *derived*, rightly |
| 4 | "moves", if Ko passes and B agrees | "length only", rightly |

1b kills Kraichnan's first theory (1959), which works at low speeds: accepted, the demand is exact. **No published theory I know passes 2.1 and 2.2, so a pass isn't needed to go on; not being killed is.**
## 8. Order and stops
1. Paper: 1i, then 1a, 1h, 1f by reading. 2. Minutes: 1a, 1b, 1d, 1f, 1g, 1h by program, 1e, then 1c. 3. Round state. 4. Bench A, all four runs; then B. 5. Settled. 6. Box, last, and only if nothing killed the law. **After a kill** in 1 or 3 the rest may be skipped, marked "not run". Two exceptions: finish the group of minutes in step 2, so that one repair can cover all misses; and after a kill by 3 alone, still run section 4 in A and B, because it answers question 1. After "length only" skip the box. A card that says "no" gets section 6, and 1a to 1i for its examples only. One repaired form gets the whole list again, not only the line it missed.
**Goes to the judge:** no kill, 1c met, Ko passed, "the shear part does the work". Everything else is reported with its word. **Not settled:** 1h and the 0.07 are mine and unjudged; Kaneda in B and in 1c isn't known; numbers marked "from memory" weren't checked.
