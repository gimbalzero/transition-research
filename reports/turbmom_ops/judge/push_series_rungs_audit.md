JUDGE REPORT  mode=AUDIT  item=push/series-rungs (F3, "the whole series")  commit=606fddaf  (Rosalinde)

# VERDICT: UPHELD WITH LIMITS
The numbers are right, and by the lines fixed beforehand all four forms fail. Three sentences go too far: "core dead", "the step is no error bar", "it works at a fifth to a third of the strength".

## Computed with my own programs
- **Rung 1 of OG by hand:** n_a(E_a-F_a) = c² sum A_a B/(w_a+w_b+w_c), mu_a = -c² sum A_a(A_b E_c+A_c E_b)/(w_b+w_c): as in lines.md, a pair closure that keeps energy (form O does at every rung). It gives all 40 stored rung-1 answers to 6e-11.
- **Orders** (raw moments, own arc-length follower): nets 1 (rungs 1, 2), 22 and 25 (rungs 1 to 3), OG and SG, both twins: h agrees to about 8 figures, and net 22's fold is at 0.9006 (theirs 0.9005). Trios 2 and 8, all forms, rungs 1 to 4: the same.
- **True answers:** six random runs of mine (nets 1, 22, 25) agree with Osmund's within 1.3 standard errors.
- **All line counts** recomputed from `forty_arc.jsonl`: as printed.

## Rulings
**1. Recipe: fair, and exact as programmed.** *(limits)* What was tested is a *repaired* F3: noise as printed, (1-c)²Q, misses one temperature at every finite rung (confirmed). And one mu per swirl holds only the time-summed answer to a nudge; mu and Q as memories were not tried.

**2. Lines, hashes, rerun: accepted.** *(limits)* All hashes I checked match, but everything came in one commit, so the times rest on the author's file. The rerun breaks lines.md's "run once per form". It is legitimate: a program fault, openly told, both passes stored, every form failing L1, L2 and L4 on both.
*Missing answers* as misses was fixed beforehand, and more than 10 at rung 4 kills a form by itself (18, 21, 23, 30). But had every net lacking a rung passed L1, the counts would be 20, 28, 31, 37 (OG, OP, SG, SP): **only OG fails L1 whatever one assumes.**

**3. "Core dead there only": not earned; it should read PARKED.** *(decides the wording)* The house rule (`idea_rounds.md`:18) asks for an exact contradiction, or three forms built differently that fail for the same reason. These are two switches on one construction with the same self-consistent mu, Q. The named cause ("R unchanged") is a guess.
*Closed:* OG, OP, SG, SP to rung 4, on six-swirl nets at half memory. *Open:* memories instead of rates; another choice of mu, Q (V had only a crude search); a summing method fixed beforehand; more partners; solutions past the first fold.

**4. "The step is no error bar": too strong.** *(limits)* Firm, at half memory only: the step doesn't shrink, and rung 4 often has no answer. But where both rungs answer, OG's step covers the error on 32 of 39, 28 of 37 and 19 of 21 nets: a wide bar that never tightens. For SG at rung 2 (16 of 32) and SP (7 of 20) it is no bar.
*Practice table:* trustworthy for OG; my rerun gives the same medians for rungs 1 and 2 at 0.2 and 0.35. But 0.2 and 0.35 are shares of c: the strongest trio has lost only about **6% and 15%** of its memory there. And SG passes L1 on only 6 of 12 at 0.35. Net 5002, the hardest, is left out at 0.5 and 0.7.

**5. The sentence to be quoted.** *(limits)* The 9% is the median over nets of the *worse twin*. A single answer is 7% off in the median, the worst 45% (net 27); rung 1 is too high in 64 of 80. 7% against 9% is **not distinguishable** (better on 21 of 40 nets; the resampled gap includes zero). Rung 2's sign: one wrong, one without answer; size within half on 12 of 22; on the 18 small-effect nets right on 10, a coin toss. Say:
> "On 40 made-up nets of six swirls at half memory, the pair closure with one memory rate per swirl misses the energy handed to the weak swirls by 9% in the median (worse of two sign twins; worst case 45%), mostly too high, and by construction can't see ring signs. The next rung gets the sign right on 20 of the 22 nets where it matters by more than 3%; its size error, 7%, is not distinguishable from 9%."

It says nothing about our candidate in a flow, or a closure with another memory.

**6. Many partners, by hand.** *(limits)* Let s be the share of a swirl's memory loss that comes from partners, N the number of trios sharing it; each trio carries about s/N.
- Here N = 2 and s is 0.34 in the median (0.62 for a net's most affected swirl). In strong turbulence s is near 1 for most swirls and N very large: s lies beyond the tested range, each trio far below it. "Half memory" has no single counterpart.
- Rings: about N² terms of size (s/N)². With random signs they sum to about s²/N and vanish; with signs set by geometry they can reach s², so large N alone suppresses nothing. Which holds in a fluid isn't decided here.
- **"With many random partners rung 1 is exact" is false.** Exact there is the pair equation with *full* memories. Rung 1 puts one rate for each memory, an error that doesn't fall with N. Solving the full-memory equation on 11 nets, I find rung 1 off from it by 2% in the median, up to 10%.
- *Carries over:* the algebra (rung 1 a pair closure, form O keeps energy, rung 2 the first to see rings) and the warning that a rung may have no solution. *Doesn't:* 9%, 7%, 20 of 22, the folds, the failure to close in; nor the hope that many partners cure it.

## Widest true sentence
"Four ways of building one self-consistent series, noise taken linear, don't close in by rung 4 on 40 six-swirl nets at half memory: errors swing and grow, and 18 to 30 of 40 nets have no usable answer there. Where the strongest trio has lost about 15% of its memory or less, the best form (OG) does close in on 12 practice nets."
**May not be said:** the series or its core is dead; it diverges; the pair closure is a dead end, or a proven first step; rung 2 is more accurate than rung 1; anything about turbulence, walls or many swirls.

## Corrections, in exact words
1. report.md, Verdict, "By my committed line the core is dead **there only**" -> "By my committed line the core would be dead there; by the house rule it is PARKED. The four forms are closed there".
2. report.md, Verdict, "At a fifth to a third of that strength the series does work (practice nets)" -> "At 0.2 to 0.35 of that strength, where the strongest trio has lost about 6% to 15% of its memory, form OG closes in (12 practice nets); SG passes L1 on 6 of 12 at 0.35".
3. report.md, legend of "none": add "or a hand-down that isn't positive (33 of 1280 answers)".
4. report.md, "Which assumption broke", and book_entry.md, "Broke on.": begin with "My guess, not tested:".
5. report.md, "No line was changed.": add "'Run once per form' was not kept: all 40 were run again after a program fault."
6. book_entry.md, "At this strength the step between rungs is no error bar." -> "At this strength the step doesn't shrink and rung 4 often has no answer; where OG has both rungs, the step covers the error on 32 of 39, 28 of 37 and 19 of 21 nets."
7. book_entry.md, "sign right on 20 of 22 at rung 2, lost again above" -> "sign right on 20 of 22 at rung 2, 18 at rung 3; at rung 4 only 9 have an answer, 7 of them right".
8. book_entry.md, "Core dead on six-swirl nets at half memory only, by the committed line." -> "Core PARKED (judge); the four forms are closed on six-swirl nets at half memory."
9. book_entry.md, "Its level is 7% off in the median.": add "Not distinguishable from rung 1's 9%."

## Not checked
By my code: rung 4 on nets, OP and SP on nets, nets other than 1, 22, 25 beyond rung 1, SG and OP practice rows, practice rungs 3 and 4. Only read: Pade, V, the toy, costs, the papers. The memory shares and practice truths use Osmund's solver, checked by random runs on three nets. My own follower failed on 3 practice rung-1 entries (one passed with smaller steps); medians leave them out. `verify_logs.py` not run (scripts stored as .txt). No closed file opened, repository untouched, only my own processes stopped.
