JUDGE REPORT  mode=DERIVATION and AUDIT  item="memory under shear"  commit=6c4de586. Adelheid, 2026-12-26
VERDICT: SOUND WITH LIMITS (derivation), UPHELD WITH LIMITS (numbers). One sentence fails: the last of claim 7.
Reason: every number I recomputed stands, the unforced part by a third program of my own; but the stirring wave number in claim 7 is only another Reynolds number, and several wordings are wider than their evidence.

## Verdict per claim
| # | Verdict | Core |
|---|---|---|
| 1 | UPHELD WITH LIMITS | true for the rate, not for the memory along a moving wave |
| 2 | UPHELD WITH LIMITS | a limit q/k -> 0 with stated conditions; "very long" isn't one |
| 3 | UPHELD, wording limits | exponent 0.1184 from a third, own program |
| 4 | UPHELD | firmer than it says: 0.0863 and 0.1184 by my program |
| 5 | UPHELD WITH LIMITS | signs confirmed by my program; "decided" covers four cases plus 1c and Kaneda, not all |
| 6 | UPHELD WITH LIMITS | fair partner, but for one stirring setting, not "the" partner |
| 7 | numbers UPHELD, inference NOT UPHELD | at fixed R_lambda the answer moves far less |
| 8 | UPHELD WITH LIMITS | one source says the opposite; coverage is partial |
| 9 | UPHELD WITH LIMITS | "need the average of four" only as written in (17); Form S's death rests on one of two routes |

## Findings
1. [decides claim 7] **k_f and R_lambda were moved together.** The bench doesn't assume 0.006: it solves for k_f until R_lambda = 284 (`turbmom_v2_memory_bench.py` at 8023430, `RL = 284.0` and the loop in `job`). R_lambda 381 and 216 aren't this simulation. Ottokar's program, my runs (his medium grid, Stehfest 12), S t = 2:
   - Read at the same k/k_f and at the same time counted in turnovers at k_f, 0.004, 0.006, 0.009 give C1 0.243, 0.243, 0.241 and C2 0.135, 0.133, 0.131. The three values of claim 7 are one curve in distance and time; nothing in them is about how the stirring was done.
   - Fixed R_lambda = 284, other stirring shapes (k_f solved each time):
     | log-normal width | 0.1 | 0.3 | 0.6 | 1.0 | sharp below, power-law tail above |
     |---|---|---|---|---|---|
     | k_f | 0.0063 | 0.0061 | 0.0055 | 0.0043 | 0.0048 |
     | C1 | 0.239 | 0.247 | 0.277 | 0.326 | 0.245 |
     | C2 | 0.132 | 0.131 | 0.125 | 0.108 | 0.134 |
     So shape matters by up to 0.09 in C1 (0.03 up to width 0.6), against 0.22 in claim 7. Width 1.0 stirs much below the simulation's lowest wave (0.0043). All stay below 0.44.
   - What does show that stirring matters is the archive's kept/stopped pair, 0.245/0.133 against 0.385/0.052 (P1), not claim 7.
2. [supports 3, 4] **Own program for the unforced part.** Plain 3 x 3 tensors at one wave, own quadrature and tail, leg memory and its lopsided part on a logarithmic age grid; no code of either program. Written after reading both, so not blind. Two grids:
   | strength of the pressure's lopsided answer | 0 | 1/2 | 1 (1c, Kaneda full) |
   |---|---|---|---|
   | exponent above k^(-2/3) | 0.0552, 0.0548 | 0.0867, 0.0863 | 0.1189, 0.1184 |
   | its C2/C1 | -0.557 | -0.566 | -0.576 |
   Forced pure form for 1c: C2/C1 = -0.215 (theirs -0.2155, -0.2151).
3. [supports 3] **Could it be something shared?** No candidate survives.
   - Page: its (1) to (5) equal (1) to (5) of `equation.md` with the cap removed; choice 8 is carried over.
   - Unknowns: 2A PSP + B (n.S.n)P is complete for a solenoidal, mirror-symmetric average linear in the strain; the turning part drops out (Ottokar's test, rerun: 1e-16).
   - Range ends: the exponent is found with cut ends (Annika, two ranges), analytic tail (Ottokar), own tail (mine).
   - Stirring shape: at k_f = 6e-5 with widths 0.1 and 0.6, C1 at 10, 30, 100, 300 k_f is 0.388, 0.338, 0.280, 0.212 and 0.388, 0.330, 0.269, 0.200 (0.382 to 0.203 at 0.3). The drift stays; its size shifts a little.
   - Is it in the finite solutions, not only in the determinant? The distance from the pure form in Ottokar's 6e-6 run grows with local exponents 0.108 to 0.121 (C1) and 0.122 to 0.115 (C2).
   What stays shared: the equations as the closure. Nothing here says real turbulence does this.
4. [minor] **Fairness of the comparison.** Fair in effect. The lines were fixed after the first program's numbers were known to the lead (0af7e9d before b32250b), so they aren't blind; the page told Ottokar to look for an unforced answer near zero, but gave no value or sign. Differences (0.001 to 0.005) are far inside the lines (0.015 to 0.03), so the lines carry nothing. The 0.0972 to 0.0319 repair is right: S times the simulation's Kolmogorov time, 0.5 x 0.0638.
5. [limits 3] "Falls off as k^(-2/3 + 0.118)" is true only of the lopsided part *relative to the round part*; the claim doesn't say so. 0.408/0.035 also belongs to R_lambda near 285, a small effect: the same window at k_f = 6e-6 gives 0.416/0.039. "Not a constant of the form" is right. The pure form 0.755/-0.162 isn't its constant either: no stirred range goes to it.
6. [limits 1] Follows: a scalar linear in a traceless gradient, its history, or the lopsided average it makes, vanishes; turning offers no scalar. "Steady" isn't needed, round is. Missing from the wording:
   - it is the *rate at a given present size*. Along one wave the flow has moved, the fading changes at first order: 0.258/0.120 becomes 0.245/0.133 (`shear_and_memory_eighth_examine.md`). As written, "a memory rate can't change" invites the wrong reading;
   - a rate going as the size of S is excluded by "smoothly", and vanishes only in the limit;
   - 1c's own fading depends on direction, so claim 1 doesn't apply to 1c's lopsided part.
7. [limits 2] Follows. I recomputed the split by direct distortion of R ~ k^s: 0.8000, 0.5000, 2.0000 at s = -11/3, -3, -5. `prog1.py` replays identically. Missing from the wording: the limit q/k -> 0 (error 20% at 0.1); R_q far above R_k (falling spectrum); Gaussian source with all three products under one memory; each leg's round memory a number times P_k; s the local slope; "C2/C1" here means the trio contracted to the long swirl's gradient. It isn't the closure's answer to a long swirl or to a main flow. The three memories needn't even multiply: one number per trio suffices, so the claim is no test of multiplying.
8. [limits 5] **Now two programs.** Mine: held 0.5995 and 0.615 (slower by 0.067, 0.052); rate following each wave's energy 0.677 and 0.6915 (faster by 0.010, 0.025). Half the response gives 0.639 and 0.6545: the sign turns with the response alone, which is the claim's point. `zero_own.py` replays identically. But:
   - the paper prints 1.351 and 1.366 and states an error below 0.002; both our programs give 1.344 to 1.345 and 1.358 to 1.359. That gap of 0.007 is unexplained and is as large as two thirds of the smallest margin (0.010). "Reproduced" holds to 0.007, not to the paper's error. By the printed values the margin is 0.018 and 0.033; the sign is the same;
   - "is decided by" is shown for exponential and bell-shaped memories, inviscid, endless range, l = 2, and for 1c and Kaneda. It isn't a theorem on closures. The claim itself was found after the fact, with no line written before.
9. [limits 6] **The fair partner.** S t = 2 at the simulation's sizes and R_lambda. `ideas/round_4/marks.md` tags 2.2 "endless", but its own note under the table says 2.2 and 2.3 copy the finite range, and the measurement is a mean over k = 4 to 16 at S t = 2. The settled value answers another question (0.407 against 0.243, "far from settled"); the endless one is never reached. "That ... is the fair partner" is too narrow: `marks.md` asks for stirring kept *and* stopped, because the letter doesn't say.
   - **Known:** the parent run was forced; the start field was cut from it; two runs, one start field implied; loss 0.0712, R_lambda 284; means over 13 shells.
   - **Unknown:** whether forcing went on under shear, its shape, the time of the loss in xi, the lopsidedness of the start field, the chance error of the mean (0.035 is an estimate). The cap in a decaying state isn't computed; `weak_shear_miss_design.md` says it acts at order one there.
10. [limits 6] **The miss as it stands.** Kept: 0.243; stopped: 0.385; five shapes: 0.239 to 0.326. All are below the pass line 0.44. By `marks.md` it is "no decision" (below the kill number 0.28 in one setting only). That reading was written with 1c's two values known, and says so; it adds a condition to round 4's kill line, which has no second setting. I move neither.
11. [limits 8] The spread (1.1, 4/3, 1.38 +- 0.10, 1.5 to 1.8) does lie on both sides of 4/3. But L'vov, Procaccia & Tiberkevich claim "excellent correspondence" of their faster exponents with experiment, and Yoshida et al. find k^(-13/3) agrees. The claim is our reading of a partly read set (one source by eye, one by summary).
12. [limits 9] "Trios with like-sized partners need the average of four swirls" holds for the loss written as pair returns, (17); `marks_card.md` (e) allows no more. After the reply the thin corner is known only through the answer to that long swirl, and for these closures not through weak shear. "Whether the two gaps have one cause is open" is right and not too narrow.
13. [limits 9] **Form S.** Dead by d4 as written, (13) against (14): apart by 0.476, line 0.16. But (14) is the pure-form answer that stepping never reached (C1 0.053 against 0.444) and that the reply calls not a fair own answer. By stepping, the least distance inside the range is 0.356 - 0.189 = 0.167, just over the line, and C2 was still climbing with k. So its death is by its line, not robust by the other route. d1 is "no decision". It couldn't answer the shear question anyway (length only by construction).
14. [minor] **Lines and choices.** No line was moved: `marks.md` and `marks_card.md` have one commit each, before the test's commit. Declared, not blind: `marks_card.md` was written knowing its (c) would be crossed; `marks.md` knew 1c's values. k_f = 0.004 and 0.009 stood on the page before Ottokar ran (b32250b). The unforced part was found without a line ("unmarked", said openly) and then met lines in a second program. No number in a rule was chosen; none of this sets one.
15. [minor] The programs lie as `.txt` with folder-bound imports, so `verify_logs.py` can't run them; I ran copies. These logs are screen-grade, not verified results.

## May be claimed
- Claim 1 for the rate at a given size, round start, limit of weak shear. Claim 2 in the limit q/k -> 0 with the conditions of finding 7.
- "The closure's own equations (1c without cap; Kaneda's theory with its memory changed) have a slow unforced lopsided part: 0.118 and, at half strength, 0.086 above k^(-2/3), relative to the round part. Three programs." So 1c has no weak-shear constant in any stirred range computed.
- 0.408/0.035 with its distance (3 to 11 k_f), R_lambda 285 and "settled".
- "Among closures with multiplied memories both signs occur; in the cases computed the sign turns with how the memory answers lopsidedness."
- "At S t = 2, at the simulation's sizes and R_lambda, form 1c without cap gives 0.243/0.133 with stirring kept, 0.385/0.052 stopped; C1 is below the pass line in both, and in five stirring shapes." The miss is one of start-up near the stirring, against one simulation.
- Form S fails its own line d4. No law was found on this route.

## May not be claimed
- That the simulation's stirring could move C1 between 0.146 and 0.363, or that claim 7 shows how much stirring matters to the mark.
- That 1c is refuted by weak shear, that the miss is explained or excused by the unforced part, or that 0.408 or 0.755 passes, fails or replaces 0.243 on mark 2.2.
- That real turbulence has, or lacks, a slow part; that multiplied memories contradict themselves; that claim 5 is a theorem; that the published 1.351 and 1.366 are reproduced within their stated error.
- That a law can't be derived, or that four swirls are needed whatever the route. That Form S's death says anything about one-rate laws at large.

## Ran, and not checked
RAN (copies in my own folder, removed): own tensor program (claims 3, 4, 5, two grids each), direct distortion (claim 2); replays of `prog1.py`, `zero_own.py`, the first grid of `zeroexp.py` (all identical), Ottokar's case C (medium grid) and `test_geom.py`; stirring shapes, k_f scaling, long ranges with his `finite.py`. Read the L'vov paper in part.
NOT CHECKED: P1 and P2 (not rerun); stopped stirring with other shapes; Annika's bench and (ii) runs; Form S's programs (logs only); Ottokar's wide long run; the cap; the letter, Yoshida et al. and the other sources of claim 8; the statement that our own work has no earlier hit; stability of the settled states.
CLOSED FILES: none opened. One early file-name search ran over the whole worktree and may have scanned closed files; it printed 20 names, none closed. A second broad search was refused by the permission check and not repeated.
