JUDGE REPORT  mode=AUDIT  item="v9 hard cases"  commit=09722fb   (Ragnfrid)
VERDICT: UPHELD WITH LIMITS
The table and the reading by the lines are right and the pair closure is right. Claim 3 is NOT upheld, and the pair comparison on "all" at R = 32 and one of the four fails hold only because the lines look at rung 12.

FINDINGS (most serious first)
1. [decides, claim 2] The cut against pairs flips with the rung. Worse ruler, "all" at R = 32, 12 hard draws, cut nearer than pairs: rung 9: 0; rung 10: 0; rung 11: 12; rung 12: 1; rung 13: 12; rung 14: 7. (9-12 from the committed hard_far.log and hard_pairs.log, ragnfrid/cross.py; 13-14 my runs of the committed cut, ragnfrid/deep.py, an.py.) "Nearer in all three draws" among the 16 hard cells: 7, 7, 13, 8 at rungs 9-12. The count at rung 12 follows the lines; "bought nothing" is not a property of the cut.
   Also at rung 12 itself: unstirred/all/32 draw 1 is 9.12 against 9.11, loss/all/32 draw 3 is 4.96 against 4.91. Both are counted for pairs and both are far below the step and truth error (about 0.3%).
2. [decides, claim 3] "Mostly the rungs, not the four waves" does not carry past rungs 6 and 7. There, at n = 8, the four-wave cut drops only 12% and 21% of the whole ladder's functions; the judged cut (n = 10, rung 12) drops 79%. Whole ladder against four waves, 1 F ruler, draw 1 (ragnfrid/blame.py), in %:
     n=8 rungs 6..12:  uneven ring 32: 4.1 3.1 6.1 6.8 6.3 10.0 6.7;  both ring 32: 4.0 3.1 6.1 6.3 5.9 9.2 4.1;  unstirred ring 32: 5.4 3.5 8.8 6.0 8.1 7.6 6.1
     n=10 rungs 6..10: uneven ring 32: 5.9 3.9 7.7 8.5 7.1;  both ring 32: 4.1 3.4 5.2 6.4 4.8;  unstirred ring 32: 8.4 3.8 10.7 7.2 10.3
   Past the 5% line, up to 11%, which is as large as the failure line. So the four waves are part of what is missing. "What it taught: the hard cases slow the rungs, not the waves" and page.md's "the rungs are the wall" are not supported. Even at rungs 6, 7 the lines' own reading says "four waves are missing" in 27 of 192 readings, and "uneven fails with the whole ladder to blame: met" is mixed on ring 32 (4 of 12 over 5%).
3. [limits, claim 1] The verdicts are read correctly (every cell, ruler, rung, draw; hard_read.py rerun is identical to its log). But rule 7 is not met: the cut is not converged (rung 11 to 12 moves up to tens of %). At rung 11 the failing cells (over 10% in two draws) would be unstirred ring 8, unstirred ring 32, both ring 8, both ring 32: neither uneven cell. uneven/all/32 fails by 10.6, 10.2 (0.2 over), and is 2.4-2.9 at rung 13 and 7.7-8.4 at rung 14: it does not persist. The three ring-32 fails do persist at rung 14 (worst per draw: uneven 12.2/17.9/12.8, unstirred 13.8/12.0/7.1, both 15.4/10.8/4.6). The table prints rung 12 only; rung 11, which the lines ask to be shown, is left to the log.
4. [limits, what moved together] "One thing changed at a time" also moved the ruler measured against the stirring level: 1 F / theta* = 1.6 base and loss, 2.0 unstirred, 1.9 uneven, 1.7 both. The bare coupling c also moved (0.54 to 2.7 times base at fixed R). The ruler is a known dial, so "unstirred" and "uneven" are not separated from it. Rung parity (findings 1, 3) was not turned apart from anything.
5. [limits, claim 4] Numbers confirmed: 17 of 20 cells within 5% at rung 12 on .6 F; 60 of 60 nets nearer than pairs. It also holds at rung 11; at rungs 9, 10 it is 57 and 59 of 60. "Nothing forces the ruler" stands.
6. [minor, claim 6] Git order is as stated for lines, programs and Ada's case. But 72 whole-ladder readings of the three first cases (4d805d1) were committed before case both and the yardsticks were added (543bbe4), and cuts with their misses against the first truths (3ab2726) before the redo note (9ae54a8). "Unread" cannot be checked. hard_read.py was written after the numbers; it does implement the lines.
7. [minor] hard_read.py does not screen the base cells for negative energy. I did: all 24 base solves, rungs 7-12, are positive (least 1.16). "No impossible energy" holds.
8. [no fault] Redo of truths was harmless: from the first truths and the cuts at 3ab2726/35dd8e2 no cell changes verdict and no net changes nearer/not nearer. 13 redone, 12 plus 1, as stated. One rerun (loss all 8 draw 2, step .1, 100000 paths) reproduces the committed line exactly.
9. [no fault, claim 5] Pair closure by my own route (the non-stationary direct-interaction equations marched in real time from a Gaussian start, no FFT, no iteration; ragnfrid/mydia.py): all 60 nets within 0.7% of theirs at steps .05/.025, and 0.16% on the worst at .025/.0125. Three further starting energies at the same step give the same answer on 8 nets, unstirred ones among them. Energy balance closes with step. The other-solution trouble of push/real-waves does not show here. hard.md's caveat "one start only" can be answered for these nets. The declared miss of the 1e-6 balance control does not matter at this size.
   Fairness: both are scored against the same truth by the same worst energy. Pairs carry no ruler and no rung; the cut is held to the worse ruler at an even rung, which is where its 1 F swing peaks. That is what the lines fixed, not a bias against pairs.
10. [no fault] Reruns of one "far", one "whole" and one "pairs" case reproduce the logs.

WHAT THE RESULT MAY CLAIM (screen-grade: ten waves, made-up couplings, energies only, no shear)
- "By its frozen lines, at rungs 11-12 and on the worse of two rulers: near with unequal losses at R = 8 on both families (also the base on ring 8 and all 8, 32); fails on unstirred/ring/32, uneven/ring/32, uneven/all/32, both/ring/32; no negative energy; the rest can't tell."
- "At rung 12 the cut is nearer than pairs in all three draws in 8 of 16 hard cells, and on all at R = 32 pairs are nearer in 11 of 12 hard draws; at rungs 11 and 13 the cut is nearer in all 12."
- "The pair closure with whole memory used here is correct on these nets."
- "On .6 F alone, which does not count, the cut does much better."

WHAT IT MAY NOT CLAIM
- That the rungs rather than the four waves are to blame, at n = 10 or rung 12, or that "the hard cases slow the rungs, not the waves".
- That on all at R = 32 the cut has bought nothing, without "at rung 12".
- That uneven stirring on all at R = 32 defeats four waves at a time.
- That any miss quoted here is converged.

FOR THE OWNER, one sentence: On the hard toy nets the four-waves method does miss in several places, but whether it beats the older pair method depends on which depth you stop at, and we do not yet know whether the depth or the four-wave limit is to blame.

NOT CHECKED
- tools/verify_logs.py (programs are .txt). Rerun of all 192 cut lines and 96 whole lines (samples only). The step .05 half of the truth rerun.
- Rungs 13-14 for R = 8, base and "near" cells; my whole-against-four runs are draw 1 and ring 32 (rungs to 10 also for two "all" nets, all 4.1-8.3% at rungs 8-9 and 3.4-4.6% at rung 10). No rung past 14, so where the cut settles is not known.
- The truth solver by an independent code; partners.md beyond its judged report; joined-part work; ruler pages.
- No closed file opened; nothing in the repository changed. My programs and outputs are in /tmp/claude-0/s/982888984227/scratchpad/ragnfrid/. All my processes have ended.
