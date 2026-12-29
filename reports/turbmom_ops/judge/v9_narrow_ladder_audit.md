v9 narrow ladder
JUDGE REPORT  mode=AUDIT  item=v9 narrow ladder  commit=549100e  (Gyda)
VERDICT: UPHELD WITH LIMITS
The line verdict (can't tell at R = 8 and at R = 32) and the numbers reproduce, but the account of how R = 8 failed is wrong, and "each length is a new draw" is false (claim 4 is not upheld).

FINDINGS (most serious first)

1. [decides claim 4] The longer rings are NOT new draws. ring() (local.py.txt) draws normal(size=3) trio by trio from the seed, so ring 14 and ring 20 repeat ring 10's coefficients and append more. I compared them: all 30 coefficient entries of ring 10 are identical in rings 14 and 20 (both seeds); 24 of 30 couplings are identical including wave numbers, the other 6 being the two trios that wrap. The committed truths show it (seed 22, R = 8, waves 3 to 8: n=14 and n=20 agree within 1.3%). narrow_lines.md ("A longer ring is a new draw"), narrow.md ("Each length is a new draw, so this mixes length with luck") are both wrong. What n mixes is the seam moving, and a maximum taken over more waves. In draw 21 the worst wave at M = 11, 12 is wave 5 at n = 10, 14 and 20, the same wave with the same neighbours; so the three lengths are not three separate tests. In draw 22 the large change (+2.1, +3.1) comes with the worst wave becoming wave 13, which ring 10 does not have.

2. [decides the wording of claim 1; verdict unchanged] R = 8 did not miss "by half a point" at two cells. It failed "reaches the truth" in two ways.
 a. Four cells are above 5%, all draw 21, 1 F, wave 5: n=10 M=12 5.45; n=14 M=11 5.31; n=14 M=12 5.03; n=20 M=11 5.45. narrow.md names only the first and last; its table shows 5.0 for 5.03.
 b. The lines' second condition (miss at n=20 at most 1.5 points above n=10) also fails: draw 22, M=12, .86 to 3.00 = +2.14 (+2.04 taking the worse ruler). narrow.md never mentions this condition. Its own table (.9 and 3.0) shows it.
 "Missed the pass at R = 8 by half a point" (narrow.md lab entry, page.md change, roster line, commit title) is therefore wrong.

3. [limits] The R = 8 margins are partly inside the truth's error. The truth gate is 1% per energy. I made my own truths for 10, 14 and 20 waves, R=8, seed 21 (Heun scheme, step .0075, 64000/64000/48000 paths, standard error .10 to .15%); they agree with the committed ones within .66%. Misses of wave 5 against mine: n10 M11/12 4.81/5.35; n14 5.50/4.86; n20 5.34/5.10. So the cells at 5.0 (n14 M12, n20 M12) fall either side of the line; the cells at 5.3 to 5.5 stay above. The "R=8 fails" conclusion survives. Differences between misses of about 1% (the .9 to 1.6 cells on .6 F) are not resolved.

4. [limits claim 2] "Part of what is left is rungs" is true only in the weak sense that the number still moves. It says nothing about where it goes, and the narrow ladder at fixed width can settle away from the truth. I ran n=10, ruler 1 F, past rung 12 (own program):
 - k=4, to M=18: draw 22 R=8, odd 5.5, 6.4, 6.9, 7.1, 7.2 and even 8.4, 7.9, 7.6, 7.5, 7.4: it settles near 7.3% off. Draw 22 R=32: 13.3 and 14.8, closing near 14. Draw 21: R=8 4.5 and 5.5; R=32 7.2 and 12.7, both still closing, both on the same side of the truth.
 - k=5, to M=16: draw 22 R=8, odd rises 1.96, 2.55, 2.96 and even falls 4.52, 4.05, 3.80: heading to about 3.4% off, not zero. The other three cases are still falling.
 - k=6: not settled (draw 21, R=32: 6.9% at M=13; draw 21, R=8, wave 5: +3.36 at M=13 after -5.45 at M=12). Where k=6 ends is not known.
 A miss that falls from rung to rung is no sign that rungs are what is left: k=4 falls on even rungs in all 24 rows from M=8 to 12, and in the cases I carried further it still ends off the truth.

5. [limits claim 3] "k = 4 is too narrow" is supported, more strongly by finding 4 than by the page's evidence. "In the second draw" is incomplete: at n=20, 1 F, odd rungs also rise from M=9 to 11 in the first draw (R=8 4.28 to 4.50; R=32 7.29 to 7.92). The lab entry's diagnostic ("too narrow a window shows as a miss that stops falling") did not show itself on even rungs at M <= 12.

6. [minor] "In the second draw k = 6 is nearer than k = 4": correct. Not said: in the first draw at M=11, k=4 is nearer than k=6 at both R (4.50 v. 5.45; 7.92 v. 9.69), so that draw meets the third row at one rung.

7. [limits] The R = 8 verdict hangs on the ruler. On .6 F alone R = 8 would meet "reaches the truth" (all k=6 cells <= 2.6 at M=11, 12; growth at most +.64). The lines fixed "worse counts" beforehand, so 1 F rightly counts; nothing forces either ruler, as the page says. 1 F is not the worse one in every cell (.6 F is worse in 11 of the k/n/draw cells at M=11, 12; for k=6 only .96 v. .86), with no effect on a verdict.

8. [minor] "-.5 to +3.1 points" is correct (-.46 to +3.09, 1 F, k=6). "24 and 21 of 24", "1.2 to 3.8%", "85" and the unknown counts are correct. The write-up's tables omit k=4, 5 at n=10, 14 and the steps and residuals; the log has them. No ledger assumption is named (labelled SCREEN, so not evidence for a law).

ANSWERS TO THE OTHER QUESTIONS
- Lines read as written: the row logic is right for every row; "can't tell" at both R follows and no other row applies. R=32 "doesn't reach" needs >10% in both draws at n=20: 10.8 (M=12) and 7.5.
- Tables against logs: the values match.
- Reproduction: check output identical to the committed log; all 72 cuts reproduce to the printed digits; truth 10/8/21 step .1 identical.
- Window basis: right and each function once. My independent count and build give 123431 (n=10, k=6, M=12), 247521 (n=20), 9136, 13651; 225,792,840 = C(32,12). My own build and solver give the logged misses for 10 and 14 waves (seed 21, R=8, k=6). The control covers only n=10, M=7.
- Redo: harmless. It was triggered by the truth's own noise in four cells, both sets are kept, and scoring with the first set changes no line verdict (largest changes about .6 point; R=8 cells over 5 stay the same four).
- Moved together: ring length with the number of waves maximised over (and nothing new near wave 5); not separate draws. R, ruler, k, M were turned separately. k=6 on a ring of 10 is 6 waves of 10, hardly narrow there.
- Lines before program: 0c33d5f (17:01) holds the lines and no program or log; results at 549100e (17:07). I saw no earlier truth for these rings in that commit; I did not search all history.

WHAT MAY BE SAID
- By the lines: can't tell at R = 8 and at R = 32.
- On these two nested ring families (10, 14, 20 waves), windows of 6 at rungs 11 and 12 are .9 to 5.5% from random-path energies at R=8 and 4.4 to 11.1% at R=32 on the 1 F ruler, against 41 to 85% for "all equal". Numbers near 1% are at the truth's own noise.
- R = 8 failed on four cells above 5% (one wave of one draw) and on the growth condition in the other draw.
- At k=6 the miss was still changing at the last rungs.
- At k=4 (and in one draw at k=5) more rungs did not bring the 10-wave ring to the truth in my screen-grade run (M up to 18 and 16).
- 247,521 functions against 225,792,840.

WHAT MAY NOT BE SAID
- That R = 8 missed by half a point, or nearly passed.
- That each ring length is a new draw, or that three lengths are three tests.
- That what is left at k=6 is rungs, or that the narrow ladder tends to the truth.
- That the change with length is luck, or that accuracy is independent of length.
- Anything for other nets, other stirring, more partners, anything but energies, or a flow.

ONE SENTENCE FOR THE OWNER
On small made-up rings the shortcut of looking only at nearby waves gets within about 5 to 11 percent of the true energies, which by our own rules is neither a pass nor a fail, and it is not yet shown that pushing further would close the gap.

NOT CHECKED
tools/verify_logs.py itself (I ran the committed programs directly and compared); truths other than 10/8/21 by the committed program, and my own truths for seed 22 or R=32; my own ladder build at n=20 (its integer keys overflow; the committed program was used); the higher-rung runs at n=14, 20 or on .6 F, and k=6 above M=13; the earlier judged pages beyond what is quoted; full git history for earlier sight of these truths. My findings 4 and 3 are one hand, screen-grade. Nothing closed was opened; nothing in the worktree or main checkout was written. My scratch folder gyda/ is removed; only this report remains.
