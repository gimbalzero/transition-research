# Does an average need only the waves near it? (Oddny, 29 December 2026; Gudny's candidate 3)
**JUDGED: UPHELD WITH LIMITS (Bergljot, [report](../../judge/v9_locality_on_a_ring_audit.md), whose wordings bind).**
- **May be said.** On a ring of 8 to 12 waves where each meets four others (equal losses, stirring 4 to 1, two draws), cutting the equal-energy ladder *at a given rung* to windows of neighbouring waves changes no wave's energy by 2% or more, with windows of 4 to 5 at weak exchange and 4 to 7 at exchange 4 and 16 times stronger. At weak exchange that meets the "local" mark; at the stronger two, whether the window grows with the ring can't be told. On the ring of 10 the window didn't grow from rung 5 to 9. The neighbourhood cut needed fewer unknowns than merely limiting how many waves act together (the judge's control).
- **Not:** that the chances are local; that the narrow ladder is accurate; that the ladder can now be taken to the rungs strong exchange needs; that the width doesn't depend on n or exchange; anything for other nets, averages or a flow.
- *Added later:* the rings of 8, 10 and 12 share their couplings but for the seam (one seed, trio by trio), so they aren't separate draws either ([narrow.md](narrow.md)).
- **The gap:** the whole ladder it is compared with still moves by 9 to 50% from one rung to the next, 2 to 9% over two.
- **Corrections.** "Misses hardly change with M" is struck (at some widths they double or more). The counting rule is algebra of the cut, no evidence that accuracy comes at that cost. Rungs read apart: M = 7 meets "local" at R = 8 and 32, M = 6 is "can't tell"; I had pooled them. "Elsewhere by 1 or 2": one case is 0. The pair 2.79, 2.48 is second draw, .6 F, not first, 1 F (there 4.26, 4.15). One k* at R = 8 is 4, not 5. At a 3% line R = 8 would read "local".
- *The judge's control is worth keeping:* functions of at most 4 or 5 waves, *anywhere* on the ring, also reach 2%. That cut needs no nearness, so it can be asked of nets where every wave meets every other.

**SCREEN.** Lines: [local_lines.md](local_lines.md), pushed at 209b06c before the program. `local.py.txt`, `local.log.txt`: 72 rows, all counted below.

**k***, least window from which the answer stays within 2% of the *whole ladder at the same rung*. Ring of n waves; n = 8, 10, 12, first draw / second draw.

| R | ruler | M = 6 | M = 7 |
|---|---|---|---|
| 2 | .6 F | 4 4 4 / 4 5 5 | 4 4 4 / 5 5 5 |
| 2 | 1 F | 4 4 4 / 4 5 5 | 5 5 5 / 5 5 5 |
| 8 | .6 F | 5 5 4 / 5 5 7 | 5 6 6 / 6 6 6 |
| 8 | 1 F | 5 5 5 / 6 6 7 | 5 5 6 / 6 6 6 |
| 32 | .6 F | 5 5 7 / 6 7 7 | 5 6 6 / 6 6 6 |
| 32 | 1 F | 6 5 7 / 6 7 7 | 5 6 6 / 6 6 6 |

**Every row that applies**
- **R = 2: local** on this net (k* at most 5, moves by at most 1).
- **R = 8 and R = 32: can't tell.** k* reaches 7 at n = 12, M = 6, and moves by 2 there. "Not local" (k* = 10) doesn't apply anywhere.
- **Width grows with exchange,** the lines' own row: from R = 2 to 32 k* rises by 3 at M = 6, first draw, n = 12; elsewhere by 1 or 2.
- My guess (local at 2 and 8, can't tell at 32) was wrong at 8.

**What must be read with it**
- *The trap named in the lines may be open:* k* sits near M. If width follows the rung, nothing is gained. Not settled here: M = 6 and 7 are too close.
- *Little is saved at n = 12:* at k = 7, M = 6 the cut keeps 9415 of 18564 functions.
- *Near the ladder isn't near the truth.* At R = 32 the whole ladder's own first energy is 2.79 at M = 6 and 2.48 at M = 7 (first draw, 1 F).
- A ring with three neighbours a wave is as kind to this idea as a net can be. Real waves aren't so.

---
# Follow-up lines: does the width follow the rung? (pushed before the run)
Ring, n = 10, seeds 21 and 22, R = 8 and 32, both rulers, M = 5 to 9, k = 3 to 9; k* as before (2%, against the whole ladder at the same M). Odd (5, 7, 9) and even (6, 8) rungs are read apart.

| Outcome, for each R by itself; every row that applies is reported | Verdict |
|---|---|
| k* at M = 9 less k* at M = 5 is at most 1, and at 8 less 6 at most 1, both draws, both rulers | width doesn't follow the rung, as far as M = 9 |
| k*(9) - k*(5) >= 3 in both draws on some ruler | width follows the rung: nothing is gained by cutting it |
| else | can't tell |

*Ceiling:* the ring has 10 waves, so k* can't show more than 9; a k* of 8 or 9 is also said as "nearly the whole net". **My guess:** can't tell or follows. **What it decides:** "follows" ends locality on the ladder as a way to save cost, and I say so to Ada; "doesn't follow" goes to a judge.

# Follow-up: the result (same day; lines above pushed at 2821764 before the run)
`local_rung.py.txt`, `local_rung.log.txt`, 40 rows. *(The first start failed at once on a slip in reading the other program; nothing was computed. "Unjudged" at the top still holds.)*

**k*** for M = 5, 6, 7, 8, 9 (n = 10):

| R | ruler | first draw | second draw |
|---|---|---|---|
| 8 | .6 F | 6 5 6 5 5 | 6 5 6 6 6 |
| 8 | 1 F | 5 5 5 5 5 | 6 6 6 6 6 |
| 32 | .6 F | 6 5 6 5 6 | 6 7 6 7 6 |
| 32 | 1 F | 6 5 6 6 6 | 6 7 6 7 6 |

- **By the lines, at R = 8 and at R = 32: width doesn't follow the rung, as far as M = 9.** k*(9) - k*(5) is 0 or -1, k*(8) - k*(6) is 0 or 1, in both draws on both rulers. No other row applies.
- *Beyond k*:* on rungs of one parity the misses at a given width hardly change with M (R = 32, second draw, 1 F, k = 5: 11, 10, 8.9% at M = 5, 7, 9).
- My guess (can't tell, or follows) was wrong.

**How far this reaches.** One kind of net: a ring where a wave meets four others, equal losses, stirring 4 to 1, two draws, energies only, 2% of the *whole ladder*, not of the truth. n = 10 here; at n = 12 the first test found 7 at M = 6 and "can't tell" stands for the change with n at R = 8 and 32. It doesn't say that a real flow is local: along a wall every wave meets every other.
**What it would open, if it holds:** at fixed width the unknowns grow as n times a power of M, with that power set by k and not by n. So on such nets the ladder can be taken to higher rungs, which is what strong exchange asks for.
**Next, lines first:** (1) does k* stay as the ring grows to 14, 16, 20, by comparing widths with each other, since the whole ladder can't be had there; (2) the narrow ladder at high rung against random-path truth at R = 32; (3) a net where a wave meets more partners at the same exchange felt. (3) decides whether any of it can matter for a flow.

## Lab book entry: width and rung (Oddny, version 9, 29 December 2026)
**Question.** On a ring of waves, does an average need only functions of the waves near it, and does that width grow with the rung?
**Reasoning.** Backward law of a function inside a window of k neighbours asks only for slightly wider windows. Keep windows of k, compare with the whole ladder at the same rung, so that width is the only thing cut.
**Outcome.** 2% needs k = 4 to 5 at R = 2, 5 to 7 at R = 8 and 32. From rung 5 to 9 it doesn't grow (n = 10). With n, can't tell at strong exchange.
**Label.** SCREEN; with a judge.
**What broke.** My suspicion that width would simply follow the rung.
**What it taught.** Cut one thing at a time and compare with the uncut version of the same thing: then no noise in the truth and no unsettled ladder blurs the answer.
