JUDGE REPORT  mode=AUDIT  item=push_trio_signs_shear_alone  commit=89968727
Judge: Sigeburg
VERDICT: UPHELD WITH LIMITS
The numbers follow from the raw output and the twins do what the page says, but the inference in claim 3 does not follow from its own test. It is supported only by a twin I ran for this audit.
(Paths are under reports/turbmom_ops/push/ada-day/ unless given in full.)

FINDINGS
1. DECIDES (claim 3, and "struck out" on page.md section 5 and in the lab book). Keeping the trios of (0,0,1) exact does not make "the ride wholly kept" (lines_whole.md).
   - Each single wave is carried exactly. What a trio of other waves has built up is not. The streak moves it from (k,p,q) to (k+e,p+e,q), and that trio has another random sign. In the true flow the two agree.
   - So in mode 6 the scrambled trios still lose their memory at the rate the streak carries them. That is the "old fault" the guess was about.
   - My check, cov.py (toy product of two carried fields, U = A cos z, no pressure, no shear): agreement of "ride, then interact" with "interact, then ride". True signs: 1.000 at every ride phase. One sign per trio: .91, .67, .14, -.05 at ride phase .25, .5, 1, 1.34.
   - Mode 6 alone therefore excludes only the direct part: a wave handed to its neighbours and back with wrong signs.
2. DECIDES the other way (own run, mine.cpp mode 8, m8.log). One sign per trio, depending only on the x and y wave numbers of its waves; trios with any wave (0,0,m) exact. The ride on every streak (0,0,m) then commutes with the scrambled trios as in the true flow.
   - Net 40, step .02, T 80, averaged from 35, 192 draws, seed 91: R22 of (0,0,1) over true .720 +- .030; share of the loss .98 +- .11; halves of energy and stress agree within .5 error.
   - So the conclusion of claim 3 holds in this flow, on this evidence and not on mode 6 alone.
   - Limits: one run, 24 batches, one net, no line committed beforehand, checked by nobody else. It changes the kind of scrambling as well (far fewer independent signs).
3. LIMITS (claim 2). The word follows the line: r = .705 +- .038 is below .8, and 1 - r is 7.8 errors from zero. Net 60 is settled by either reading (true: 4.6% in energy, 4.9% in stress, 1.3 errors each; twin: 4.2% and 4.0%, 1.5 and 1.3 errors).
   - No pair closure was run on this flow. What follows without one: a closure in which the couplings enter only as squares gives one answer for the true flow and for the twin. These differ by about 29%, so it can't be right for both.
   - It does not follow that such a closure misses the true flow, nor by how much. That the twin follows pairs within about 1% is on record for another flow only.
4. LIMITS (claim 2, order of events). The line for net 60 was rewritten after a first net-60 run had been read (.75 +- .04): "settled" went from "not over 5% or 3 errors" to "less than 5% or less than 3 errors", and "beyond two errors" was fixed as "from zero". Both are stated openly in lines_which.md, a fresh run with new seeds decided alone, and it also meets the old settled rule. The outcome does not hang on the change, but the line was not blind to the size of the effect.
5. LIMITS (claim 5). For the streak split (6)+(7) the shares sum to 1.31 +- .10: they don't add. For the split along the stream (2)+(3) the sum is 1.13 +- .12, one error from 1. "Each pair of shares sums to more than 1: the parts overlap" (page.md) is not shown for that pair.
6. LIMITS (all levels). The ratio agrees between nets (.713 +- .017; net 60 with both runs .721 +- .029), the level does not: true R22 of (0,0,1) is .0351 to .0369 on net 40 and .0401 to .0421 on net 60. 9 to 15% of the gain leaves over the net's edge in the true flow. Only the ratio may be quoted.
7. LIMITS (settled). Settling was tested on total energy and stress, never on R22 of (0,0,1): the bins hold time averages only. In the largest true run of net 40 (seed 50) energy rises 4.4% and stress 4.8% between halves, 2.2 errors each. It passes, narrowly.
8. MINOR. Mode 6 (.749 +- .017) and all-scrambled (.713 +- .017) are 1.5 errors apart. "Nearly as large" is right; "smaller" would not be shown.
9. MINOR. Share (6) depends on the pool: .88 +- .06 with all runs (as lines_whole.md fixed it), .85 +- .07 with step .02 only, .81 +- .07 against the fresh runs (seeds 50, 51) only. The last is 2.1 errors above the 2/3 line. The word stands in each.
10. MINOR. The lab book says each page of lines was pushed "before its runs". For lines_ride.md (commit 18:18:23) the start script is dated 18:16:34, so the run may have started up to two minutes earlier. The program prints only at its end (18:42), so no result was seen.
11. MINOR. The mode 6 run was stopped and restarted with a rebuilt program (whole.cpp 18:47, whole2.cpp 20:49; committed only with the results). The page doesn't say so. The change moves the test "holds (0,0,1)" into a table and is equivalent (check below). The abandoned log holds only its title line.
12. MINOR. "With modes 0 and 1 it repeats the earlier one digit for digit" (lines_whole.md) has no committed log.
13. MINOR (claim 6). .065 +- .002 and .046 +- .002: "5 to 7%". Stress still falls between halves by 7% and 15%, so these are not settled values.
14. MINOR. Wave (0,0,1) has no motion across the span; its R22 is up-and-down motion in strips. "Longest roll" is a name, and should be defined once.

WHAT I CHECKED AND FOUND RIGHT
- Numbers (an.py on the raw bins): .713 +- .017; .705 +- .038; shares .39 +- .08, .74 +- .07, .88 +- .065, .44 +- .06; all as claimed. Single net-40 runs: .729 +- .033, .730 +- .048 (step .0125), .701 +- .021. Pooling two steps and several seeds is sound.
- Errors: the unit is the batch of 8 draws, which share one set of signs, so scatter between sets is in the error. Neighbouring batches are uncorrelated within noise. True and twin share starting draws in the first runs; the fresh runs with different seeds agree.
- Signs (rebuilt with a check, nets 40 and 60, steps .02 and .0125): one sign for all 3 or 6 terms of a trio. It hangs on labels that move with the waves, so it survives remeshing; a new trio gets a new sign. The order of waves repeats every period (no wave out of place). About half are negative. Net 40: 43705 trios, 465 with (0,0,1), 788 constant along the stream. Trios constant along the stream keep one sign for the whole run.
- Modes 2, 3, 6, 7 scramble the trios the page names. Mode 5's and 4's fault is as described.
- Order: lines_alone (15:18) and its amendment (15:29) before the first net-40 output (15:36); lines_which (16:34:33) before its first output (16:51), its added guess at 16:36:52; the fault in the carrying test noted at 18:46:40, after (4) and before (5) ended (19:15); lines_whole at 18:49:30, before any mode 6 or 7 output (21:21). Replacing the test after seeing (4) is declared, its reason is a fault of design and it holds; the old word is still reported.

FREE CHOICES (rule 11) and what forces them
- One sign per trio: forced by keeping each trio's trade of energy whole. Signs of +-1 with even odds: a convention; random phases would do as well.
- Signs fixed in time and drawn per batch of 8: not forced (cost).
- Independence of signs between trios: not forced, and it matters for claim 3 (findings 1 and 2).
- Quantity R22 of (0,0,1): named before the run, reason given (the settled balance ties feeding to level), not forced. Other measures give other sizes: R12 .77, R11 .87.
- S = 1: units. Viscosity .02, the cubic box, nets 40 and 60: not forced; one flow only.
- Start .1, T 80, average from 35: not forced; halves agree within the lines.
- Lines at .8, 2/3, 1/3 and two errors: conventions, fixed before the deciding runs.
- Which class is held exact, (0,0,1) alone: not forced; (0,0,2) and the other long waves are left out.
None of these sets a number in a rule.

WHAT THE RESULT MAY CLAIM (safe wording)
1. "In one small periodic box on shear alone (S = 1, viscosity .02, nets cut at k^2 = 40 and 60), giving each trio one random sign lowers the up-and-down energy of the longest wave (0,0,1) to .713 +- .017 of the true flow's on net 40 and .705 +- .038 on net 60. Only the ratio agrees between nets."
2. "By the line fixed for the net-60 run: a place where pairs' blindness to signs shows. That is, this level depends on signs which a closure built on squared couplings can't see, so such a closure can't be right for both flows. No pair closure was run here, and its error on the true flow isn't known."
3. "With every trio holding (0,0,1) exact and all others scrambled, .88 +- .06 of the loss is still there. This excludes the direct handing-on of waves by that streak. It does not by itself exclude that the streak's ride spoils the scrambled trios; a judge's twin whose signs let that ride pass (192 draws, .98 +- .11 of the loss) speaks against that as the main reason."
4. "The ride on the other long waves isn't excluded." As claimed.
5. "Shares of the streak split don't add (1.31 +- .10); for the split along the stream this isn't shown (1.13 +- .12)."
6. "With the match inside the trios broken, the level falls to 5 to 7%, not settled; a different change, not used." 

WHAT IT MAY NOT CLAIM
That pairs miss this flow by 29%; that carrying plays no part; anything about pairs read on paths; anything about walls, larger boxes, other viscosities or a fluid without the net's edge; levels of energy or stress as converged; a share as "the part of" a class.

BASELINES: none (no closure, no standard model); this is a look at exact motions, not a score. INGREDIENTS: no constant enters a rule.

NOT CHECKED: a rerun of the author's own seeds; the record on the other flow (7.5%, 1%); time history of R22; verify_logs.py (these logs aren't registered validation scripts); net 60 for claim 3; my own run by a second hand; pages outside those named.
WHAT I RAN: an.py, cov.py, the check and mode 8 in mine.cpp; one process of 2 threads, about 17 minutes. No file outside this folder was changed.
