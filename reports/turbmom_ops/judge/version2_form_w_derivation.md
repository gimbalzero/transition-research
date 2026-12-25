**1. Zeros and edge: SOUND WITH LIMITS** (free space and slip walls, no viscosity).
**2. Uniqueness: SOUND WITH LIMITS** (the local factor is unique under the full demands; the freedom is undercounted).
**3. Split and table: SOUND. "No mixture": SOUND for constant weights only.**
**4. Origin: the assumed step is stated openly; "exact for all three" is UNSOUND for even stirring; "with its coefficient" is overstated.**
**5. Box constant 1.56: an untuned, screen-grade output; no support for W.**

JUDGE REPORT, mode DERIVATION, `pieces/shapes/page.md` parts 15 and 16, d23838f8. Overall SOUND WITH LIMITS once finding 1 is corrected. Both scripts rerun identically. My program: `own.py`, beside this report.

## Findings
1. **decides (4). Even stirring isn't free for the three together.** Part 16 calls that exact. Only uniform carrying cancels: a single steady gradient already weakens the hand-down (ruling b710a32, committed just before this page). By hand: under steady turning a triad's phase runs at the sum of three inertial frequencies, generally not zero. So W has a zero the exact motion lacks.
2. **limits (1). Confirmed, with conditions.**
   - Edge: outside, X_a^H w = 0 for any w, so P leaves a gradient; true for any N, any v, and with walls. It carries over to A_s and A_s^H, built from 1 and PhP.
   - It needs no viscosity and every stirrer vorticity-free there: a property of R, not of a wandering edge. A no-slip wall is never such a region.
   - The zeros hold, also along a plane wall. X^H = -(∇²a·∇) needs no slip, N = 0 at the wall, or zero normal ∇²a there; otherwise a wall term appears. The program has no wall.
3. **limits (2). More can be proved than the page does.** For X local in a and v: a along p×k is a streak, so the full streak demand forces a factor a·k. The edge (p² = 0, a along p) then forces p². So X = p²(a·k)M(p,k)v, lowest M = 1. Uniform a, uniform v and even gradients follow; they add no support. With a scale-free N, every higher M gives infinite loss at equal sizes.
4. **limits (2). Undercounted freedom.** In free space N = q^-2 (α + β × gradient part), plus a mirror-odd part.
   - β is the page's "component" choice. Applying P after N lowers the loss by about 40% for stirrers of equal and smaller size.
   - α isn't listed. By scaling Ko goes as α^(2/3): the mark 1.45 to 1.79 means α from 0.90 to 1.23.
   - Higher orders may carry k² or p·k too, not only p²/q².
5. **limits (2). "Streaks" is two demands.** Streak on streak is zero for all six terms and excludes nothing. Streak on cross-flow does the selecting, and there the exact motion isn't zero: it makes new streaks (v·∇f). Counting that as no loss is a choice. Without it and the turning demand, a lower form passes the rest: (curl a)_j ∇v_j.
6. **limits (3). Mixtures.**
   - Constant weights: only w4 (null space of dimension one).
   - Weights set by q, direction or pressure: only term 4 with any matrix in front. But the gradient part of term 2 equals that of term 4, so a pure pressure form, ∇∇^-4 tr(∇∇²a ∇v), also has all zeros.
   - Weights set by the sizes p, k: false. Term 1 times p²/q² has all zeros; only its infinite loss removes it.
7. **limits (4). Coefficient and words.** The identity is exact, the split a convention: writing 2p·k as q² - p² - k² turns the coefficient of p² from one to zero. The term comes from a·∇v, the stirrer carrying the swirl, and enters the source's rate with the sign opposite to vorticity stretching. "Turns and stretches the sources" describes its shape only.
8. **limits (4). Selection.** That the demands select and don't derive is said plainly, with the five ignored terms and the borrowed square. Missing from the count: α, β, the 1/2 in h, the Gaussian stirrers, the main flow left out.
9. **limits (5). History.** Form pushed 02:33:55, test ordered 02:37, result 02:42:30, formula unchanged: no sign of tuning. But:
   - the frame is the seventh form's, selected with box data in view (1.72); W replaces its kernel;
   - the author pushed no prediction, and the examiner's "1.4 to 1.6" was committed only with the result;
   - other rules land in the mark too;
   - the same run misses skewness (0.668) and weak shear with the memory held (0.23, 0.09).
10. **minor.** All 24 table entries and the second route's algebra are right. Part 15 still gives "unevenly" as W's meaning, withdrawn in part 16.

**Fitted or tuned numbers:** none found. Chosen: α = 1, β = 0, 1/2.

## May be claimed
- "Without viscosity, a fading X^H N^H N X, with X local and proportional to the stirrer's curl or its derivatives, makes no vorticity where the stirrers have none, whatever N is."
- "Among forms local before N, (∇²a·∇)v is the lowest that vanishes at a still edge and for streaks acting on any motion that doesn't vary along them. Its strength, its pressure part and the square are chosen."
- "It is one of six terms in the product-rule expansion of ∇²(a·∇v + v·∇a), and with constant weights the only one with these zeros. That it measures loss of grip is assumed."
- "With nothing adjusted, W gives a box constant of 1.56, inside the mark, and misses skewness and, with the memory held, both weak-shear marks (screen-grade)."

## May not be claimed
That W is derived, or the only form with these zeros; that even stirring exactly costs no grip; that the equations fix the coefficient; a clean edge with viscosity or at a no-slip wall; that W1 to W3 are evidence; that 1.56 is the author's blind prediction or supports W's physical claim; that the misses refute that claim (they count against this form in this frame).

## Not checked
1.56 itself (only the kernel's limits, 1/3 and x⁴/3); Ko for other α, β; memory on the other leg; prior art; `verify_logs.py` (I compared copies). Order rests on commit times.
