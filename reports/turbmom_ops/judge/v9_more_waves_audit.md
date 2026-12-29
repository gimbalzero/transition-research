JUDGE REPORT  mode=AUDIT  item="v9 more waves"  commit=94576dc
VERDICT: NOT UPHELD (as the page wants to use it)
The runs reproduce, the table's cells match the logs and per-wave "level" stands, but claim 3 and points 2 and 3 of the draft recommendation go beyond or against the record, and the per-trio "climb" leans on the even rungs' swing.

FINDINGS (most serious first; paths in reports/turbmom_ops/push/v9-chances-in-motion/)

1. decides. The per-trio climb, and with it claim 3, depends on rung parity (waves.log, waves_past_lines.log). Least rung within 10%, read on odd and on even rungs separately (ruler 1 F, draws 11/12, n = 4, 6, 8):
   R = 8:  odd 7,9,9 / 7,9,9   even 8,10,12 / 8,10,12
   R = 32: odd 7,9,3 / 9,9,5   even 10,12,over12 / 10,12,over12
   At n = 8, R = 32, odd rungs 3 to 11 miss 9.6, 8.8, 8.0, 7.3, 6.5% (draw 11), while even rungs 4 to 12 miss 38, 27, 20, 15, 12%, all worse than the "all equal" guess (10.3%). So on odd rungs the need falls with n at R = 32 and rises by 2 at R = 8 (the lines' "can't tell"). The lines count all higher rungs, so by their letter the climb stands. As a statement that the ladder needs more rungs it is not robust. The page does not mention the swing. That cell is also nearly empty: the guess is already at 10 to 12%.

2. decides (claim 3). "Ordered by what a wave feels, the rungs agree across n = 4, 6, 8" (waves.md:21).
   - The arithmetic is right as a net average: factor trios/n = (n-1)(n-2)/6 = 1, 3.33, 7 per trio, and 1 per wave. Single waves spread about it.
   - At R_felt = 8 and 32 the n = 4, 6, 8 points are the per-wave result itself (at n = 4 the families are one net). The only cross-family point is n = 6 trio at 27 against 32, and one of its two draws doesn't count (footnote a).
   - n = 8 per trio (56, 224) has nothing at a like R_felt. 56 and 107 both reading 11 is a factor 2 apart.
   - On the .6 F ruler it fails: at R_felt = 32, n = 8 reads 7 against 5 and 6 at n = 4 and 6.
   - On odd rungs the order is not monotone: 224 needs 3 to 5, 27 needs 9.
   "Needs no separate cost for the number of waves" is not shown.

3. decides (draft point 2, waves.md:28).
   - "Tried here, on nets of three to eight waves: a positive cut, a chain, a bridge, least departure, whole exchange, a ruler from the tail." None of these six went to eight waves. The positive cut and the chain are one trio (page.md 5b, next_rank.md C), the bridge and the ruler are four-wave nets, P and W stop at six (pace.log). Only D was run at eight.
   - "None settles at strong exchange" is not what was judged. The pace judge allows "don't get every energy within 5% by rung 14" (pace.md); P's settling is stated there as a theorem that is kept; D settles on net A and is level here per wave; the chain converges at c²F = 4 for both energies up to F = 16 (next_rank.md D, unjudged).
   - "An exact cut of the whole law" is also what point 1 keeps (D), and a crowd of single flows is one too (page.md section 4), with positive chances and cost about n.
   - "A ruler from the tail" is a choice of ruler, not a cut.

4. decides (draft point 3, waves.md:29).
   - "The one idea whose cost doesn't go as n^M" is false on the page's own record: low-rank cuts (next_rank.md, top: "no longer as a power of the whole"; page.md section 6), a crowd of flows (cost about n), and the chain for the mean (K numbers, next_rank.md B).
   - Candidate 3 is candidate 1 restricted to clusters (gudny_candidates.md). Candidate 1 (P) was run and judged not within 5% at R = 32. In pace.log, net A, ruler 1 F, R = 32, it misses 88% against 31% for the guess (13% on .6 F). The point does not say so.
   - "Nets where a wave meets few partners" lowers the felt exchange, which claim 3 names as the difficulty.
   - waves_lines.md gives locality as next only if both families are level. They were not, so point 3 does not come from this test.

5. limits (claim 2). "Can't tell as run; with the run past the lines the climb applies" is half the reading.
   - As run, n = 8 trio at R = 8 misses 11.1 and 11.2% at rung 10. The lines say "not reached counts as more than the last M", so M10 >= 11 against 7: the climb row already applies beside "can't tell". Nothing about R = 8 hangs on the extra run.
   - Past the lines, R = 32 misses 12.0 and 13.2% at rung 12, so M10 >= 13 against 9: the climb row applies there too. "can't tell for that R" (not reached) also still applies and is not listed, though the lines require every row.
   - The table's "over 9" should read over 10, and "over 11" over 12.
   - The rise of exactly 4 at R = 8 rests on 11.1 and 11.2 against a 10% line. With a 12% line it is 2 and 3.
   - On the .6 F ruler R = 8 rises by 2 in both draws and R = 32 by 4 and 3, so the row would not apply. The better-ruler caveat is printed for per wave (waves.md:16) and left off the per-trio bullets.
   - Using the extra run is acceptable if labelled: it extended all four n = 8 trio runs, both rulers, and can be read as inside "as far as memory allows".

6. limits (claim 1). Holds by the lines. It is for made-up nets with all losses equal, 4:1 stirring, every trio coupled, n = 4, 6, 8, two draws, energies only, 10%. At 5% (M5, which the lines say is shown; it is left out of the table) n = 8 is mostly not reached on 1 F, so level is not shown there. On odd rungs alone, R = 32 draw 11 reads 7, 9, 9. Per wave also thins each trio (1, .3, .14 of the n = 4 strength), so partners and coupling strength move together with n.

7. limits (claim 4).
   - The decision for a yardstick follows the lines' letter (finding 5), with finding 1's reservation on "rungs go on growing"; "go on" past R_felt = 224 is not shown.
   - The count: C(107,7) = 2.6e10, n^M/M! = 2.0e10, fine as order. But M = 7 is the need at R_felt = 8. A per-trio net of 100 waves at R = 8 has R_felt about 1.3e4, so the example joins one family's rung to the other family's argument. It also leaves out the zero-sum reduction of about n that real waves give (push/rungs section 4).

8. limits (draft point 1).
   - "Shows its own error by the next rung" was not measured in any committed file. My check: over all 384 rung pairs of the 40 main runs, the largest energy change to the next rung was never below the true miss (1.04 to 4.8 times it). It holds as a loose upper bound on these nets.
   - At n = 8, per trio, R = 32, ruler 1 F, even rungs are worse than the guess, so it is no useful yardstick there. My random-path truth for an n = 8 net took 5 s, good to about 0.6%; rung 12 takes minutes and misses 12% on that ruler.
   - "Any closure of versions 2, 5 or 7 can be held against it" was not tested.

9. minor (noisy truths). Redoing them changed no M10. It changed three M5 entries (wave n4 R32 draw 12 .6 F 9 to 8; wave n8 R8 draw 11 .6 F 7 to 6, 1 F 9 to none). waves.md does not mention the redo. Three of the redone cells had already passed the 1% rule (0.97 to 0.99%). The path count used is in no log or program line (trio 6 8 11 reproduces with 14000). The first log is kept. trio n6 R8 draw 11 stayed at 1.15% and is rightly marked.

10. minor. Footnote (b) is tagged on one entry but applies to the whole n = 8, R = 32 per-trio cell, "over 11" included. Held things: losses 1, stirring 4 and 1, theta* = 2.5, rulers 2.4 and 4, couplings per trio are all as the lines say. What else moves with n: partners per wave (3, 10, 21) and, per trio, the guess's own miss (R = 8: up to 71% at n = 4, about 36 at 6, 19 to 23 at 8).

WHAT I RAN
- All 20 runs of waves.log and all 4 past the lines: identical to the committed logs apart from timings and residuals. waves_check: identical. Lines unchanged since 3836c74.
- Truth commands trio 6 8 11 (14000 paths), wave 6 8 11 and trio 8 8 11: the committed lines come out exactly.
- Own ladder (moment equations E[L He_a] = 0 about the equal Gaussian, |a| <= M, own sparse build and GMRES), trio n = 8, R = 8, draw 11, 1 F, M = 7 to 11: 10.7, 15.6, 8.44, 11.1, 6.62%, the same as the log.
- Own truth (own right-hand side, seed 77, 8000 paths), same net: 2.862 2.152 2.931 2.144 2.797 2.201 2.828 2.094 against 2.865 2.160 2.922 2.140 2.814 2.209 2.830 2.100; largest difference 0.6%.
- Parity, threshold and next-rung readings: short scripts over the committed logs and waves.py's own functions (no worktree writes; my directory is removed).

WHAT THE RESULT MAY CLAIM
- On these made-up nets, with each wave's average exchange held, the least equal-energy rung for 10% is the same at 4, 6 and 8 waves on the lines' counting ruler (two draws, R = 8 and 32).
- With each trio's strength held, by the lines' count that rung rises 7, 9, 11 at R = 8 and from 9 to at least 13 at R = 32 (the last partly past the lines). The rise comes mostly from the even rungs and is smaller or absent on the .6 F ruler and on odd rungs.
- Felt exchange growing with n is a likely reason, seen afterwards and untested.
- The ladder stays a yardstick for small nets.

WHAT IT MAY NOT CLAIM
- That rungs agree across n when ordered by felt exchange.
- That the need for rungs grows independently of the ruler and of odd or even.
- That no tried cut settles at strong exchange, or that six kinds of cut were tried up to eight waves.
- That locality is the one route whose cost is not n^M, or that this test points to it.
- Anything about flows, unequal losses, sparse nets, or n above 8.

FOR THE OWNER: adding more waves did not by itself make this method need more work when each wave was pushed equally hard, but the wider advice drawn from that (nothing else settles, and locality is the only way left) is not supported yet.

NOT CHECKED: pace, ruler, chain, bridge and positive-cut programs (read their pages and logs only); the lines' remark that D was the best of three above n = 3; Gudny's cost figure and the published papers; random-path truths other than the three rerun and the one of my own; tools/check_repo.py.
