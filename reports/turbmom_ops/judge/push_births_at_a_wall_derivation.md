JUDGE REPORT  mode=DERIVATION  item=Ada-0101-19 (push/births/at_a_wall.md, wallbirth.py.txt, wallbirth.txt)  commit=df32c5ad  judge: Aldruda

**VERDICT: SOUND WITH LIMITS.** Steps 1 to 5 are right, factors and signs included. Not right as worded: "forces up to a height 1/k", and what the judge's other births did at the wall. Not argued on the page: the meaning of "birth" and the "built in" sentence.

[O] = my own algebra or run; [R] = read in committed files. My programs: j1.py (forces made from real no-slip swirls), j2.py (one wave, viscosity and pressure, no shear), with outputs j1.txt and j2.txt.

| Item | Ruling |
|---|---|
| 1. Force grows as y^2 along the wall, y^3 across | upheld, mean flow included |
| 2. Wall pressure formula | upheld, signs and factors |
| 3. Births slip in general | upheld for the acceleration as defined |
| 3. "Up to a height 1/k, not from a thin layer" | **not upheld as worded** |
| 4. Turning part grows as y^2 | upheld, exact |
| 5. kx = 0 | upheld; "is" for the roll needs "in general" |
| "Viscosity aside" as the meaning of birth | fair, but the page gives no reason; the shear must not be counted twice |
| Hand-made births slipped in both parts | upheld |
| "The judge's other births slipped in neither" | **wrong for one of the two families** |
| "None of those ratios is the one for real births" | only as "none was computed with such births" |
| "Has these births built in" | **not shown; true in energy only, never at the wall** |

## FINDINGS, most serious first
1. **[decides that sentence] "The slip comes from forces up to a height 1/k."** The weight e^(-ky) falls off over 1/k, but by the page's own step 1 the force grows from zero as y^2 and y^3. Weight times force then peaks at 2/k and 3/k as long as that growth lasts. Share of p(0) from below a height, for forces computed from real no-slip swirls [O]:

   | force | below .5/k | 1/k | 2/k | 3/k |
   |---|---|---|---|---|
   | two swirls, k = (1.5, -1) | .17 | .63 | 1.11 | 1.05 |
   | two swirls, k = (0, 2), a roll | -.01 | **.05** | .49 | .84 |
   | two swirls, wide, k = (.1, .2) | 1.83 | 1.35 | 1.00 | 1.00 |
   | mean shear on a swirl, k = (1, 1) | -.03 | **-.06** | .23 | .63 |

   - For the roll 95% comes from above 1/k. For the wide wave the swirls sit well below 1/k, so there it does come from a layer thin beside 1/k.
   - Right: "from forces at all heights, with weight e^(-ky); the heights depend on where the force is". The same fault is in the lab book and the ledger ("up to one swirl size away").
   - k is the wave's number along the wall, not a swirl's size.

2. **[decides that sentence] "The judge's other births slipped in neither."** That judge used two families [R: turning-at-wall/judge_programs/own.py.txt, c.py.txt; report finding 3].
   - "Births that also keep no slip" (`n:`, ratios .90, .65, .58, .55) slip in neither part: right.
   - "Births fading to no crossing" (`c:`, ratios .82 and .68) **slip in both parts**. At y = 0 one kick has .46 in the part with up-and-down motion and .12 in the turning part for layer 2; 1.85 and .47 for layer .5 [O].
   - "Neither kind is what the equations make" still holds for all three kinds. In the `n:` births the turning part also grows as y, not y^2 (my run: .00047, .00095 at y = .001, .002), a second departure the page doesn't name.

3. **[limits] "None of those ratios (.35 to .90) is the one for real births."**
   - Follows: no ratio there was computed with births obeying both rules.
   - Doesn't follow: that the real number differs from them or lies outside the range. Nobody computed it.
   - .35 to .90 isn't a range over births. The .35, .41 and .44 come from other streak shapes, .42 and .69 from other viscosities, .67 and .72 from longer lives, all with the page's own births. Births alone span .55 to .90.
   - Slip is one property of births among several; spectrum, flatness by height and lasting time are as open as before, as the page partly says.

4. **[limits] "A closure that uses this coupling between no-slip swirls has these births built in."** No step or check supports it.
   - In its favour [O]: the coupling is the same -(u.grad)u, and taking away pressure is the same projection.
   - Against, as worded: the pair program between walls expands in functions that all vanish at the wall (`push/pairs-between-walls/page.md`, line 9) [R]. A finite sum of those has no slip, so its births are zero at the wall at every truncation. They approach b in energy, not at the wall.
   - Near the wall the approach depends on the number of functions. Nobody has measured it here.

5. **[limits] The meaning of "birth" is a choice the page doesn't list or defend (rule 11).** "Nobody has to choose that: the equations say it" is true only after this choice.
   - With viscosity and its pressure put in, the acceleration at a no-slip wall is exactly zero at every moment: they cancel the slip.
   - The choice can be defended [O]. In the exact linear answer to a force, each moment's push enters as f with its gradient part removed, where only crossing is forbidden. Viscosity and no slip act from then on. So b is the right thing to feed into a sum whose later motion has viscosity and no slip.
   - **That argument fails for the page's b if the sum also carries the shear.** The page puts the mean flow into f. The sums of `turning-at-wall/` have the shear in their later motion, so feeding b in would count it twice. Only the force of swirls on swirls is a birth there. Steps 1 to 5 hold for each piece alone, so the slip result isn't touched.
   - RESTART's "any linear wall sum must obey it" needs this condition too.

6. **[limits] Does the slip matter for a push that lasts?** Velocity never slips, at any time after the push starts. The slip survives as the edge speed of a viscous layer. One wave, k = 1.04, steady push for a time T; speed along the wave over (b T) [O]:

   | nu T (layer sqrt(nu T)) | y = .1 | .25 | .5 | 1 | energy left |
   |---|---|---|---|---|---|
   | .001 (.03) | 1.02 | 1.02 | 1.02 | 1.00 | 1.00 |
   | .01 (.10) | .75 | 1.03 | 1.06 | .99 | .98 |
   | .04 (.20) | .46 | .84 | 1.08 | .95 | .93 |
   | .16 (.40) | .24 | .52 | .89 | .86 | .78 |

   - The speed's slope at the wall is the slip times 2/sqrt(pi nu T) within about 5% (27.5 against 27.7; 1.44 against 1.38; .67 against .69). So the slip matters: it sets the wall slope, and outside the layer motion builds up as if it slipped.
   - When the layer is no longer thin beside 1/k (nu T = .16, which is life 4 at viscosity .04, the case of `turning-at-wall/`), the change reaches heights 1 and 2 (.86, .85).
   - The page's sentence on viscosity is right, but it leaves out that the slip lives on as a wall slope. "Its own pressure" should say viscosity's pressure.

7. **[limits] What the check shows.** It replays identically, and it is a sound check of step 2 alone.
   - Powers y^2 and y^3 are put in by hand, so step 1 isn't tested.
   - The turning part is exactly 0 at the wall because the force is set to 0 there. "Over y^2 near it" is read at one height, so it shows no power.
   - Random forces aren't forces of swirls, so "in general" isn't tested for births.
   - My run supplies all three: powers 2, 3, 2 for f_x, f_y, f_z and 2 for the turning part, from real no-slip swirls and from the mean shear. Slip is .18, .70 and .30 of the largest speed along the wall for the three swirl pairs, .32 for the shear. Formula and grid agree to five digits.

8. **[minor] The steps.**
   - Step 1: the mean flow gives -i kx U u' - v'U' in x (y^2), -i kx U v' in y (y^3), -i kx U w' in z (y^2). Right for any smooth mean flow along x that vanishes at the wall.
   - Step 2: integrating by parts gives -k p(0) on the left and the page's integral on the right, with decay far up and p'(0) = f_y(0) = 0 used. Right.
   - Mean-flow part in closed form: p(0) = (2 i kx/k) int e^(-ky) U' v' dy, checked (.102291i both ways). It is zero at kx = 0, so **the shear alone gives no slip to streak or roll waves; there only swirls acting on swirls do.** The page doesn't say so.
   - Step 5: b_x = f_x is exact and grows as y^2, so "at the wall" must stay in the sentence: just above it streak motion is born, the lifting by the shear included. The roll's sideways slip is general, not certain. For waves with kx not 0 the speed along the stream does slip.
   - Left out: the plane average (k = 0), where the formula has no meaning, and a second wall, which changes the weight once k times the gap isn't large.

9. **[minor] One realisation or an average?** Every step is for one force at one moment, and the page calls it neither strength nor average. It does carry over: if p(0) isn't zero in some realisations, its mean square isn't zero either, and the turning part's strength starts as y^4. The page doesn't say that, nor that one birth holds both parts, tied together by the same force. "Births have two parts with two rules" must not be read as two independent kinds.

## Constants and choices
No fitted or calibrated number. Free choices: the meaning of birth (finding 5; defensible, not listed), mean shear inside b (not listed, wrong for a sum that already carries it), one flat wall and an endless fluid above (stated in part). The page has no list of choices. No prediction is made, so nothing can be frozen or failed. Page and output came in one commit (676db7b0); there were no lines beforehand, which algebra doesn't need.

## MAY CLAIM
- "Beside a flat no-slip wall the force -(u.grad)u vanishes as y^2 along the wall and y^3 across. Less its gradient part, it has at the wall the speed -grad p, with p(0) = -int e^(-ky)[i k.f/k + f_y] dy, in general not zero."
- "The part turning about the wall's normal comes from the force alone and grows as y^2."
- "At kx = 0 nothing along the stream is born at the wall itself; sideways motion in general is, and only from swirls acting on swirls."
- "This is the push to feed into a sum whose later motion has viscosity and no slip, the shear being counted once. The velocity itself never slips; the slip shows as the wall slope and as the speed at the edge of a layer sqrt(nu t)."
- "No ratio of `turning-at-wall/` was computed with births that obey both rules."

## MAY NOT CLAIM
- "Forces up to a height 1/k", "up to one swirl size", or "not from a thin layer" as a rule.
- "The judge's other births slipped in neither", without "those that also keep no slip".
- That the true ratio differs from .35 to .90 or lies outside it; or that this range is a range over births.
- "Built in" for a closure on a finite set of no-slip functions, without "in energy, as their number grows".
- "Nobody has to choose", without the meaning of birth named; "any linear wall sum must obey it", without the shear counted once.
- That swirls or their velocity slip at the wall; anything on how strong, flat or lasting births are; anything for curved walls.

NOT CHECKED: what the ratio would be with births obeying both rules; how fast a no-slip set of functions approaches b near the wall; the pairs-between-walls program itself (only the line on its functions was read); literature ("textbook" taken as said); channel or pipe formulas; the earlier judge's ratios (read, not rerun); births followed in time with shear. The shares by height are examples with swirl shapes of my own, not statistics. `tools/verify_logs.py` doesn't apply to .txt programs; I ran the program itself and compared. I wrote only in my folder.

Ledger: change Ada-0101-19. judged: "with limits". outcome: "held". tested, add: "recomputed by a judge with forces made from real no-slip swirls and from the mean shear; one wave with viscosity for a push that lasts." why: "shown by two hands: the force vanishes at the wall as y^2 and y^3, so the push there is minus the slope of pressure, which has no turning about the normal." happened: "Slip comes from forces at all heights with weight e^(-ky), often mostly from above 1/k (95% for one roll wave), not 'up to one swirl size'. Mean shear gives none at kx = 0. The velocity never slips: the slip shows as wall slope and as the speed at the edge of a layer sqrt(nu t)." taught: "None of the three kinds of hand-made births used for the wall result obeys both rules (two slip in both parts, one in neither), so its ratio hasn't been computed for such births; whether it would differ isn't known. In a sum that carries the shear, only the force of swirls on swirls is a birth." open: "The ratio with such births; strength and flatness by height; how long a push lasts; how well a finite no-slip set of functions carries the slip." reason_checked: yes. proof: this report.
