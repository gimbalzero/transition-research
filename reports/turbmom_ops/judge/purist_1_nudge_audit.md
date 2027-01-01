JUDGE REPORT  mode=AUDIT  item="the nudge: do pairs give the roll its push"  commit=206764e6699162b800660dd671a5efce3808831f
Judge: Yolanda. [O] my own run or sum, [R] read in committed files. Errors are one standard error. K = push on the roll per unit of streak, read at p.

**VERDICT: UPHELD WITH LIMITS.** The shortage of push is real, and an independent program of mine finds it too. But with equal kicks, pairs' whole answer holds the roll up as well as the true one does, so the missing push can't be given as the cause of the weak roll.

| Claim | Ruling |
|---|---|
| A. free K(.5) of the predicted sign and size | **stands with limits** (a range a factor 2 wide; the second size reading sits on its edge) |
| B. pairs' push is .56 of the true one | **stands with limits** (net 20, error about .025, "lack" means "have little more than half") |
| C. pairs brake less | **stands with limits** (at p = .5, viscosity included) |
| D. per flatness pairs push alike | **not ruled on: withdrawn by its author while I worked**, as the coordinator told me; the run behind that isn't in this commit and I haven't seen it. The page and ledger at this commit still carry D |
| E. one named thing pairs miss is the steady push | **doesn't stand as worded**; a narrower sentence does |

## Findings, most serious first
1. **DECIDES (E, and what B is used for). Less push and less drag cancel for the roll.** I put the true flow's independent kicks (D_ind in out20.txt) through both answers [O]. Share of the true roll's energy held up:

   | cut | true answer | pairs' answer | ratio |
   |---|---|---|---|
   | 6 | .326 | .341 | 1.05 |
   | 8 | .386 | .399 | **1.03** |
   | 10 | .426 | .433 | 1.02 |

   (Ada's own program: .383 and .420 at 8 and 10, so my sum is right. Her errors, 4 and 6%, carry over.) For the streak pairs' answer holds 1.39 times as much. Up to lag 10 pairs' roll is therefore not weak because of its answer as a whole; what is left is the kicks. Mending the push alone would overshoot: pairs' kernel with its push raised to the true size holds 1.8 times as much at cut 8 and keeps growing with the cut.
2. **LIMITS (B). The error is too small and the line is near.** cmp.py lets each lag err on its own, but the lags come from the same draws. If all lags of an entry err together, the true K(.5) is -.106 +- .0045, not .0018 [O]. Then r_K = .56 +- .024: 1.6 errors below .6, 10 below .8. "Well short" is safe. "Below .6" follows the frozen rule but isn't safe at two errors from these data alone.
3. **LIMITS (E). "Steady" wasn't measured.** p = .5 weighs the first two time units. At p = 0 the true number depends on the cut: -.118, -.136, -.149 +- .037, -.23 +- .22 at cuts 6, 8, 10, 12 [O].
4. **LIMITS (A).** The mean of lags 2 to 4 is -.1567 against an edge of -.157: inside by a tenth of an error, so not distinguishable from outside. The drag guess (.446 for both) was wrong, as the page says. Only K(.5) carries "by size", and there the delay (0 to 2) was a guess.
5. **LIMITS. One net.** Both the held push (10 to 18%) and pairs' share of the true stress (.71 to .65) move from net 20 to 40 [R]. No size here is converged in the net.
6. **LIMITS (replay).** phase.txt is read from `pP.txt`, which isn't committed. The ten-phase figures (.561 to .565; kernel .579) can't be replayed from the repository.
7. **LIMITS (B, where the shortage sits).** At lag 0 the pair formula is exact for given swirls. I evaluated it on my own exact flow: **.222 +- .013**, pairs .141, ratio **.635 +- .036** [O]. So most of the shortage is there before any memory acts, and comes from the swirls pairs hold. Which property of them, isn't known; their energy alone (.81) is too little. The flow is rough (10 starts).
8. MINOR. "It can't lift r_K above .59" holds at p = .5 only. At p = 1 the kernel gives .600, at p = 2 .63 [O].
9. MINOR. "Energies repeat Ada's run to .1%" is true of the total. The wave (0,0,1) itself moves by .6%, its roll by .4% [R].
10. MINOR. The cause of kernel against G: ending the sum at lag 8.1 makes about half of the 1.9% [O] (with the tail added K goes from -.0595 to -.0601; kernel -.0606). The step isn't the main cause (question 1).

## The questions
**1. Order.** True answer pushed 04:18:13 (c2f5caa9), lines 04:30:35, outcome 04:46:44. The lines' commit does **not** contain the true answer in its history. So it was public for twelve minutes, and that it wasn't opened rests on the author's word; git shows nothing against it. Known then, and said so: the whole held reading, pairs' energies. Unchanged since: lines, limits, p, lags. Chosen afterwards: the ten phases, the spline, p = .75 and 1, and D.
*The closure's step* [O]: no run on net 20 (too long for one core). On net k^2 <= 8, same box, t = 21, past 5.4, steps .3, .15, .075 give K(.5) = -.0509, -.0504, -.0498. Halving the step moves it 1%, away from .6.

**2. K by my own program.** True -.1059, pairs -.0594: the page's numbers. The reading is right: for (0,0,1), G~^-1 = p + viscosity + lift-up (only in the streak-from-roll place) + kernel, so the lower left entry is the swirls' push alone and the diagonal is drag plus viscosity. Exact for a steady flow; the net's period disturbs it by about 1%.

| p | 0 | .1 | .2 | .3 | **.5** | .75 | 1 | 2 |
|---|---|---|---|---|---|---|---|---|
| true (cut 8) | -.136 | -.129 | -.123 | -.117 | **-.106** | -.095 | -.086 | -.063 |
| pairs/true from G | .46 | .49 | .52 | .54 | **.56** | .58 | .59 | .60 |
| pairs/true from kernel | .54 | .54 | .55 | .56 | **.57** | .59 | .60 | .63 |

Cuts 6, 8, 10, 12 give .564, .561, .558, .554 at p = .5. The choice of cut doesn't decide the word. Nor does p, if K is read from G; read from the kernel it touches .6 at p = 1.

**3. Same object? Yes.** Both are the mean answer of one wave with everything else free to respond. The nudge keeps wave and conjugate together and its random phase removes the cross term; half the nudge gives the same [R]. Ada's nudges start at three phases of the net's period, pairs' at one; that matters by about 1%.
*Another route* [O]: my own exact flow (Fourier transforms, fourth-order steps of .075, 205 nudges) gives G_vu = -.071 +- .002, -.140 +- .004, -.161 +- .008, -.145 +- .013 at lags 1.05, 2.03, 3.0, 3.98; committed -.066, -.137, -.165, -.168 at 1, 2, 3, 4. Lags cut at 4 for both: K(.5) = -.092 +- .003, pairs/true **.563 +- .018**.
*Short time:* G_vu = -(kernel at lag 0) t^2/2. At t = .15 mine gives -.0024 (formula -.0025), pairs' -.00146 (-.00159). Pairs' G rebuilt from its printed kernel agrees with the printed G within .01. I found no slip in pairs' G of (0,0,1).

**4. A.** A fair prediction with a wide range, and a real one: sign and size could have failed. It used the held push as what it is, an answer to a steady streak with the roll at zero, and doesn't claim that a roll is fed. The steady values also agree, -.136 +- .013 against -.128, but this isn't converged in the cut.

**5. D.** Withdrawn; see the table.

**6. Does B matter?** One entry differs by .56 and the drags by .78 and .66 (viscosity taken out), and for the roll they cancel. *Life of the wave:* the slowest rate of the matrix is .013 in both at p = .5 and .15 in both at p = 0 (cut 8). Pairs' own slowest rate is .148; the true late decay is too noisy to compare. So within what these data carry, pairs' wave lives about as long, by two opposite errors. B matters as a fault of the closure, not as the shown cause of the weak roll.

**7. Words and choices.** Too strong: "lack", "miss" (they have over half), "steady", and the title "give the roll its push" if read as a cause. Choices not listed: independent lags in the error; which M (slopes .5 to .75); cutting at 8; viscosity inside "drag".

## WHAT THE RESULT MAY CLAIM
- **A.** "On net 20 the free flow's push on the roll, read at p = .5, is -.106 +- .005, inside the range -.064 to -.128 set beforehand from the held streak. The roll's answer itself lies on the edge of its range, because the drag was guessed too high."
- **B.** "On net 20 (box 3:2:1, viscosity .04) pairs give the roll little more than half of the push per unit of streak that the exact flow gives: .56 at p = .5, error about .025, and .46 to .63 for p from 0 to 2."
- **C.** "At p = .5, viscosity included, pairs brake streak and roll by .31 and .20, the flow by .39 and .28."
- **E.** "Pairs give too little push and too little drag. With equal independent kicks the two together hold the roll as the true answer does, within about 5% up to lag 10."

## WHAT IT MAY NOT CLAIM
That the missing push makes pairs' roll weak; anything resting on D, including "pairs make swirls round too fast"; a steady (p = 0) ratio as a measured number; "below .6" as safe at two errors; any size for a finer net, other speeds, boxes, walls or version 2.2; that a living roll is fed this way.

## Standing
A test of an assumption of the pair closure, not of a law. Nothing fitted. No standard model is shown; plain eddy friction gives K = 0 by construction.

## NOT CHECKED
The author's run behind the withdrawal of D; net 40; pairs on net 20 with another step; pP.txt; a rerun of Ada's 64 draws or of the pair run; the kicks' second run; lags beyond 12; whether the author opened out20.txt earlier. `verify_logs.py` can't replay these .txt outputs, and I didn't run cmp.py itself; I recomputed from the stored answers with my own program. One git listing was too long and was cut; I asked again with less and didn't open the stored copy. No refusal, no closed file, no commit.

## Appendix
*Inverse.* For k = (0,0,1) continuity leaves (u,v), no pressure from the shear, and G' = -[[nu,S],[0,nu]]G - int Sig G. With G(0) = 1: G~^-1 = p + [[nu,S],[0,nu]] + Sig~. Hence K = -(G~^-1)_vu = -Sig~_vu, drag = (G~^-1)_ii - p = nu + Sig~_ii.
*Lag zero.* G''(0) = L^2 - Sig(0); the term with one power of the swirls averages to zero, the other needs only one-time second moments. So pairs' Sig(0) is exact for given strengths, whatever the higher moments. True/pairs: uu .672 +- .036/.472; vu .222 +- .013/.141; vv .354 +- .030/.197.
*Same kicks.* C = int int G(a) D(b-a) G(b)^T, trapezoid step .05; D_ind by splines through its whole lags 0 to 6; divided by .0455 and .1418.
*Life.* Slow root of (d1 - r)(d2 - r) = push x lift. p = .5: true .387, .283, .101; pairs .309, .201, .055. Pairs' own root of det(G~^-1) = 0: p = -.148.
Scripts, all in /tmp/claude-0/s/755704392552/scratchpad/judge_nudge/ : k.py (K at all p and cuts), life.py (same kicks, rates), dns.py, rd.py, kown.py (own flow), rs.py (step test).

Ledger: change Vivienne-0101-8.
- idea: "The pair closure gives the longest roll too little push when a streak is there."
- outcome: "held in part".
- why: "shown: push at p = .5 is -.060 in pairs, -.106 +- .005 in the flow, ratio .56 +- .025; .46 to .63 for p 0 to 2; a judge's own flow gives .56 +- .02. Not shown: that this makes the roll weak. One net."
- happened, add: "Pairs also brake less, and the two cancel: with the same independent kicks pairs' answer holds the roll as the true one does (ratio 1.02 to 1.05, cuts 6 to 10)."
- taught: take out "Per unit of flatness pairs push as the flow does ..." (withdrawn by the author); put "Most of the shortage is there at lag zero (.64 +- .04, judge's run), where the pair formula is exact for given swirls."
- open: "which property of pairs' swirls is short; why the kicks on the roll are too weak; net 40; half step on net 20; version 2.2."
- reopen: "Net 40; the lag-zero push split by wave, true against pairs."
- judged: "with limits". sources, add the stored copy of this report.
