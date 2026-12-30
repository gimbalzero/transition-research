JUDGE REPORT  mode=AUDIT  item="v9 what the loss does in 2.2, result"  commit=8c14d60826bc7adad61cc49eb311f7daf86bd233  (Svanhvit)

VERDICT: UPHELD WITH LIMITS (claims 1, 4 and 5 stand; claim 2 stands only with the place D is put named; claim 3 NOT UPHELD)
The numbers and D reproduce exactly, but "D is a small part" holds for one of two placings, and section 3's reading is contradicted by the result's own cells.

REPLAY AND OWN CHECKS
- 13 runs of loss_split.py.txt (10 trio runs, including all eight n=8 cells; 3 Donly) match loss.log.txt in every field but cpu (max difference 0). The `check` run matches loss_check.log.txt.
- My own D (svanhvit_D.py: 3x3 tensors from Wick, Laplace form, no time grid, no project code) matches D and D3 in all EIGHT cells; relative miss at most 6e-4 (trio 3 U1), 1.1e-3 (trio 3 U2), under 1e-4 elsewhere. Run by svanhvit_check.py.
- Own reader (svanhvit_read.py): words at c = mean are rest, NS, rest, NS, rest, rest, no-loss-part, NS. ALL = not decided.
- Lines: only section 7 added after 0a76a7541. Trios, spectra, grids, thresholds unchanged. Reader change 2ef53b9aa (max to np.max) only tightens.
- Repair: fair. int_0^t e^{-a(t-r)} e^{-br} dr is symmetric in a, b, so Es is the same function. Only D and D3 changed against the first run (and cpu); trio 4's are identical; my D agrees.

FINDINGS (most serious first)

1. [decides claim 3] "It is the pairs' miss that shrinks, more than 2.2's" is not so (loss_result.md section 3).
 - Trio 1 U2: pairs .0431 to .0179 (x2.40), 2.2 .0340 to .0143 (x2.37). A tie: 2.2/pairs is 0.79 before and 0.80 after. paths_result.md's own table shows .79 both ways.
 - Trio 2 U1: at equal losses 2.2 was already farther than pairs (ratio 1.36). There was no help to lose.
 - Trio 2 U2: the only other cell; 2.2's equal-loss value moves 25% with radius.
 - Trio 4 is left out of the text, though its waves are the MOST alike (2.2, 2.2, 2.4). There the pairs' miss GROWS (x2.2, x1.5) while 2.2's is flat: 2.2/pairs falls 2.70 to 1.32 and 6.42 to 4.35.
 - Over the eight cells 2.2/pairs rises in 1U1, 2U1, 2U2, 3U1, is unchanged in 1U2, and falls in 3U2, 4U1, 4U2. On paths.log.txt it also falls in all four cells of trios 5 and 6 (48 to 7.3, 1.38 to 0.54, 12 to 5.3, 1.94 to 1.82; loss alike 1 to k²).
 - So page.md's "For Ada" line ("in trios of like-sized waves the help goes because the pairs' miss shrinks with loss k², not because 2.2 gets worse") should not be passed on.

2. [decides how far claim 3 hangs on the mean] The ratio 2.2/pairs does not depend on the equal loss c (both misses go as c^-3). Whether a miss "shrinks" or "grows" does. "At the same P" forces c = trio mean, which is a choice. At twice the mean the pairs' miss grows from equal to k² in 1U1 (x1.75), 1U2 (x3.3) and 2U2 (x1.6); only 2U1 shrinks (x0.51), and there 2.2 grows x2.7 (these are raw misses; P differs).

3. [limits claim 3] Unsettled pairs values are not flagged. Only 2.2's are italic. The pairs' equal-loss miss also moves over 3% from radius 5 to 6: 3.8% (1U2), 4.5% (2U2), 12.6% (4U2). So of trios 1 and 2, only the two U1 cells are settled on both sides.

4. [decides the wording of claim 2] D's size depends on where it is put, and the headline sentence does not say so.
   Trios 1 to 4, loss k²         |D|/miss      miss with D / miss
   two C lines (the lines' way)  .06 to .26    0.90 to 1.14
   all three memories            .10 to 1.24   0.70 to 1.92
 - Section 1 says only "smaller in three, larger in five", with no sizes. Gate finding 3 had said this fork is large.
 - In BOTH placings D never removes more than 30% of the miss in these eight cells. That part is robust.
 - With D3 in place of D, the lines' words would be: both, NS, rest, NS, both, both, no-loss, NS (ALL still not decided). Only one "rest" stays.
 - "Free of any choice" is true of the equal loss only.

5. [decides what may be said in general; (c)] Beyond the eight cells, from my D and paths.log.txt's n=8 rows (svanhvit_wider.py; no radius test on those misses; after the fact, screen-grade):
 - C lines, trios 1 to 6, k² and k^(2/3), 24 cells: |D|/miss .02 to .26; with D .88 to 1.26. The C-line statement holds widely.
 - All three memories, trios 5 and 6, k²: miss with D / miss = .31, .13, .35, .45. There D removes 55 to 87% of the miss.
 So "C = G R isn't what makes 2.2 miss" is no property of C = G R. It is a statement about one placing, or (either placing) about trios 1 to 4 only.
 - Length of three numbers: not the problem. The three sum to zero; lengths and largest components give the same ratios to within .08. Single components differ (C lines, 1U2: up to 1.56 of that component).

6. [limits; rule 7] The section 2 table comes from loss_free.log.txt, for which no program is committed. loss.log.txt is no program's output: D and D3 of loss_D.log.txt were put into the first run's lines and the cpu times added. No script for it is committed and neither page says so. I checked the values (D, D3 and the free table's D ratios and equal-loss misses agree).

7. [minor] "Not settled in all three because of the crowd with equal losses": in 2U2 and 4U2 the k² crowd alone also breaks the 3% line (its miss moves 4.8% and 29% of |loss part|). Only 1U2 is as stated.

8. [minor] The half-mean and twice-mean words ("fifteen of sixteen") are printed with no settling test; at half mean 1U2 and 2U2 are unsettled.

9. [minor] "D (.02%)" is D's move in parts of the miss. In parts of D it is up to .13%.

10. [minor] Section 4.3 "equal G R + D": agreement by draws within 2.2 standard errors on one 26-wave set, for loss q², not an identity shown here.

RULINGS
(a) 1 follows. 2 follows with the placing named. 3 does not follow. 4 follows. 5 is correct and fair.
(c) See 4 and 5.
(d) Not right as worded and not fair: see 1 to 3.
(e) Which remaining assumption carries most CANNOT be told from these numbers. The runs give P, K, L, K', H, B, D, D3. None is a separate computation of joint answer, Gaussian source, starting foursomes or viscous path terms. "Everything else" is one subtraction K + L - K' - D: three numbers summing to zero per cell, against four unnamed-size items; L is not one of them. By hand only this: in the equal-loss crowd D and the loss-difference term are zero and 2.2 still misses by .016 to .83 of P, so there the miss needs no unequal losses; it does not carry over to k², a different crowd. And 2.2's own loss-difference part B is up to 3.8 times the miss, so the miss is a small remainder of larger pieces; no piece's size ranks a cause. I ran no fourth-cumulant computation.

(f) WORDING I WOULD ALLOW
 1. "By the fixed lines, with D in the two C lines and the trio's mean as the equal loss: not decided (four the rest, three not settled, one without loss part)."
 2. "Trios 1 to 4, U1 and U2, given energies, no shear, loss k², first order beyond pairs: put in the two C lines, D is 6 to 26% of 2.2's miss and changes it by -10 to +14%. Put in all three memories it is 10 to 124% and changes it by -30 to +92%. In neither placing does it remove more than 30% of the miss."
 3. "After the numbers, no line: from the trio-mean loss to k², 2.2's miss over the pairs' rises in four cells (one unsettled), stays in one, falls in three. No pattern by likeness of wave sizes is shown." Drop "wrong way round" as a finding.
 4. "Which other assumption breaks is not told, and these numbers cannot tell it."
 5. "D overflowed in the first run; the function was rewritten in an equal form, D alone was run again, after the misses and trio 4 had been seen."

ONE SENTENCE SAFE TO PASS ON
"On paper only, at the first order beyond pairs with no shear and given energies, for four test trios with loss k², adding the piece of the two-time average that 2.2 drops removes at most 30% of its miss in either of two ways of putting it in, and what does cause the miss is not known."

WHAT THE RESULT MAY CLAIM: wordings 1, 2, 4, 5.
WHAT IT MAY NOT CLAIM: that D is small wherever it is put; that C = G R is not at fault in general or on other trios; that 2.2's lost help in like-sized trios is due to the pairs' miss shrinking; which assumption fails; anything at real strength, in shear, at walls, for whole waves.
NOT CHECKED: pathdraws.cpp.txt not rerun (I rely on the log and the gate's replay); tools/verify_logs.py not used (I replayed the .py.txt programs directly); n=6, radius 6 and 960-step runs replayed for only two (one n=6, one radius 6, no 960-step); H, B, K, L not recomputed independently; core-hour totals beyond the loss run; established.md; exact-run findings of versions 3 and 2.2 (not opened); no closed file opened.
Nothing written in the repository (git status clean). Only my own processes ran.
PROGRAMS (beside this file): svanhvit_D.py, svanhvit_check.py, svanhvit_wider.py, svanhvit_read.py.
