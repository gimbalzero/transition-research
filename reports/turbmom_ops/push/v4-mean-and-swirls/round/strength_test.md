# Does the idea feel how strongly swirls act on swirls? A test by hand on the whole round (Solvor, 30 December 2026)
**Unjudged. By hand, nothing run.** Uses the judged result on the family with strength c ([judge](../../../judge/round_4_proofs_derivation.md), A) and the judged wording B of [other-foundations](../../other-foundations/page.md). I grew none of these ideas; I did set the round up.

## The test
Put a number c before swirl-on-swirl in the swirls' equation only. The mean balance stays: nu U' - <uv> = tau.

    du'/dt + U.grad u' + u'.grad U + c (u'.grad u')' = -grad p' + nu lap u'                              (1)

Set w = c u'. Then w obeys the real equation, and the slope constant becomes **kappa/c** (judged; if a log slope exists that depends neither on the viscous nor on the outer layer, and turbulence lasts at c Re_tau). So in the log layer S = c u_tau/(kappa y).
A rule that gives the same S for every c is right for at most one c. And every step of its derivation that holds for all c can be kept: so the rule needs at least one step that is special to c = 1. Of the exact demands on our list, slow large swirls carrying small ones whole is the one that fixes c = 1.

**1. A condition of quiet is blind to c.** Take any condition of the form "in this region (or the whole flow), with this mean flow and this viscosity, no disturbance can be sustained" or "none can gain energy".
- *Linear or by energy:* c isn't in it; swirl-on-swirl does no work.
- *With the full nonlinear motion:* put v = w/c. The equation for w has c = 1, the same region, mean flow and viscosity, and v is sustained if and only if w is. Finite size and jumps don't matter.
So the threshold is the same for every c. If the momentum balance only hands over the stress, tau - nu U', the mean flow is the same for every c.
**All three standing forms of the [edge card](cards/edge.md) are of this kind:** A, B (with nu or with tau/S as damping) and C. So is "balls that fit" and "span tension" in the bank: sums over U alone.
*They can't be saved by another region, norm or test:* the argument uses none of them.

**2. What feels c.** A rule does if it holds the swirls' own motion: their size against the mean flow's, their displacement, or their push on each other. By the same step (v -> w/c), if a condition fixes c times the swirl size against S y, then -<uv> ~ S² y²/c² and the slope constant goes as kappa/c.

| Idea | Feels c? | Because |
|---|---|---|
| Edge A, B, C; balls (4.C); span tension (5.1) | **no** | a condition on, or a sum over, the mean flow alone |
| Census (5.3) | yes | the list is of the equation's own states, which rescale with it |
| Carried stamp, routes (F2 of the [card](cards/stamp.md)) | yes, if the routes are the swirls' own | the routes move with c u' |
| Edge through streaks of finite height (4.B), breathing mean (3.1), neutral with the others' push (2.1) | can | streaks or others act on the disturbance with strength c |
| Cat's eyes (3.2, 4.D) | yes | an eye's width comes from the swirl's own carrying: 2 sqrt(c psi/S) |
| Doubling journeys (5.2) | yes | the parcel moves with its own excess speed, so U(2y) - U(y) = (1+sqrt 2) c w |
| Full capacity (2.4) | can | folding over needs the swirl's own displacement |

"Yes" earns little: any form with squared couplings and its own clock passes (Ansgar, unjudged). It is a cheap filter for the "no" side.

## What it does to the question of the round
"What fixes the mean flow and the strength of its swirls together, *without following how trios forget?*" By 1, no condition on the mean flow alone can do it and be derived. The answer has to hold the size of the swirls' own motion. That needn't be a memory of trios: an eye's width, a displacement or a return through streaks would hold it. So the question stays open, but it is narrower.

## The three cards, as I read them
- **Census:** its own small certified lists contradict it as a statement on finite systems (Kuramoto-Sivashinsky .34 and .61 of the time average, Lorenz 18 for 23.55; the grower's numbers, one hand). In a wide box it is untested, and there is no known way to draw states without bias.
- **Stamp:** exact, no closed equation. Its one claim, that momentum mixes like a dye at Prandtl number 1, needs published data we don't hold ([librarian](librarian.md)).
- **Edge:** blind to c by 1, blind to rotation in its certified form, and its slope constant hangs on a region nothing forces.
None is a closed equation that an examiner could compute on a flow. I propose no exam with control cards on them; a judge reads this page in its place. Then the bank's ideas that feel c.

## Choices nothing forces
Where c is put (only in the swirls' equation; that is the judged family). Reading a seed that has no equation yet: "can" and "yes" are my readings. Calling a rule underivable because it is blind, while it might be right at c = 1 by luck: what is shown is only that its steps can't all hold for every c.
