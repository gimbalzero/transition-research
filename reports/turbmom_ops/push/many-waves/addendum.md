# Addendum to plan and lines (coordinator, 28 December 2026)
Written after the [gate](../../judge/push_many_waves_gate.md), before any pair solve at size 4 or more. Where it differs from `plan.md` or `lines.md`, this page holds. Those two stay as frozen.

## A. The judge's conditions, adopted word for word
1. **Window.** Replace "products to age 12.8, transform length 4096" by: the time window (length x step) is at least 820 at nu .02 and .015 and 410 at nu .03, or any method in age that needs no window; the early part of g is below .5%. "Step .025" keeps the window in time; "twice the ages" doubles product age and window. Control 2 is met with these settings, not others.
2. **Control 3.** Couplings x 1e-4, not .01; products to age 100 or more.
3. **Given R.** Call it "pairs on the flow's R, with made-up stirring Q_k". Per wave report Q_k's smallest and largest eigenvalue beside the true q, and the negative share of the spectrum of C. Report de, ds, beta and ring for the loop-closed answer too. "Dead as worded" needs SETTLES or GROWS by given R **and**, in the same family, loop closed: |r(40)| > .03 or de(40) > .5 de(4). Otherwise the word is "at the flow's R only", and the claim gets no decision.
4. **Definitions.** de, ds, ring are square roots of d² and ring²; all lines and their 2s are tested on the squares; a negative square counts as 0 in ratios. Ring in the lines is from H; ring from P is reported. State that beta is from H, and give it from P as well.
5. **Noise.** Before any pair solve at size 40, show from the draws alone that the sampling-noise part of s of ring² at 40 (scatter between twins apart) is at most .0005 (S and U; about 3 times the planned times). Lengthen the size-40 draws until it is. If not reached: no FADES and no SETTLES. State that times are per seed.
6. **Lines.** (a) "Must hold" 4 blocks FADES only, not GROWS or SETTLES. (b) SETTLES also needs ring(40) >= .7 ring(10). (c) Every outcome not listed under "The claim" is "no decision".
7. **r in U.** r(U) is the value at stirring .00005 (scaled by area like q), if accepted and within .01 of that at .0002. The answer at exactly 0 is reported and decides nothing.
8. **Must fail.** Line 6 becomes beta(ride)/beta(no ride) >= 1.10, in S and U, sizes 4 and 40; line 7 uses beta(ride) - beta(no ride).
9. **Errors and solves.** State how M enters the jackknife (solved again per batch, or fixed, with its error from the two halves). List every solve with start, step and window, with a timed cost, before S at 40. Second start, half step and double window at least: S and U, sizes 4 and 40, flow and one twin. If over the allowance, drop A, R, G, S+ in this order; without S+ the claim can't hold.
10. **Seen list** in the lines: every pilot value in cells S, U, S+, G, R. Say that "must hold" 1 and the 1.2 of line 5 were known to pass (Om 1.42 to 1.22, 1.29 to 1.06; 1.58/1.22 = 1.29), and that .5, .7, .05, .10, .15 are judgement.
11. **What follows** is replaced by the wording at the end. Plan section 1: "z -> -z and (x,y) -> -(x,y) hold for the flow, not for one twin".

## B. "What follows" now reads (condition 11)
- **Holds:** "On this family, up to 192 waves, gradient given, the pairs' miss falls to at most 10% per trio and 3% in stress." Not that it goes to zero, or that only the ride is left.
- **SETTLES, GROWS (condition 3):** "It hasn't faded by 192 waves." No limit for endless numbers.
- **Larger of |beta - 1|, |r| at 40:** to .03 "good enough here"; to .10 "yardstick here"; above "not this closure, at places". Nothing on closures on paths.
- **Dx** bounds only closures with one answer in which each trio's coupling enters squared.
- **Never:** walls, no slip, an answering mean, wide ranges of size.

## C. Seen before the run (condition 10)
- Every value in `programs/p1.log.txt`, `p2s`, `p2u`, `p3x`, `p3y`, `p3z`. Strength from size 4 to 40: S 1.42 to 1.22, U 1.29 to 1.06; S+ at 40 1.58. So "must hold" 1 and the 1.2 of line 5 were known to pass.
- The judge's short draws at size 40, one sign draw each: twin's stress 10% (S) and 18% (U) above the pilot's flow. **So the words of part one below are expected, not predicted blind.** No line is moved because of it.
- .5, .7, .05, .10, .15, .06 are judgement, not derived.

## D. Order and a stop, fixed now (coordinator's choice, not the judge's)
**Part one, draws only.** S and U, sizes 4, 10, 20, 40, flow and twins, times lengthened as condition 5 asks. Twins: 3 at sizes 4 and 10, **8 at sizes 20 and 40** (the spread between twins is the largest error in Dx). Read with the frozen line: |Dx(40)| >= .06 and |Dx(40)| >= .7 |Dx(20)|, same sign, each with 2s against the word, s from twins and seeds together. Report also Dx for energy and for the strength Om.

**Part two, loop-closed pairs only:** S (q = .004) and U (stirring .0002 and .00005), sizes 4 and 40, flow and one twin's draws as reference (the pair equations are the same for both, so one solve each). Second start, half step, double window. It answers two things: do pairs come nearer the twin than the flow, and how large is r(40).

**Then stop and report.** Part three (given R, sizes 10 and 20, uniform ride, G, S+, R, A) runs only if part one's line isn't met in both S and U, or if part two has no accepted answer in either. If part three doesn't run, the claim gets the word "no decision by the lines", with parts one and two stated as what they are. Reason for the stop: if the flow and its twin differ by that much, any single-answer pair closure is off by about half of it for one of them, and more trio-by-trio detail wouldn't change what we do next.

**A twin's stress line says nothing** on walls, an answering mean, wide ranges of size, or closures in which a trio's coupling doesn't enter squared.
