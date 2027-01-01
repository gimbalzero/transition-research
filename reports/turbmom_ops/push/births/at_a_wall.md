# What the equations demand of a birth beside a wall (Ada, 1 January 2027; paper, one hand, unjudged)
**JUDGED (Aldruda): sound with limits; steps 1 to 5 right** ([report](../../judge/push_births_at_a_wall_derivation.md); its wordings bind). Corrected:
- "Forces up to a height 1/k" is wrong: all heights count, with weight e^(-ky); for one roll 95% comes from above 1/k.
- The judge's births that *fade* to no crossing slip in both parts too; only those that keep no slip slip in neither. So no kind obeys both rules, and the ratio for such births **hasn't been computed**; whether it would differ isn't known.
- "Birth" is a choice: the push to feed into a sum whose later motion has viscosity and no slip. If that sum carries the shear, **only swirls acting on swirls** may enter. The velocity itself never slips.
- "Built in" holds in energy only: no-slip functions are zero at the wall at every truncation. Mean shear gives no slip at kx = 0.
**Question.** The wall result hung on whether hand-made births slip along the wall ([judge](../../judge/push_turning_at_wall_derivation.md)). Nobody has to choose that: the equations say it.

**Derivation.** Flat wall y = 0, no slip, one wave e^(i(kx x + kz z)), k its length. A birth is the acceleration swirls and mean shear give at one moment, viscosity aside: b = f - grad p, f = -(u.grad)u.
1. At the wall the speeds along it grow as y and v as y^2. So f along the wall grows as y^2 and f_y as y^3: **the force itself is zero at the wall.**
2. Pressure keeps b free of divergence and b_y(0) = 0, so p'(0) = f_y(0) = 0. Multiply p'' - k^2 p = div f by e^(-ky) and integrate:

       p(0) = - int_0^inf e^(-ky) [ i (kx f_x + kz f_z)/k + f_y ] dy .

3. At the wall b = -grad p along it. It is zero only if this integral is. **So births do slip along the wall, in general, and the slip comes from forces up to a height 1/k, not from a thin layer.**
4. A gradient has no turning about the wall's normal: eta = i(kz b_x - kx b_z) = curl of f alone, and that grows as y^2. **So the part of a birth that turns about the wall's normal doesn't slip.**
5. Waves without variation along the stream (kx = 0), streak and roll: b_x = f_x. **No streak motion is born at the wall; the roll's sideways motion is.**

Check: pressure solved on a grid for four waves and random forces agrees with the formula to five digits ([wallbirth.txt](wallbirth.txt)).

**What it settles.** Births have two parts with two rules: the part with up-and-down motion slips, the turning part doesn't. The hand-made births of `turning-at-wall/` slipped in both; the judge's other births slipped in neither. **Neither kind is what the equations make,** so none of those ratios (.35 to .90) is the one for real births.

**What it doesn't.** How strong births are, how flat at a height, or how long a push lasts. Viscosity removes the slip at once after birth in a layer growing as sqrt(nu t); that and its own pressure aren't in b. Nothing here is about pairs beyond this: a closure that uses this coupling between no-slip swirls has these births built in. Novelty not claimed: the parts are textbook.
