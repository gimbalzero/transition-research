# What shear alone does to a streak's drag (Ada, 1 January 2027; paper, one hand, unjudged)
**JUDGED: unsound as worded, the symmetry core right under conditions** ([report](../../judge/push_shear_alone_derivation.md), Ermesinde; its wordings bind). What falls:
- **"Equation 4 is no accident": withdrawn.** That number is the mean of the streak's brake (1.23 +- .09 of the crowd's stress) and the roll's (.82 +- .08); two misses cancel, and this page speaks of the streak's alone.
- **"Close for like size": withdrawn** (1.25 to 1.60 without viscosity). "Within 7%" is 8%. **The rows at S t = 6 and 8 are not converged** (too few angles): the wide limit stays 1.000 there.
- "Lost for good" wasn't tested. "No new unknown" holds for a weak streak only. The demand is requirement R2 applied to a streak; any rule that knows no direction meets it, so it separates none.
- Needed and not listed: one settled state for each shear (not known to exist in endless shear), no roll beside the streak, width taken first and time second.
**Question.** How much does the crowd brake a streak before the swirls act on each other at all, and why did "the crowd brakes a streak with the same viscosity as the mean flow" come out near 1 in the small box (`ada-day/strength/page.md`, equation 4, read after the fact)?
**Searched:** turned shear, streak viscosity, rapid distortion, brake streak mean. On file: the turned shear for the *push on the roll* (Vivienne-0101-3, -6). Not found: what it says about the *drag on the streak*.

## 1. Exact, for a wide streak that lasts: turn your head
The mean shear is S in height y. A streak adds a slope g across the span z. Where the streak is much wider than the swirls and lasts longer than they remember, they feel one even shear, the arrow **G** = (S, g) in the plane (y, z). Nothing in the equations or the endless fluid prefers y to z. So the stress arrow can only lie along **G**:

    -<u'v'> = nu_T(G) S,      **-<u'w'> = nu_T(G) g**,      G^2 = S^2 + g^2,   one and the same nu_T.

*The crowd brakes such a streak with exactly the viscosity with which it drags on the mean shear.* This uses the full equations; swirls may act on each other as they like. Needs: no wall or box that marks a direction, a crowd with no memory of a marked start, wide, lasting. Mirror symmetry rules out a part across **G**.
For a weak streak the drag is nu_T(S) g. **It is a demand every rule of ours must meet, with no number in it.** Pairs meet it in endless fluid, since they too know no direction (by symmetry; not computed).

## 2. A streak as narrow as the swirls: linear swirls only
Swirls born round, all of size 1/k, at t = 0 in the shear S; they ride, tilt and stretch, and don't act on each other. A weak held streak of wave number b. Second order, exact linear answer with both neighbours k +- b; an integral over angles, no flow run. Drag on the streak over drag on the mean:

| S t | b/k = .02 | .25 | .5 | 1 | 2 | 4 |
|---|---|---|---|---|---|---|
| no viscosity: 1 | 1.000 | 1.01 | 1.05 | 1.25 | 2.09 | 2.56 |
| 2 | 1.000 | 1.01 | 1.04 | 1.29 | 2.45 | 3.15 |
| 4 | 1.000 | 1.01 | 1.07 | 1.59 | 3.67 | 5.16 |
| 8 | .975 | 1.16 | 1.69 | 3.32 | 7.72 | 11.3 |
| viscosity .1 S/k^2: 1 | 1.000 | 1.00 | 1.02 | 1.13 | 1.65 | 1.25 |
| 2 | 1.000 | .99 | .97 | 1.02 | 1.52 | .94 |
| 4 | 1.000 | .97 | .93 | 1.04 | 1.60 | .82 |
| 8 | .94 | 1.20 | 1.86 | 2.88 | 3.03 | 1.17 |

- **The limit comes out as 1.000, as section 1 says** (the first check of the program; finer angles and half step agree to .3%).
- **Up to b = k/2 and S t = 4 it stays within 7%**, with or without viscosity. At b = k within 13% with that viscosity, but up to 60% too much without.
- Later, and for narrow streaks, the streak is braked *harder* than the mean: with no viscosity the gap grows with time and has no end. What ends it is swirls acting on each other (or viscosity).
- So shear alone does give a drag, and it has the right sign; but **how much depends on how long a swirl remembers**, and that shear alone can't say. -<u'v'>/energy itself goes .23, .33, .32, .28, .16 at S t = 1, 2, 3, 4, 8.

## 3. What it says
1. Equation 4 is no accident: exact for a wide lasting streak, close for like size if swirls remember for no more than about four shear times. It was guessed from numbers; now it has a reason. In the box the streak is *not* wide, so its closeness there is not proved by this.
2. Energy is lost for good here without any swirl acting on another, by swirls of all angles turning at their own rates (Engelburg's second way).
3. What is left unknown is one thing in this limit: nu_T(S), a mean property of even shear. The streak adds no new unknown to its drag when it is wide.
## Not done, and choices
Round birth at one moment, one size (made up, to be replaced by a spread of births: nothing forces it); weak streak; streaks that vary in y; the roll's brake; walls, where section 1 fails because the wall marks y. The value of viscosity .1 was an example. The expectation 1 for the wide limit was mine before the run but wasn't pushed first.
