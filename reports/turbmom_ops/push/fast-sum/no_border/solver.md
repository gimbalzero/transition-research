# A cap solver in factors, exact in every motion's own size? Lines (Fitzwilliam, 2026-12-26, before any code)
Asked by Ada; condition 1 of `judge/push_no_border_derivation.md`. Random matrices only, no flow. Notation of [answer.md](answer.md); frame: motions of R, so A = diag(sqrt r), largest r = 1.

**Method.** Unknown Z = A^H M^-1 A = A^H A + D, D >= 0, and P = 1 - K K^H >= 0 with K = Z^-1 A^H B; D P = mu 1 with mu going down to nothing (primal-dual interior point). R is never inverted.

**Cases.** Sizes 4, 8, 16, 29; weakest r 1e-4, 1e-8, 1e-12, evenly spaced in the logarithm; what is left is B = E A (so S = E R E^H, tied to R), E a random linear step that lets some motions grow; first birth, and a later age, where B = E times the survivors before. Three seeds each: 72 maps.

| Line, for every map | Limit |
|---|---|
| Room: lowest eigenvalue of 1 - K K^H | at least -1e-8 |
| Price: each row of D (1 - K K^H) over the same row of Z | at most 1e-8 |
| Gap of the two sides, worked out as tr D (1 - K K^H), over the **weakest** r | at most 1e-3 |
| Agreement with the present cap where both are certified (its own rule: 1e-3 of the weakest r): M B, each motion over sqrt(r); M G with G = E, each row over its own size | at most 1e-6 |

"Met" needs all 72. If not, the page says at which size and which r it stops, and why if I can tell. Time per map is told; no line on it.
**An independent check:** for size 4 and r down to 1e-12 the same conditions worked out with 60 digits.

# Result (16:19 UTC): condition 1 can be met, down to r = 1e-12 and 29 motions
Program `src/turbmom/cap_factor.py`; logs [sizes 4 to 16](solver.log), [29](solver_29.log), [60 digits](digits.log), [quick way](quick.log). Random matrices only.

| Line | Worst of 72 maps | |
|---|---|---|
| Room, at least -1e-8 | -2e-9 | holds, 72 of 72 |
| Price, at most 1e-8 | 3e-9 | holds, 72 of 72 |
| Gap over the weakest r, at most 1e-3 | 4e-5 | holds, 72 of 72 |
| Agreement with the present cap at its own rule, at most 1e-6 | 3e-4 | **misses in 14 maps, all at weakest r = 1e-4** |
| *Added after:* the present cap tightened to 1e-14 of the largest | 3e-7, those 14 maps 4e-9 or better | the misses are the present cap's looseness, not a difference |

**So by my lines not "met": 58 of 72.** All 72 are certified; the line that misses measured the present cap's own tolerance. The present rule (1e-3 of the weakest r) can leave M B and M G off by up to 3e-4 in a motion. Tightened, it doesn't.

**How.** An interior way (D P = mu 1, inside all the time) stops near 1e-8, because 1 - K K^H can't show anything below 1e-16. Then a finish: D = W W^H with only the cut motions, and Newton on P W = 0. That needs no small P and reaches 1e-11.
**Time** at 29 motions: 3 to 10 s a map, against 0.03 to 0.3 s for the present cap.
**The quick way, found on the way** (`cap_quick`; same maps and limits, but tried after the lines): the present cap tightened to 1e-14 as the start, the new certificate as the judge, the finish where it fails. All 72 certified; at 29 motions 0.03 to 0.9 s on average. At weakest r 1e-12 the present cap alone passes 6 of 24.
**60 digits,** size 4, 18 maps: room -8e-12, price 1e-11, gap 3e-6, D not below zero beyond 1e-16. The program's own certificate says the same within a small factor.

**Several nearly empty motions together, and where it stops** (added after the lines; [log](empty.log)). 2 to 15 motions within a factor 2 of each other, sizes 6 to 29, 40 maps each:

| Their energy over the largest | 1e-8 | 1e-12 | 1e-14 |
|---|---|---|---|
| Certified | 40 | 38 | **10** |

So the edge of double precision for this program lies between 1e-12 and 1e-14. A map it can't do comes back marked "not certified" with its three numbers.
**For the bench:** `cap_block(A, B)` gives M B, M and the certificate for A and B in any frame.

**Not checked:** real blocks from a flow; maps right at a kink on purpose; a second program by somebody else.
