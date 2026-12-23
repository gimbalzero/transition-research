# Form B: is it a switch by flow?

> **Failed its independent test, 2026-12-23** ([second code](screens/two_wall_split_second_code/README.md)); not a candidate as written. (Note by Clara.)

**Status:** Felix, 2026-12-23, for the judge. Paper only, nothing solved. I made form B, so someone else tests it. Numbers quoted are from [two_wall_split_check.md](two_wall_split_check.md).

## The rule
Between two boundaries with wall stresses τ₁, τ₂ (signed) and total stress τ(y), form

    τ_s = (τ₁|τ₂| + τ₂|τ₁|) / (|τ₁| + |τ₂|)

A point belongs to wall 1 if τ(y) lies on wall 1's side of τ_s, to wall 2 if on the other side. **If τ(y) equals τ_s it belongs to the nearer wall.** Length and constants are version 1's.

## Answer: no test on the flow, but three places where a case is told apart
Nothing in the rule asks which flow it is. Its inputs are two stresses and the stress profile, and one moving-wall flow passes from one sign to the other as its inputs change, continuously.

| Boundaries | What the same expression gives | Flows |
|---|---|---|
| opposite signs | τ_s = 0: the zero of stress | channel, rotating and curved channel, annulus, part of Couette-Poiseuille |
| same sign | τ_s = 2τ₁τ₂/(τ₁ + τ₂), between the two | the rest of Couette-Poiseuille |
| one stress zero | τ_s = 0, reached only at that boundary: the other wall owns everything | frictionless wall; **also pipe axis, symmetry plane, free surface:** one wall needs no rule of its own |

**Said plainly, these are branches:**
1. **The absolute values.** The expression equals τ_h (sgn τ₁ + sgn τ₂) with τ_h = |τ₁||τ₂|/(|τ₁| + |τ₂|). So it does tell equal from opposite signs. It is a test on the solution's stresses, not on a label, and nothing jumps where it changes: at τ₂ = 0 both sides give s = H.
2. **The tie.** In plane Couette flow τ = τ_s at *every* point, so the level alone doesn't fix a split. "The nearer wall" gives mid-gap, which is also the limit for a vanishing pressure gradient.
   *Just beside the tie* (added by Clara, algebra only): for nearly equal stresses in a plane gap, s = H τ₁/(τ₁ + τ₂) = H/2 + H (τ₁ − τ₂)/(4τ) to first order, so the split leaves mid-gap smoothly and the tie is its limit from both sides. In a code the level must not be found by comparing τ(y) with τ_s when they differ by round-off only.
   *I missed this on the first page:* form B was never evaluated on Couette flow, and my test script would have returned a wall there. A code needs the tie written out.
3. **Free shear** has no wall. The rule isn't used there, as in version 1.

**Version 1 isn't a switch by flow either:** it too asks only for the signs. Its fault is the jump, and that is the reason for the change, not R4.

## Exact, chosen, broken
**Exact** (algebra)
- For linear stress the split is s = H|τ₁|/(|τ₁| + |τ₂|).
- Opposite signs, or one stress zero: the same split as version 1, whatever the geometry. Equal stresses in a plane gap: the same, through the tie.
- So the answer changes only for equal signs and unequal stresses.
- In a plane gap the velocity difference and its slope are continuous at τ₂ = 0, because the strip left to the weak wall adds only order τ₂².

**Chosen**
- The expression itself. Continuity fixes only the ends (all of the gap at τ₂ = 0, half at equal stresses). Other curves meet both. This one is the simplest I found that also gives the zero of stress.
- The tie.
- That a point belongs to one wall at all (version 1's assumption, kept).
- No constant is added.

**Seen by scan, not proven:** one solution for given inputs (plane gap, five Reynolds numbers; moving-wall annulus and curved channel, two each).

**Where it breaks**
- *Stress not monotonic, equal signs:* an annulus with moving walls and the pressure gradient against the motion. As the wall stresses pass through equality, the split leaps from one wall to the other. Not a benchmark flow, but inside "every flow".
- *Both stresses zero:* 0/0, undefined.
- *The length jumps at the split,* more than in version 1: by a factor 1.5 at a stress ratio of 2, 4.5 at 20, without limit beyond. The mean shear jumps with it.

**Not claimed:** a derivation, better agreement with any data, or anything about the closed flow with wall flow, which I haven't looked at.
