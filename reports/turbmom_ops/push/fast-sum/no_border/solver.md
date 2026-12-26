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
