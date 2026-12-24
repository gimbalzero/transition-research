JUDGE REPORT  mode=DERIVATION  item=V2 class limit  commit=2dc49531
(Ruled on 578852f0, as you asked.)
VERDICT: UNSOUND as written. The algebra of T1 to T3 is right; Answers 1 to 3 claim more than it gives.

FINDINGS
1. **decides. T3 is no limit for the pipe rows.** "About 1 needed" is the page's own grade-O reading, with transport left out. T3 bounds the rapid term's share in homogeneous form, so Answer 3 ("refitting can't repair the rotating pipe") doesn't follow.
2. **decides. "What it takes: b_33 above zero" and "rests on one measured fact" are false.** At the mean |b_12|:
   - b_33 = 0 gives M >= 1 once b_11-b_22 <= 0.155; b_33 = -0.020 once <= 0.099.
   - Nearest M >= 1 state: (0.087, -0.083, -0.181), b_33 -0.004, every component within 2.6 sd.
   - So T1 also rests on b_11-b_22 (sources 0.285 to 0.544).
3. **limits. The clash is resolved; both calculations are right.** Same class and equations. For the first two states I get M 1.04 and 1.30, and the full equations settle at R = -1 for P/eps 1.3, 1.6 and 1.85. The old text silently imposed b_33 <= 0. My continuous optimiser confirms the new figures:

   | b_33 | max M | T3 |
   |---|---|---|
   | in range | 0.51 | 0.28 |
   | <= 0 | 0.63 | 0.30 |
   | free | 0.89 | 0.33 (page 0.32) |

   At the realisable |b_12| limit, M is at most 0.81 with b_33 in range, but 1.06 with b_33 free.
4. **limits. Published SSG is outside "linear in the stress".** From memory, its slow term has a quadratic part (4.2); the script omits it. Adding it, my marches still survive at R = -1 and die at +0.22. The 0.655 bound isn't shown for it.
5. **limits. "Lost" means no equilibrium with finite eps/(Sk).** With a standard eps equation, the published pair at R = +0.165 still grows (k 20 times by St 600; P/eps 1.37). The growth limit is P/eps = 1: -1.07 to +0.18. On the symmetric line at R = -1, k does decay (0.47 at St 14, from S k/eps 18).
6. **limits. T2 omits its own log.** With g5 < 0 the upper end reaches +0.31 at the mean and +0.44 among sources. No reason is given for g5 >= 0. Over the full range with g5 >= 0 it is +0.27, not +0.22.
7. **limits. R = -1 is measured to St 14 only,** in one low-Re paper (two runs). Growth is a fact; a lasting equilibrium is inferred.
8. **minor. Hidden assumptions:** g3 = 0.8 fixed, l > 0. Range maxima are numerical, not proven.

**b_33 < 0:** secure in sign. Every station used is negative (-0.026 to -0.113), as is Brethouwer's R = 0 run from St 4 (to -0.130). But three of the seven are one paper, and no uncertainty is stated, so "6.4 sd" is scatter, not confidence.

**Prior art:** the formula returns 0.3761 and -0.0904 exactly, for g1 3.6, g4 = g5 = 1.2, P/eps 2. I inferred those constants; they are not the 1.75/1.31 set (0.344, -0.088). SSG's -0.09 to 0.53 matches our P/eps = 1 ends. So the window is known.

**Map:** grades mostly fair. Condition 4 is rightly O, yet Answer 2 calls it "measured". Condition 8's zero needs axisymmetric stress about the rotation axis. The stress/strain offset has no number. Rolls: ROLL-W covers none of the 18 Couette-Poiseuille rows.

**Couette bound:** sound, given equal forcing and damping. It doesn't show stronger rolls are the cause.

WHAT THE RESULT MAY CLAIM: "For homogeneous pressure-strain models linear in b with fixed constants, g3 = 0.8 and the exact symmetries, no plain-shear state within the range of seven sources gives an equilibrium with finite eps/(Sk) at zero absolute vorticity." Separately: matching plain shear keeps the rapid term's share at N = 1 below 0.655. The published pair, off the symmetry line, does reach R = -1; its share is 0.20.

WHAT IT MAY NOT CLAIM: that no refit can repair the pipe; any wall-flow score; novelty of the window; coverage of full SSG.

NOT CHECKED: the 1989 and 1991 papers; the third state separately; section 5's row counts; pipe transport budgets; walls.
Both logs reproduce (verify_logs OK). Worktree removed.
