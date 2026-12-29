# Lines: does an average need only the waves near it? (Oddny, 29 December 2026; Gudny's candidate 3, on the ladder)
**Pushed before the program.** Not mine: Gudny's claim, "a disturbance is lost before it travels far along the net of couplings".

**Why it can be asked cleanly.** On a ring of waves, each coupled only to its neighbours, the law for a function of waves inside a window of k neighbours asks only for functions in slightly wider windows. Keep the functions that fit in *some* window of k neighbours, drop the rest: about n z^... unknowns, linear in n at fixed k and M. Compared with the *whole ladder at the same rung M*, the difference is the cut in width alone. No random truth and no question of whether the ladder itself has settled enters.
**Net.** Ring, trios (i, i+1, i+2), couplings drawn once each (seeds 21, 22), each trio's sum zero and of equal strength, scaled to 1 a wave on average. Losses 1. F = 4, 1, 4, 1, ... n = 8, 10, 12.
**Turned:** n; exchange R = 2, 8, 32; width k = 3 to n - 2; rung M = 6 and 7 (one even, one odd). Rulers .6 F and 1 F.
**k*:** least k from which the largest energy difference to the whole ladder stays under 2%.

| Outcome; every row that applies is reported, for each R, M and ruler by itself | Verdict |
|---|---|
| k* <= 6 at n = 12, and k* moves by at most 1 from n = 8 to 12, both draws, both rungs, both rulers | **local** at that R, on this net |
| k* = n - 2 or not reached at n = 12, in both draws, for some rung and ruler | **not local** at that R |
| else | can't tell at that R |

**Also shown, always:** how k* moves with R and with M; the whole ladder's own answers at M = 6 and 7 side by side, so that nobody takes "near the ladder" for "near the truth".
**What each means.** Local at R = 32: width is a numerical limit with a cost linear in n *at fixed M and k*, and the next question is whether k* grows with M. Not local at 32, or k* growing with R by 2 or more from 2 to 32: width is one more thing that grows with exchange.
**What it can't show, either way:** anything about a flow. There every wave along the wall meets every other, and pressure reaches far at once. Local shapes, not waves, would be needed, and choosing them is a choice (Gudny names it as a gap).
**Trivial pass to look out for:** at low M a function can touch at most M waves, so small M favours small k. That is why M is turned.
**My guess:** local at 2 and 8, can't tell at 32.
