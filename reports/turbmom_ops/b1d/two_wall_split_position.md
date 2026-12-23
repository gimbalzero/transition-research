# Can one owner per point be continuous and well-posed?

> **Correction, 2026-12-23** (found by Theo; coordinator's ruling). **Couette-Poiseuille rows 46 and 47 (one wall without stress, Re 4000 and 6000) are calibration rows for rules B and C and for anything grown from them.** A plane gap with zero stress on one wall is that flow, and the guard didn't connect the two. The second code (Lena's) solved it for rule B at H/ν 900 (Theo's estimate: Re about 6140, 2.4% from row 47) and for rule C at 600 (about 3890, 3% from row 46). Rule C at 900 was only solved with a body force or with friction on both walls, another flow; it carries row 47 because it grew out of rule B's test. Whether these are more than 2% away **can't be shown from the saved outputs:** the row's number needs the bulk velocity, which wasn't stored, and at 600 the velocity difference wasn't either. So they count. At exactly zero stress both rules give version 1's own number. **No verdict changes:** the continuity through zero wall stress was also found at H/ν 7000 and 60 000 (B) and 30 000 (C), far from any such row, and form B failed elsewhere. Nothing was rerun, no target compared. Felix's own check (`validation/turbmom_v1_two_wall_split.py`) did show these gaps to the guard as this flow, and isn't affected.

> **Second code, 2026-12-23** ([outcome](screens/two_wall_split_second_code/rule_c/README.md)): holds for monotonic stress; with a reversed zone or both wall stresses near zero it can be worse than version 1. The dipped plane gap of this page at zero tilt lies 1.05% from a Couette row by its wall-speed Reynolds number (row 33); no target was compared. (Note by Clara.)

**Status:** Felix, 2026-12-23, answer to Clara's question after form B failed its [second code](screens/two_wall_split_second_code/README.md). Screen-grade, not judged, one code. [Script](../../../validation/turbmom_two_wall_split_position.py), `.log` beside it.

## Answer
**Yes to your two, so they don't refute single ownership. No to your two plus version 1's own rule on every stress profile: that combination is impossible.**

## Why form B failed, in one line
Moving the owner of a strip changes the velocity difference **unless the stress is zero there, or both walls give the same length there.** A split may therefore move abruptly only across zero stress. Form B split at a stress *level* that isn't zero. Where the profile is flat at that level the split leaps across real stress. Your reading was right.

## A rule that has both properties (rule C)
- **Wall stresses of opposite sign:** the zero of stress. *Unchanged from version 1.*
- **Same sign:** s = H|τ₁|/(|τ₁| + |τ₂|), a *position*. It replaces version 1's mid-gap, nothing else.

It uses only the two wall stresses and the gap, so no wiggle of the profile between can move it.

| Case that broke form B | Rule C |
|---|---|
| Couette flow at round-off | split at mid-gap to 10⁻¹⁶; no tie, no tolerance |
| symmetric dip of the stress, wall stresses differing by 10⁻⁹ | split 0.500000, velocity difference unchanged to the printed digits |
| moving-wall annulus through equal stresses | smooth: 44.4973 on both sides |
| τ₂ through zero (first page: plane gap, annulus, curved channel) | continuous |

**My mistake in the first page:** I described this as "A for plane gaps, the zero of stress for annuli", which reads as a switch by flow, and you rightly refused that. It isn't one. The branch is on the *sign of the wall stresses,* exactly the branch version 1 already has. In a plane gap with opposite signs the two formulas coincide.

**Against it**
- **What a next version would break with it (Lena, 2026-12-23):** where both wall stresses are nearly zero and a body force drives the flow, the velocity difference changes by 39% with the ratio of two vanishing stresses. For one rule for every flow that is a serious fault; version 1 stays within 0.4% there.
- Still a choice, not derived. The big length jump at the split stays (4.5 times at a stress ratio of 20).
- Two expressions, where B had one.
- In an annulus with both walls pulling the same way the position is a guess: with no pressure gradient it gives the inner wall more than half.
- Both stresses zero: undefined.
- For wall stresses of the same sign, an inner zone of reversed stress is owned by a wall of the other sign.

## What can't be had
**Claim.** Suppose wall stresses of opposite sign must be split *at a zero of stress*. Then no single split gives a continuous velocity difference for every stress profile.

*Argument.* Take a profile with one zero near wall 1 and shift it until its only zero is near wall 2, passing through profiles with three zeros. The left zero and the right one are different branches: each ends where two zeros merge. So a split that sits on a zero must leap somewhere from one branch to another, across a zone where the stress isn't zero. By the rule above
the velocity difference then jumps, except where the changes happen to cancel.

*Example* (made up): τ = −8(z³ − 0.12z) + m, z from mid-gap. Over the range of m with three zeros, leaping from the left zero to the right one changes the velocity difference by −1.0 to −2.9 wall units. It is never zero. Version 1 has this fault too, wherever the stress has more than one zero.

- **It doesn't touch the scored flows I know:** in channel, annulus, curved channel and Couette-Poiseuille flow the stress is monotonic, with at most one zero. It needs a body force, or a pressure gradient against moving curved walls.
- Two ways out: give up "split at the zero" (position everywhere; then the annulus is wrong), or let both walls act at a point. **So "one owner per point" is worth giving up for flows with several zeros of stress, not for E2b.**
- *Proved?* The step "leaves a branch" is; "never cancels" is shown only for the example.

## Suggestion
If E2b is ever repaired, C is the smaller change, and Lena's cases should be run on it by someone else. Nothing waits for it.

**Count: 3** (rule C: dipped plane gap, moving-wall annulus, three-zero profile), all made up, no row, no data. They didn't pass the row guard: no benchmark row has such a stress profile or such moving walls. Couette flow at round-off is the split's arithmetic only, no solve.
