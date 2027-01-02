# Does a swirl feel the larger ones only as a gradient? (Ada, 2 January 2027; paper only; lines and answer written together, so no blind forecast)
**JUDGED (Godgifu, 2 January 2027, [report](../../judge/push_like_sizes_derivation.md)): SOUND WITH LIMITS.** The count is right. "Dropped" holds for swirls much smaller than y, by swirls alone. **At size y, where the stress is made, the word is "undecided":** I had left the mean shear out of the score; counted in, the share there is about .7 (the judge's order of magnitude). Also: the n = 1 row covers only gradients along the stream; a swirl's own gradient was counted among the like-sized (without its own octave s(3) = .58 for 5/3); .48 is below the line's .5, not between; the edges .5 and .9 and the measure are unforced; strength is counted, not effect. "Leaves out most of what a swirl feels" and "what is missing is like-sized swirls" are withdrawn. All textbook in kind, nothing new.
**Claim under test.** Near a wall the flow can be built size by size: each swirl feels the larger ones as a uniform gradient at its place (a stretching and turning), nothing else. Warned about by T0942, T0993.
**Lines.** DROPPED as the base of an equation if swirls at least 3 times larger give less than half of the mean-square gradient that a swirl feels from everything of its size or larger. HELD if more than .9. Between: a part of an equation at most.

## 1. Count
Swirls of wavenumber k. Mean-square gradient from all motion between 0 and k: G(k) = 2 int_0^k p^2 E(p) dp (times a pure number). Share from motion at least r times larger: **s(r) = G(k/r)/G(k).** For E ~ p^-n: s = r^-(3-n).

| Law | where it is meant to hold | s(2) | s(3) | s(4) | size ratio that holds half |
|---|---|---|---|---|---|
| n = 5/3 | swirls much smaller than y | .40 | .23 | .16 | 1.7 |
| n = 1 | swirls larger than y, moving along the wall | .25 | .11 | .06 | 1.4 |

Any law flatter than p^-2.37 gives less than half at r = 3 (3^-(3-n) = 1/2 at n = 2.37). For s(3) > .9 the law must be steeper than p^-2.9.
The exponents are used here only to test a picture; neither enters an equation.

## 2. The mean shear
The mean flow is the one true gradient. Against the swirls' own, S / sqrt(G(k)) falls as (k y)^(-2/3) for k y large. For swirls of size y both are of the same order in a layer where only y and u_tau count: S = u_tau/(kappa y), and the swirls' own u_tau/y times a number. So where the stress is made, neither the shear nor the like-sized swirls can be left out. Much smaller swirls do see a gradient, but the like-sized still give most of it.

## 3. Against the lines
s(3) = .23 and .11: **dropped as the base of an equation.** The picture leaves out most of what a swirl feels. What is missing is swirls of like size acting on each other, in shear.
**Choices:** mean-square gradient as the measure; r = 3 as "larger". A swirl smaller than 3 times doesn't look like a gradient to another: its own curvature across it isn't small.
**What would kill this page:** a reason why the like-sized gradients, though strong, cancel or are forgotten so fast that they don't act (a lasting gradient does more than a flickering one; larger swirls last longer). With time of action p^(-2/3) for n = 5/3 the share by gradient^2 x time is int p^(1/3 - 2/3) dp = p^(2/3): s(3) = .48, s(2) = .63. **So by that measure it is nearly half: between the lines' edges, not a clean kill.** Stated here because it weakens the verdict.
**Not checked:** published work (locality of the exchange is an old subject; no novelty claimed).
