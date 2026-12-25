# Konrad's one reply on the fold ladder (round four, 2026-12-25)

Paper only, unjudged. Algebra on made-up fields: `check_reply.py`, `check_reply.log` (seconds). No tile or flow solved, no turning-point value looked up or used. card.md is unchanged.

| # | Asked | Answer |
|---|---|---|
| 1 | Shear with sign and direction | **Derivable, but not with one pattern per size.** The derived form has no steady small patterns (Result E), so this mends the largest size only |
| 2 | Spacing in height without walls | **Nothing in the equations fixes it; argument below.** It also reaches flows with walls, which my card and the examiner's "P walls" missed |
| 3 | Box without mean flow | **Steadily stirred: only the largest size. Fading: nothing.** So this is not one equation for all flows |
| 4 | Keeping direction and variety | 4 more variables (7 with rotation); about 6000 core hours for one table. It buys nothing, because of Result E |
| 5 | Plan filling, and laminar flow | Neither is derived. **Rule 8 is withdrawn**; laminar flow stays a solution |

**In short: the ladder can't be mended inside its core as worded.** "One *steady* pattern of *each* size" collides with an exact statement at every size but the largest. The verdict belongs to the examiner and the judge; I offer them the contradiction.

## 1. The shear, derived
Write the flow as mean + patterns of all sizes. Assume only a gap between sizes. Then pattern n sees, at each place X of the larger ones, the full gradient
**G_n(X) = grad U + sum over larger m of grad u_m(X)**, sign, direction, stretching and turning included. It returns the full stress sigma_n(X) = -<u_n u_n>, and pattern m feels div of sigma_n summed over the smaller n.
- The mean enters by its own U(y), signed, or by U(y) and W(y) if it twists. The largest pattern sees nothing else. With one size this is the exact steady equation, so channel centre, jet and twisted mean are right *for the largest size*. The examiner's speed difference of 2 becomes 0.
- Energy closes exactly: what m loses to n is <sigma_n : grad u_m>, and n receives <sigma_n : G_n>. No scalar viscosity is needed, so assumption (a) shrinks to the gap in size.

**But L1 can't keep one pattern per size (exact, three lines).** If pattern n is the same everywhere, sigma_n is a constant. The average of grad u_m over its period is zero. So n takes *no* energy from any larger pattern (check: 2e-15; a stress that follows the place: far from zero).
My S_n² charged the larger patterns for work that identical, signed copies can't do. The examiner calls the fault a missing rule, "the mildest in the table". I disagree: it is deeper. **Sign and energy together force the pattern to change from place to place.**

## Result E (new, exact): a repeating steady pattern lives only in simple shear
Let a small pattern be steady, in any uniformly moving frame, on the flow G x with G constant, and repeat after a step p.
Subtract its equation at x from the one at x + p. Everything repeats except the carrying, which leaves **(G p).grad u = 0**. (Pressure can add only a constant, and its average along that line is zero.) So the pattern doesn't vary along G p.
- A pattern that varies in every direction needs G p = 0 for each of its repeats. Two repeats in a plan plus no divergence leave **simple shear only**. Three repeats leave G = 0.
- Copies filling the plan in any flow that stretches can't be steady. Simple shears are a set of measure zero among gradients.
- On made-up random gradients 0.2% are within 10% of simple shear, 0.5% with equal mean shear added, 10% with a mean shear three times stronger. Typical stretching is 0.15 to 0.27 of the shear strength, so it isn't slow against the pattern's own life.

*Conditions:* uniform G over the pattern (a gap in size), uniform viscosity, exact repeats, bounded motion, steady in one frame.
*Ways round:*
- **Lone, unrepeated states.** Burgers' vortex is steady in a strain, but at any strength: a free number and no turning point.
- **Patterns repeating in time.** Lattices that return to themselves exist for some plane strains (from memory, Kraynik & Reinelt), not as a general rule. This follows motion in time and leaves the core.
- **No gap in size:** all sizes locked in one steady wave. That is the full steady equation, with cost growing like a simulation's grid.

## 2. Spacing in height
**Dense copies can't be steady.** Take p pointing up in uniform shear S: G p = S p along the stream, so by Result E nothing varies along the stream. Such motion can't feed itself in plane shear. In plain words: copies at different heights ride at different speeds.
**Sparse copies leave the spacing D free.** Suppose a lone state of finite height exists at given stress tau. It takes a fixed bite B out of the speed difference (B > 0, since its stress does positive work). Copies far apart barely touch, each steady in its own frame, so every large D is an equally good answer in that limit. Then
N(D) = (tau D/nu) / (tau D/nu - B), which falls from above 1 to 1 as D grows. The stress carried therefore depends on D, and no equation is left to choose it.
- *"No room left"* doesn't choose it either. In the gap the shear is the old one, so a new copy always fits until copies touch, and touching copies aren't steady.
- *Weak points of the argument:* it uses the far-apart limit, and a lone state with finite height is assumed.
- *With time allowed,* copies pass each other periodically and D becomes a shape of a repeating solution. Whether some D is then preferred isn't shown.

**A correction against myself.** Between walls L1 is countable only because each size is one wave with one speed. Such a wave sits near a wall or at one height; it does not fill the channel. The small swirls at mid-height, which Richardson's law on my card needs, are stacks again. So the missing spacing is there too, and "P walls" on 1.2 is too kind. The 4/3 law holds only *if* each size fills space.

## 3. A box without mean flow
- **Steady stirring.** A force f(x) belongs in the equation of every pattern (a pressure gradient is one such force) and is zero elsewhere by itself, so there is no switch. The largest size is the steady flow under f, which exists at every viscosity (standard result). f sets its size, not a turning point. The smaller sizes meet its gradients and fail by Result E. So the box gets no chain of sizes and no box constant.
- **Stirring that varies in time.** No steady state; no answer.
- **Fading.** The only steady state is rest. In coordinates that grow with the swirls the flow is x' = -(growth rate) x, so G is a multiple of the identity, G p is never zero, and **no repeating steady pattern exists there either.**
  With the size pinned by the box and viscosity falling as 1/t the obstacle goes away, but that is a special late stage.
- **The same holds for a layer that thickens in time,** the usual stand-in for a jet or wake, in its own growing coordinates. There it can be neglected only while spreading is slow against the pattern's life: one more assumption, which the card did not list.

## 4. What direction and variety cost
G has 8 numbers. Turning the axes removes 3 and its strength sets the size, so **4 variables remain, 7 with rotation**. This breaks the brief's "height and one or two more".
| Way | Count | Core hours |
|---|---|---|
| One table of tile stress against G, 5 points per variable | 625 tiles x 10 (2 waves, examiner's count) | 6000 (2000 to 19 000), once for all flows without rotation |
| The same with rotation | 78 000 tiles | 800 000: out |
| A tile at every place of the next larger pattern | about 25 000 per size, multiplied at each size | out |

After the first table a flow would cost about as before (10 per size) and still grow as ln(Re_tau). But by Result E nearly every entry would be empty for steady patterns. With repeating ones each entry costs perhaps 100 times more (guess). **So the ladder's low cost came from throwing away the variety; it isn't a property of the mended form.**

## 5. Plan filling, and laminar flow
- **Plan.** Copies at one height share one speed, so filled, steady patterns are allowed. Rule 7 picks a spacing if the least size occurs at a finite one. That is an existence assumption a solve could check; if the least size occurs for lone copies, the plan is empty and carries no mean stress. That real patterns stand without gaps is a premise.
- **Laminar flow.** Rule 8 was a decree, and too early, as the examiner says. Without it the equations have at least two answers, laminar and laddered. By Result A no identity separates them, and stability doesn't where laminar flow is stable. What is left is a premise in words, "turbulence is there and lasts". The ladder can't say from which speed on.

## Other points
- **Result B: I accept the judge.** The bound counts pieces of length T, not solutions, and needs visit lengths fixed by the labels. I withdraw "a finite set can't do it" for the mean profile.
- **Kill of the core by greatest friction: withdrawn**, for the examiner's reason (it must exclude laminar flow, and then hardly ever fires).
- **The first check, one tile at its turning point (4 core hours or more), is no longer worth its cost for L1.** The form falls on paper first.

## What survives
1. One pattern at the largest size, on the true signed mean, at finite strength and without a neutral mean: the piece the examiner says Evander's ladder lacks. It needs somebody else's account of the smaller swirls.
2. The energy sum over sizes, with full stresses.
3. **Result E as a test for others:** any closure with *steady, repeating* small motion in the gradient of larger motion must answer it. Small swirls in a stretching flow have to change in time, or be described by averages.

**What would refute this reply:** a steady pattern, periodic in two directions and varying in all three, in a uniform gradient that isn't simple shear; or a derived condition that picks D.
**Count:** forms tried now 6 (four on the card; signed with one pattern per size, broken by energy; signed with patterns that vary by place, broken by Result E).
**Known before?** Result E is one subtraction and probably known to specialists; I did not search for it.
