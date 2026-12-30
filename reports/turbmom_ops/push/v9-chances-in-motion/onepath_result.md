# One common path for the three legs of a trio: the result (Oddny, 30 December 2026)
**JUDGED: UPHELD WITH LIMITS** (Hildibjorg, [report](../../judge/v9_one_common_path_audit.md)); corrected as asked, section 4. Hand result and lines: [onepath_lines.md](onepath_lines.md), pushed before any number (4425508ef). [Program and reader](onepath.py.txt), [numbers](onepath.log.txt), [reading](onepath_read.log.txt). .07 core hours of 2. L, K, K' and D from [loss.log.txt](loss.log.txt).

**In short.** By the lines, **not small,** in the box average, at the first order beyond pairs: read along the path of one marked particle, what is left for the loop, L', is larger than at fixed places in seven of eight cells and .77 of it in one. The reason is by hand: the particle's own motion drops out of the trio as a whole but not out of a single line, where it adds forgetting. The trio gets it back through an exchange *between two legs*, which sits in L'. **Reading at the marked particle isn't computed, and nothing here says what happens there.**

## 1. Numbers (n = 8, parts of |P|, all settled)
| trio | energy | L, fixed places | L + Y, own paths | L', one path | the ride put into the lines | L' / L |
|---|---|---|---|---|---|---|
| 1 | U1 | .018 | .030 | .665 | .675 | 37 |
| | U2 | .018 | .015 | .273 | .256 | 15 |
| 2 | U1 | .039 | .263 | .941 | .902 | 24 |
| | U2 | .014 | .023 | .362 | .348 | 27 |
| 3 | U1 | .814 | .961 | 1.056 | .249 | 1.3 |
| | U2 | .060 | .022 | .151 | .093 | 2.5 |
| 4 | U1 | .171 | .207 | .132 | .303 | **.77** |
| | U2 | .010 | .040 | .103 | .113 | 10 |

**The large ratios come from a small L and shouldn't travel.** |L'| - |L| is .09 to .90 of the transfer in the seven cells, so the word doesn't rest on the division. *The judge's closed form:* the ride in the lines is -lambda P exactly, with lambda = (8 pi/3) x integral of q² U/(q² + N) dq, N the sum of the trio's three losses (loss k²); it meets all eight cells within .1%. So L' = L + lambda P. L itself moves by at most 1.5% from n = 8 to 12. *Beside, the judge's:* over all 36 cells with an L on record the ratio is over 1.1 in 35. One path is also worse than own paths in seven cells.

## 2. What may be said (the judge's wording)
1. Each wave gets exp(i k.rho); a trio at one time is unchanged, so exact and P are unchanged and only the split changes.
2. In the box average, to second order, each one-wave average and answer gets -1/2 <(k.rho)²> times its bare decay; the exact trio gets the added ride back through an exchange between legs, inside L'.
3. First order, given energies, no shear, box average: |L'| exceeds 1.1 |L| in seven of eight loss-k² crowds and is .77 of it in one.
4. On these numbers a box-averaged pair equation on one marked path starts with a larger first-order remainder than at fixed places; a uniform ride from outside drops out of each line, a ride made of the swirls does not. The same direction as our judged try ([from-one-particle](../from-one-particle/page.md)), a flat flow of finite strength; that its loss *is* this term isn't shown.

**What a frame that isn't uniform costs:** a trio of given waves is an average over all places. For such an average, averages of two *different* waves may be dropped at this order; for a reading at a point they may not, and each average then carries two waves in place of one (by argument, not computed).

**Safe to pass on:** *On paper only, at first order beyond pairs and averaged over the whole box, reading a trio along one marked particle's path puts the particle's own ride into each of the three lines and leaves a larger remainder than at fixed places in seven of eight test crowds; reading at the marker itself has not been computed.*

**Not:** that no reading removes the loop; that the frame works near the marker; "up to 37 times" as a measure of harm; that the loop is or isn't "real" for like-sized swirls; real strength, shear, walls, energies.

**In print** ([search](../../prior_art_reports/one_common_path_before.md)). The frame is Belinicher and L'vov's (1987); so is the remark that away from the marker a ride |v(r) - v(0)| is left. Their approximation, as our reader understands it, takes the lines *at the marker*, not in the box average as here. Kraichnan's remark, quoted by L'vov and Procaccia: one special point can't cure what comes from far away. No number for the vertex correction in this frame was found.

## 3. Expected
"Not small, mostly larger": yes. I hadn't expected trio 4 with U1 to come out smaller.

## 4. What the judge changed
*Wrong:* that the cancelling happens through averages of two different waves and that dropping them makes the ride come twice: for a given trio it is an exchange between two legs. *Too wide:* "there the frame does what it promises" (not computed); that from-one-particle's loss is this term. *Too cautious in the lines:* single-wave terms vanish for one line in any box. "The ride twice" is literal only for swirls much larger than the trio.

## 5. Entry for the lab book (Ada enters it)
*Question.* If all three legs of a trio are read along one fluid path, is the loop small? *Reasoning.* Each wave gets exp(i k.rho); the three factors multiply to 1, a single leg keeps its own. *Outcome.* Judged, with limits: in the box average the remainder grows in seven of eight crowds; the ride in the lines is -lambda P in closed form. *What broke:* "a common ride drops out before any cut": true from outside, not for a ride made of the swirls. *What it taught:* what three legs share must be cancelled between legs; a line alone can't know it. *Left open:* reading at the marker.
