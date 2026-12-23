# The wall layer on a thin convex cylinder: what the equations fix

**Status:** Felix, 2026-12-23, for Clara ([direction page](direction_two_walls.md), E5). **Judged UNSOUND AS WRITTEN** at 55f2b90 ([report](../judge/thin_inner_cylinder.md)); **rewritten to the ruling the same day.** The first version is in the history at 0371acb0.
*What was wrong:* I called a similarity assumption an exact limit, said that it settles the damping variable and excludes radius factors on their own, and read more into condition 14 than it says.
Paper only; no solve. A data reading enters through condition 14. Algebra: [script](../../../validation/turbmom_thin_cylinder_limits.py), `.log` beside it. Radius a, distance y, r = a + y. *Seen:* version 1's inner friction is too low on thin cylinders, so directions here aren't blind.

## Answer
1. **The logarithmic sublayer doesn't conflict with version 1.** With the exact stress, any law whose length vanishes at the wall gives it as the leading near-wall behaviour.
2. **Far from a thin cylinder there is a condition, but it rests on an unproved assumption (W).** Version 1 does not meet it. That is a conflict with W, not with the equations.
3. **W doesn't select a form,** and says nothing about the buffer layer at a⁺ 20 to 25, where the fault probably sits. No cause or cure of the thin-wall error follows.

## A. Sublayer (exact while turbulent stress is zero)
Convex, no pressure gradient: U⁺ = a⁺ ln(r/a). Pressure-driven pipe: U⁺ = y⁺ − y⁺²/2a⁺. To first order both are y⁺ − y⁺²/2a⁺.
- Once τ(y) is given, the sublayer feels nothing else of the wall's shape. On the convex wall it is the shape that makes the stress fall.
- a ln(r/a) (Rao's variable) is here the integral of the stress. As a ln(a/r) in a *pressure-driven* pipe it has the wrong sign. That comes from the forcing: on a concave wall without pressure gradient it would be exact.

## B. Far from a thin cylinder (conditional)
The condition, in the judge's words:

> *Conditional, not exact (assumption W).* Take a convex cylinder of radius a without pressure gradient or body force, so that rτ is constant. Assume a range a ≪ r ≪ outer scale, with r√τ/ν ≫ 1, in which the mean shear depends on neither a, ν nor the outer scale. Then the complete mixing length, all stress, radius and damping factors included, tends to c r, with c finite, non-zero and not fixed by the argument. If viscosity still matters, l/r may depend on r√τ/ν only.
> W is unproved, and large eddies sweeping across the cylinder may break it. The condition says nothing at r/a of order 1, nor about the buffer layer at a⁺ 20 to 25. No row tests it. Failing it is a conflict with W, not a refutation; passing it is no evidence for a rule.

**It is not a requirement and may not reject a rule.** A leftover power (a/r)^m is allowed by dimensions.

| Under W, for r ≫ a | |
|---|---|
| damping variable y√τ/ν | meets it. So does d⁺(a/r)^½, or either times a function of r/a that levels off |
| damping variable y⁺, or Rao's | don't |
| version 1's complete length, κy τ̂^0.639 (r/a)^0.352 | doesn't: (a/r)^0.287 is left |
| y√(r/a); y(1 + y/2a) | depends on the stress factor beside them: they meet it with τ̂^½ and with τ̂¹, not alone |
| r ln(r/a) (idea 12) | doesn't, with any power of τ̂ |

- **The range isn't there in our annuli.** At radius ratio 0.1 the stress is zero at r/a of about 3.8, and rτ is down to 0.78 of its wall value at r/a 2 and 0.41 at 3 (judge).
- **Result 87's choice of damping is not settled.** Its difference arises where y is about a. W speaks only for r ≫ a.
- Under W the velocity levels off as 1/√r; there is no log law.

## C. Small curvature
*If* the layer depends only on the local slope of the stress and the local curvature, responds smoothly and linearly in 1/a⁺, and the convex wall has no pressure gradient, then at equal a⁺ and y⁺ (channel: half width a⁺)

    convex = 2 channel − pipe

All on the calibration list. It needs a⁺ ≫ 1 and y ≪ a: useless at a⁺ 20 to 25. An annulus' inner wall has another stress slope, so it doesn't apply there.
- *Data near Re_τ 181 only:* the pipe's length is 4 to 8% shorter than the channel's at equal stress ([condition 14](what_a_rule_needs.md)); which part of the geometry acts isn't shown. Version 1's radius factor gives 1% at y⁺ 5 and 8% at 40.
- **Withdrawn:** that curvature acts in wall units, and "7 to 14 over a⁺". One radius can't show a scaling. A longer length on the convex side is an inference near a⁺ 181, not a measurement.

## Why W selects no form
Three made-up radius factors with version 1's slope at the wall all meet W. They lengthen the eddies by 3 to 7% at r/a 2 and 14 to 24% at 4, and differ among themselves by about 3 and 10 points. They move the pipe by 3 to 7% at mid-radius, so p and q would have to be fitted again.
- So this limit with that slope doesn't choose. That isn't a proof that no form can be derived.
- Channel and pipe would discriminate in part. Boundary layers along thin cylinders are another possible source. *No such data are held here;* the judge recalls Neves, Moin & Moser 1994 (a⁺ about 21 and 43), from memory, unchecked.

At a⁺ 22 version 1's damping argument reaches 25.2 at y⁺ 44 instead of 25. Whether that is right, nothing here says.

## May and may not
**May:** the sublayer results; the far results *under W*; that version 1's complete length doesn't meet W; the first-order relation under its conditions; that W doesn't select a form.
**May not:** an exact limit against version 1 or y⁺; that Result 87's choice is settled; that a radius factor is excluded on its own; that curvature acts in wall units; anything about the cause or cure of the thin-wall error.

## Searched
Results 25, 40, 87, 90, 92; idea 12; the driving-eddy pages. Published, by search summary only: Rao's law; Afzal & Narasimha 1976 (constant shifted by 236/a⁺); both through Ali & Dey 2023, who say there is no consensus. No statement of B found in one search.
**Count: 0.**
