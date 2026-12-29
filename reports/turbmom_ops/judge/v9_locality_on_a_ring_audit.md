JUDGE REPORT  mode=AUDIT  item=v9 locality on a ring  commit=5429081
VERDICT: UPHELD WITH LIMITS
The runs reproduce, the cut is built as described, and claims 1 and 2 follow from the lines; claim 3 is overstated, claim 4 is a counting fact rather than a result about reaching accuracy, and one quoted number is mislabelled.

RULING ON THE CLAIMS
1. Local at R = 2; can't tell at 8 and 32: upheld on the pooled reading, for energies, n <= 12, 2%. "The width grows with exchange" only in part (findings 3, 4).
2. At 8 and 32 the width doesn't follow the rung to M = 9 (n = 10): upheld. It also holds at thresholds 0.5, 1, 3, 5 and 10%.
3. Misses hardly change with M on one parity: not upheld as worded (finding 2).
4. Unknowns grow as n times a power of M set by k: true as a count, not evidence that accuracy comes at that cost (finding 5).
5. "How far this reaches": right in what it says, incomplete (findings 1, 6).

FINDINGS (most serious first)
 1. [limits] The reference is not settled at the 2% scale. With my rerun using the committed functions (n = 10; R = 8 and 32; six of the eight follow-up runs), the whole ladder's largest energy change over all ten waves is 9-50% from M to M+1 and 2-9% from M to M+2 (same parity). The width is measured to 2% against this. local.md says "near the ladder isn't near the truth" and quotes one pair (2.79, 2.48); local_rung.log.txt records no ladder values at all. Claims 1 and 2 are about cutting a given rung, not about the chances.
 2. [limits; decides claim 3] "Hardly change" is false as a general statement (local_rung.log.txt). At k = 3, R = 32, first draw, .6 F: 4.7, 6.6, 8.2% at M = 5, 7, 9. At k = 7, second draw, 1 F: 0.22, 0.55, 0.77%. At k = 6, R = 8, second draw, .6 F: 0.43, 0.73, 0.85%. The one example quoted (11, 10, 8.9) is a falling one. Median max/min across one-parity sets is 1.15-1.32 for k = 3 to 7.
 3. [limits] The lines' header says every row is reported "for each R, M and ruler by itself", while the "local" row asks for both rungs and both rulers. local.md pools M and reports no verdict by M. Read by itself, M = 7 meets "local" at R = 8 and at R = 32 on both rulers (k* 5-6 at n = 12, moves <= 1); M = 6 is "can't tell". The two readings differ, and only one is shown. Note also that at n = 8 the program's k* can't exceed 6, which is one window short of the whole ladder, so "moves by at most 1 from 8 to 12" is weak there.
 4. [limits] "Width grows with exchange" (2 to 32, n = 12) is +3, +2 at M = 6 on .6 F and on 1 F, but +2, +1 on M = 7 .6 F and +1, +1 on M = 7 1 F. So the lines' "2 or more" clause fires at M = 6 and not on every M. "Elsewhere by 1 or 2" (local.md) is false: n = 8, M = 7, 1 F, first draw has k* = 5 at R = 2 and at R = 32, a rise of 0.
 5. [limits] Claim 4. The count of functions of degree <= M in some window of k is 1 + n C(M+k-1, k) once the ring is long compared with k (I checked n = 14 and 20 by enumeration). That is algebra of the cut and needs no run. What would make it useful, k fixed as n grows and as exchange grows, is "can't tell" for n at R = 8 and 32, and k does rise from R = 2. At the sizes run the saving is small near k*: n = 10, M = 9, k = 6 keeps 29851 of 92378, k = 7 keeps 59401.
 6. [limits] What moved together: a window of k also limits the number of distinct waves to k. I ran the other cut, "at most s waves, anywhere" (n = 10 M = 6, 7; n = 12 M = 6; R = 2, 8, 32; both draws; 1 F). It reaches 2% at s = 4 or 5, and it too barely moves from M = 6 to 7 (s = 4: 0.48 to 1.1, 1.2 to 1.6, 1.9 to 2.0). The window reaches 2% with fewer unknowns in all 18 cells, so nearness does carry something. By a large factor at R = 2; at R = 32 sometimes narrowly (n = 10, M = 6, second draw: window k = 7, 6871; count s = 5, 7798). The write-up has no such control, and its data alone do not separate "near" from "few".
 7. [limits] Threshold, from local.log.txt, pooled rule: R = 8 is "local" at 3, 5 and 10% and "can't tell" at 1 and 2%. R = 32 is "local" only at 10% (of 1, 2, 3, 5, 10). R = 2 is local at 1% and above. "Can't tell" belongs to the 2% choice.
 8. [minor] Waves apart (my rerun; every wave here is stirred, F = 4 or 1, there is no unstirred one). The F = 1 waves mostly set k*. On the F = 4 waves alone, R = 32, second draw, 1 F, k* = 6, 5, 6, 7, 6 for M = 5 to 9, so k*(8) - k*(6) = 2: that subset alone would not pass the follow-up row.
 9. [minor] Wrong label. "At R = 32 the whole ladder's own first energy is 2.79 at M = 6 and 2.48 at M = 7 (first draw, 1 F)". Those numbers are n = 12, seed 22 (second draw), .6 F. The first draw, 1 F, n = 12 gives 4.26 and 4.15.
10. [minor] Lab book: "5 to 7 at R = 8 and 32" omits a 4 (R = 8, first draw, .6 F, M = 6, n = 12).
11. [limits] page.md "For Ada" says the ladder "may be cut to windows of 5 to 7 neighbouring waves at 2%". It is labelled unjudged, but leaves out that dependence on ring size is "can't tell" and that the 2% is against an unsettled ladder.
12. [minor] "Slightly wider windows": each term of the law widens a window by at most 2 waves (it can act on either side). On a ring of 10 that is not small beside k = 6. The Galerkin cut drops those terms.

CHECKS THAT PASSED
- Both committed programs rerun in full: all 72 rows of local.log.txt and all 40 of local_rung.log.txt are identical.
- My own ladder (own basis, couplings from the same seeds, own matrix elements, own window width) for n10 R32 seed22 1F M6 and M7, and n12 R8 seed22 1F M6: the same differences, unknown counts and ladder energies to the printed digits.
- Both k* tables match the logs entry by entry. The counts "9415 of 18564" and "72 rows" are right.
- Lines precede results in the commit order (209b06c before 2821764; follow-up lines in 2821764 before 5429081, not edited after).
- Energies being easy is not the explanation. Sum of (F - E) = 0 holds exactly at every width, which fixes the total only. Against the effect of exchange, max|E-full| / max|full-F| at R = 32 is 7-26% at k = 3 and 0.5-5% at k = 6.
- k* as coded is what the lines define.

MAY BE SAID
On a ring of 8 to 12 waves where each wave meets four others (equal losses, stirring 4 to 1, two coupling draws), cutting the equal-energy ladder at a given rung to windows of neighbouring waves changes no wave's energy by 2% or more with windows of 4-5 at weak exchange and 4-7 at exchange 4 and 16 times stronger. At weak exchange that meets the pre-set "local" mark; at the stronger two, whether the window grows with the ring can't be told. On the ring of 10 the window needed did not grow from rung 5 to 9. To reach 2%, the neighbourhood cut needed fewer unknowns than merely limiting how many waves act together (judge's own control, n = 10 and 12, M = 6 and 7).

MAY NOT BE SAID
That averages or the lasting chances are local. That the narrow ladder is accurate, or that the ladder can now be taken to the rungs strong exchange needs. That the width is independent of the number of waves at strong exchange, or of the exchange. That the misses hardly change with M. That "5 to 7 neighbours" carries to other nets, other accuracies, other averages than energies, or any flow.

FOR THE OWNER, IN PLAIN WORDS
On a toy ring of waves you can ignore links between far-apart waves and get nearly the same answer as keeping them all at the same level of detail, but that level of detail is not yet itself accurate, and nothing here shows it works for a real flow.

NOT CHECKED
- No truth run (random paths) on the ring, so no statement on distance to the true chances.
- tools/verify_logs.py not used (the programs are .py.txt); replaced by direct rerun and sorted diff.
- Per-wave values and ladder changes not rerun for R = 8 on .6 F (two of the eight follow-up runs).
- Run times and whether anything was tried before the lines can't be seen from commits.
- Gudny's published-literature lines, and the rest of page.md, not audited.
- My own scratch programs were removed after the run; no file in the worktree was changed (git status clean).
