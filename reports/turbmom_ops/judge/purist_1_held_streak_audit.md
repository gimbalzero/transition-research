JUDGE REPORT  mode=AUDIT  item="held streak, the reading"  commit=6d57280a515c6338eca00ef3d6870086062d0bb3
Judge: Ceridwen. [O] my own run or sum, [R] read in committed files. "Errors" are one standard error.

**VERDICT: UPHELD WITH LIMITS.** The run was done as frozen and the word "right sign" is safe. What the page builds on it is not: D doesn't stand, and C and E don't stand as worded.

| Claim | Ruling |
|---|---|
| A. right sign, rho 2.0 to 2.3 and 1.7 to 1.9 | **stands**, if "at slope .25" is added; the sizes belong to each net |
| B. push follows the slope | **stands with limits** |
| C. the roll is fed by a steady answer | **doesn't stand as worded**; a narrower sentence does |
| D. the turned shear gives about half | **doesn't stand** |
| E. no strength from this side | **doesn't stand as worded**; only "little weakening up to slope .75" |

## Findings, most serious first
1. **DECIDES (D). "Half" is a ratio of two numbers, not a share that was measured.** Nothing in the run separates a turned part from another part. Three separate reasons:
   - *The share depends on the N chosen* [O]. N/M is .44 to .60 at s = .25 (two nets, two N) and .48 to 1.10 at s = .75. By the same run's N the "other half" is gone at .75. The page calls that no success of the law, rightly; then the .5 at small slope is no measured share either.
   - *Step 2 isn't the turned shear's answer in this box.* It needs no preferred direction across the stream (claim.md, conditions of step 2). The box is 2 high and 1 wide, and the streak is as wide as the box. What this box would do under an evenly turned shear was never measured. "Twice N" therefore compares the push with a formula outside its own conditions.
   - *The size isn't settled in the net.* rho falls from 2.25 to 1.93, and from 1.99 to 1.67: 2.8 and 3.3 errors. Another drop of that size would give 1.6 and 1.35, on both sides of the plan's 1.5.
   The page's own sentence "this run can't tell the two apart" (section 2, point 2) contradicts the sentence before it.
2. **DECIDES (C). A push on a roll held at zero isn't a fed roll.** See question 4. In "this flow" no roll lives. Drag on a moving roll, the time the answer takes, and the size of the random pushes weren't measured, so "they aren't the whole story" of a living roll is an inference. Ledger line Vivienne-0101-6 ("The roll is fed by a steady answer ..., not only by random pushes") and the lab book entry say the same too strongly.
3. **DECIDES (E). "Hardly weakens" holds only for the push per slope, not for the push a given strength of swirls gives.** From s = .25 to .75 the energy of the swirls grows by 65% and 54%. Push per slope *and per swirl energy* falls by **43% on net 20 and 41% on net 40** [O]. N per energy stays at .079 to .093 throughout. So each swirl answers much less at larger slopes, while the streak makes the swirls stronger. Neither the page nor the claims say so. It doesn't show a strength; it does show that "no strength" isn't the plain reading.
4. LIMITS (E, rule). The plan has two branches, "the push per slope falls" and "it doesn't fall", with no number between them. A fall of 7 and 9% was then put in the second branch. That choice was made after the reading and isn't listed.
5. LIMITS (error rule, C2). The frozen rule (batches of 8 draws) gives .091 on net 20, below the .1 that calls for doubling. But the 128 draws are independent (neighbours correlate by -.05 to -.02 at s = .25), and 128 single draws give a steadier error than 16 batches. They give **.11** on net 20 and .096 on net 40 [O]. "No doubling" follows the rule as frozen, narrowly. The word isn't touched; the size errors are somewhat too small.
6. LIMITS (not converged). M moves by 12, 18 and 10%, N by 31, 34, 27 and 30% between the nets [O]. Research rule 7 asks for 2%. No size here is a converged number. The page says so; claims A, B and D as sent don't.
7. LIMITS (B, E). The fall at .75 is 2.0 and 2.3 errors by batches, 1.6 and 2.0 by draws [O]. Each net alone is weak; both together are about 2.6.
8. LIMITS (sealing). The "sealed" files are plain numbers, pushed from 02:50 on. That they were opened once rests on the author's word. Git shows nothing against it: last run filed 04:23:13, reading 04:24:33.
9. MINOR. Order of C8 (net 20 at all slopes, then net 40) wasn't kept in time: the machines ran side by side, and net 40 at .5 and .75 began about 02:51, before net 20 at s = 0 was filed (03:19). No number was read in between. No effect.
10. MINOR. The part out of phase at s = .25, net 20, is 2.0 errors by draws, not 1.6. It is 8% of M there and absent on net 40.
11. MINOR. The logs aren't in a form `verify_logs.py` replays; I replayed by hand (below).

## The seven questions
**1. Conditions, dates, hashes.** C1, C3, C4 (sentence in, runs dropped), C5, C6, C7 and C9 were carried out as written; C2 and C8 with the remarks above. Plan last changed 02:37; program, reader and run line 02:42; first result filed 02:50. None was changed afterwards [R]. All nine hashes check [O]. On the three helpers' branches the program, reader, run line and sealed files are the same as here [O]. All eight runs and the half-step run are reported. No dead draw in any. The word was printed by the frozen reader. Chosen after the reading: "half", and calling a fall of 7 to 9% "doesn't fall". "The roll's feed is an answer to the streak" and "the strength isn't set here" stood in the plan's table of outcomes before the run [R]. That makes them honest in time, not shown: the plan's own last section allows only the sentence of claim A.

**2. Table, size and sign.**
- My own reader gives the table to every printed digit (M -.1383, -.1311, -.1292; -.1551, -.1548, -.1418; N -.0614 ... -.1554). The committed reader repeats reading.txt exactly.
- *Replay:* the first 8 of 128 draws of s = .25, net 20, run anew to t = 75, are **identical bit for bit** to the sealed file.
- *Definition:* I took one state out of the program and averaged v'w' by a different route (layer by layer in z), then projected on the slope. M agrees with the program's force to 15 digits. So k (= 1), the phase, the factor 2 and the left-out waves are right.
- *Sign, by hand:* streak a = (s/k) cos. A positive rho means M < 0, and then the force on v is M s k cos: downward where the streak is fast. Downward motion brings faster fluid (a_t = -S v), so it strengthens the streak. **Yes.**

**3. Errors, and what the sizes can bear.** At s = .25, two errors counted, batches: 2.07 to 2.43 and 1.85 to 2.13 on net 20; 1.79 to 2.07 and 1.53 to 1.80 on net 40. By draws the lowest edge is 1.50. In 99% or more of all single draws the push has the right sign. **The sign is safe on both nets against any error named here.** "Not within .5 to 1.5" is safe for these two nets, not for the uncut flow. Such a flow can carry a sign and a rough trend. It can't carry a ratio like "half".

**4. Does C follow? No.** A flow could show this push and not feed a living roll: if the swirls brake a moving roll harder than they push it, if a living streak changes or drifts faster than the answer builds up, or if the free flow's swirls, with its roll present, differ from the held one's.
A rough sum from the pushed log of the free flow (net 20) [O]: were the held push to act there unchanged, it would give the roll .019 to .020 a unit time. The settled balance allows swirls only .0035 in total. So the other swirl forces together would have to *take back* over 80%. The push is large enough to matter, and the unmeasured part is just as large. That is why C can't be read off this run.
What does follow: the swirls' force isn't blind to the streak, and plain eddy friction, which gives 0 here, is not enough in this held flow.

**5. Is there an ordinary reason for a factor near two?** I looked for a slip and found none: real against complex wave, doubled term, k, half the waves, definition of N (see 2). What stays open, none tested:
- the box prefers directions, so the turning rule needn't hold even for an even turn;
- ripple as wide as the swirls: the rule has no reason to be exact, and its correction isn't known;
- the cut net (rho falls as it gets finer);
- an organised answer to the streak, as in the published rival.
One weak sign against M being made of N: from draw to draw the two don't rise together (correlation .02 to -.35, where the law would give a positive one) [O]. These are noisy time averages, so this is a hint only.

**6. Does "no strength" follow? No.** One flow, one viscosity, one speed of shear, slopes up to a *peak* of .75. That is the free flow's own typical peak slope (.73 in rms), so a living streak is often steeper. A strength is set where push meets drag, and the drag may change with the slope. It wasn't measured. And see finding 3.

**7. Words stronger than shown; choices not listed.** Words: "fed", "the whole story", "accounts for", "the rest comes from", "no strength", "about twice the law" without the net. In the page: "half of the push comes from elsewhere", "the surplus speaks for something beyond turning". Choices not listed: dividing by N and not also by swirl energy; what counts as "doesn't fall"; batches instead of draws for the error. Listed and still unforced: which N divides. Here that one decides the size.

## Wording that may be used
- **A.** "In a cut flow on shear alone (3:2:1, viscosity .04, two nets), with the longest streak held steady at slope .25 and its roll held at zero, the small swirls push the roll with the sign a turned shear would give, rho = 2.25 and 1.99 on net 20, 1.93 and 1.67 on net 40 (N without the streak, N of the same run; errors about .1). The sizes aren't converged in the net."
- **B.** "The force follows the slope: per slope it is the same at .25 and .5 within 20% on both nets. At .75 it is 7 and 9% weaker, about two errors on each net. The swirls themselves grow stronger with the slope; per swirl energy the push falls by about 40% from .25 to .75."
- **C.** "In this held flow the small swirls answer a steady streak with a steady push toward the roll that strengthens it. Whether that answer keeps a living roll going, against drag and beside random pushes, wasn't measured."
- **D.** "The push is 1.7 to 2.3 times what the turning rule gives at slope .25, outside the rule's own conditions. Why isn't known."
- **E.** "Up to a peak slope of .75, in this flow, the push per slope weakens by less than about a sixth. This says nothing on what sets the strength of the loop."

## WHAT IT MAY NOT CLAIM
That half, or any share, of the push is due to turning; that the rest has a named cause; that a living roll is fed this way or that random pushes come second; that a strength can't come from the push, or from this side; any size for the uncut flow; buckling, growth, spacing, walls, real turbulence; that rho near 1 at .75 supports the law.

## Standing of the result
- *Kind of run:* a test of an assumption (step 2 at real widths), not of a law. It may not be cited as evidence for a law.
- *Baseline:* plain eddy viscosity gives 0 by construction. No standard model was run on this flow, and none could say more with the roll held at zero.
- *Ingredients:* nothing fitted. Free choices as in the plan, plus the three in question 7.

## NOT CHECKED
The other 120 draws of that run and all other runs (time; net 40 not replayed at all); the published papers; the blind linear run of page.md section 1; whether the files were opened earlier; how the helpers' programs were built (their word, and bit-equality for one batch of one). Not read, as told: push/ada-day/kicks/. I read the free flow's pushed log and the ledger line through git. One git listing came back too long and was cut; I asked again with less and didn't open the stored output. No refusal, no closed file opened, no commits; I wrote only in my own folder.

## Appendix: derivations
*Sign and size.* eta = -a/S = -(s/k) cos(th), th = kz + phase; eta_z = s sin(th). With `<v'w'>` = -M eta_z the force is -d/dz`<v'w'>` = M s k cos(th). Its amplitude at wave k is M s k/2 times e^{i phase}, so M = 2 Re(F e^{-i phase})/(s k), the reader's formula at k = 1. Work on the roll `<v F>` = M k^2 `<v a>`/S, positive for M < 0 and `<v a>` < 0.
*Check of one state* (s = .25, net 20, t = 5, draw 1): M = -.248437283752 both ways; force at the held wave (-.0551652850, .0532347563) both ways; held v and w exactly 0; largest slope .25.
*Error of rho, net 20, s = .25.* M: .0052/.1383 = 3.8%; N(s = 0): .0020/.0614 = 3.2%; together 5.0%, so .112. Resampling the draws gives .110 (same run: .099). Net 40: .096 and .085.
*Push per slope and swirl energy, M/E.* Net 20: -.158, -.118, -.089. Net 40: -.143, -.117, -.085. N/E over the four slopes: -.080, -.079, -.086, -.082 and -.088, -.086, -.092, -.093.
*M(.75)/M(.25).* .934 +- .038 and .914 +- .039 (by draws): a fall of 16% at most with two errors.
*Free flow, net 20* (ada-day/box321/t20.log.txt). Wave (0,0,1): `<v a>` = -.1477, `<v^2>` = 2 x .0439 = .0878. The roll has no pressure and no gain from the shear, so settled `<v F>` = nu k^2 `<v^2>` = .04 x .0878 = .0035. The held push would give .138 x .1477 = .0204 (s = .25) or .129 x .1477 = .0191 (s = .75), 5.4 to 5.8 times as much; 82 to 83% must go back. This carries a held flow's answer into a free one, so it is an illustration and no evidence.
Scripts: /tmp/claude-0/s/755704392552/scratchpad/judge_held/my.py (table, errors, ratios), dump.py (one state by another route).

Ledger: change Vivienne-0101-6.
- outcome: keep "held in part".
- why: "shown: right sign on both nets, 1.7 to 2.3 times the turning rule at slope .25, push in step with the slope to .5 within 20%. Not shown: why it is larger, or that any share of it is turning."
- happened, add: "Per swirl energy the push falls by about 40% from slope .25 to .75; N per energy stays the same."
- taught: "With the streak held and the roll at zero, swirls answer a steady streak with a steady push toward its roll. Whether that feeds a living roll wasn't measured." Take out "not only by random pushes" and "The turned shear gives about half of it."
- open, add: "the swirls' drag on a moving roll; the size of random pushes; what this box does under an evenly turned shear."
- judged: "with limits". sources, add: the stored copy of this report.
