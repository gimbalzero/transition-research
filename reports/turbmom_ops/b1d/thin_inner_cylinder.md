# The wall layer on a thin convex cylinder: what the equations fix

> **Judged UNSOUND AS WRITTEN, 2026-12-23** ([report](../judge/thin_inner_cylinder.md)): the algebra is right; "exact limit", "settles", "required", "contradicted" and "excludes" are too strong. Read B as conditional. Correction by the author to follow. (Note by Clara.)

**Status:** Felix, 2026-12-23, for Clara ([direction page](direction_two_walls.md), E5). Paper only, not judged; no solve, no data read. Algebra: [script](../../../validation/turbmom_thin_cylinder_limits.py), `.log` beside it.
Radius a (a⁺ in wall units), y the distance, r = a + y. *Seen:* that version 1's inner-wall friction is too low on thin cylinders (your page, Results 25, 40). So the directions below aren't blind.

## Answer
1. **The logarithmic sublayer contradicts nothing in version 1.** Any law whose length vanishes at the wall gets it from the exact stress.
2. **The damping variable is the right one.** An exact limit rules out y⁺ and keeps version 1's y√τ/ν. That settles the choice behind Result 87's 19 points, for y√τ/ν.
3. **One choice does contradict an exact limit: the stress factor and the radius factor together.** Far from a thin cylinder the length must be proportional to r and forget the radius. Version 1's is r(a/r)^0.287, which goes to zero.
4. **No form follows.** The limit says what must not happen far out. It doesn't fix the buffer layer at a⁺ 20 to 25, nor pick among forms that pass.

## Exact
**A. Sublayer.** ν dU/dy = τ. Convex, without pressure gradient: U⁺ = a⁺ ln(r/a). Pipe: U⁺ = y⁺ − y⁺²/2a⁺, *not* a logarithm.
- To first order in 1/a⁺ both are the same, y⁺ − y⁺²/2a⁺: **the sublayer feels the fall of the stress, not the shape of the wall.**
- So a ln(r/a) (Rao's variable) is a stress integral, not a geometric distance. Carried to the pipe as a ln(a/r) it has the wrong sign. It can't be the one formula for both walls.

**B. Wire limit.** Let a → 0 with the drag per length fixed, F = a u_τ² (per 2πρ), so τ = F/r. If the layer depends only on F, ν and r, no shear or stress may depend on a.
- *Viscous layer:* it depends on r√τ/ν = √(a⁺r⁺) alone; its thickness is of order 1/a⁺ in wall units.

| Damping variable | for r ≫ a | |
|---|---|---|
| y√τ/ν (version 1) | √(Fr)/ν | passes |
| y u_τ/ν | keeps a | **fails** |
| Rao's a u_τ ln(r/a)/ν | keeps a | **fails** |

- *Turbulent part:* the only length is r, so **l = c r**, and the velocity levels off as 1/√r. There is no log law there.

| Length | over r, for r ≫ a |
|---|---|
| version 1, κy τ̂^0.639 (r/a)^0.352 | (a/r)^0.287 → 0: **fails** (0.82, 0.67 at r/a 2, 4) |
| the same with equal exponents | constant: passes, but channel and pipe fit 0.639 and 0.352 |
| y√(r/a); mean circumference y(1 + y/2a) | grows: **fails** |
| idea 12, r ln(r/a) | grows slowly: **fails** |

**C. First order in curvature** (a⁺ large). The layer responds linearly to two numbers: the slope of the stress and the curvature of the wall, with its sign. Channel, pipe and convex cylinder have (−1, 0), (−1, −1), (−1, +1) times 1/a⁺. Hence, with no model,

    convex − flat = 2 (channel − flat) − (pipe − flat)      at equal a⁺, y⁺ (channel: half width a⁺)

- The right-hand side is all calibration list. It holds for y ≪ a and is **useless at a⁺ 20 to 25**, where y/a is about 1 in the buffer layer.
- *What it shows against version 1, by measurement and not by a limit:* near Re_τ 181 the pipe's length is 4 to 8% shorter than the channel's at equal stress, about evenly from y⁺ 5 to 40 ([condition 14](what_a_rule_needs.md)). Version 1's radius factor gives 1% at y⁺ 5 and 8% at 40.
  So curvature seems to act in wall units (about 7 to 14 over a⁺), not as y/a. By the mirror the convex wall's length is *longer*, the direction that raises inner friction.

**Assumed in B and C:** the layer doesn't feel what lies farther out. Large eddies can sweep across a thin cylinder, so this is the weak point, and it is no exact statement.

## Version 1's choices, one by one
| Choice | Exact limit | Verdict |
|---|---|---|
| distance d | A, B | no contradiction: near the wall any choice gives A, far out y and r agree |
| √τ̂ in the damping | B | **required** in this form |
| the number A = 25.2 | - | **not fixed.** It is a flat-wall number; the wire limit has its own, unknown. At a⁺ 22 version 1's damping argument reaches 25.2 at y⁺ 44, not 25 |
| τ̂^p with (r/r_w)^q | B | **contradicted** for r ≫ a, since p ≠ q |
| radius factor as y/a only | C with data | doubtful near the wall |

## Why there is no form
Write the length as κy (rτ/r_wτ_w)^p g(r/r_w). Version 1 has g = (r/r_w)^−0.287. The limit asks only that g stays finite and non-zero. Three made-up functions with version 1's slope at the wall all pass:

| r/r_w | 0.5 (pipe) | 2 | 3 | 4 | ∞ |
|---|---|---|---|---|---|
| version 1 | 1.22 | 0.82 | 0.73 | 0.67 | 0 |
| three that pass | 1.26 to 1.30 | 0.85 to 0.87 | 0.79 to 0.84 | 0.76 to 0.83 | 0.67 to 0.82 |

- All three lengthen the eddies around the thin cylinder, by 4 to 6% at r/r_w 2 and 13 to 24% at 4. But they differ among themselves almost as much. **Only an annulus could choose, and that is forbidden.** They also move the pipe by 3 to 7% at mid-radius, so p and q would have to be fitted again.
- The buffer layer, where you expect the fault, isn't touched by any of this.

## What I would do
Record B as a condition a future rule must meet: *far from a thin wall the length forgets the wall's radius.* It costs nothing and already excludes every factor marked "fails" above. Don't change version 1 for it. A test of C needs a cylinder with a⁺ of some hundreds, no annulus row; I know of no such data here.

## Searched
- **Our record:** Results 25, 40, 87, 90, 92; idea 12; the driving-eddy pages (S-DAMP-4 broke on this wall because it read the geometric fall of the stress as loss of drive; B says the fall *does* count, through √τ).
- **Published:** Rao's law, with a ln(r/a) in place of y; Afzal & Narasimha 1976, a log law whose constant shifts as 236/a⁺, which is a correction of kind C. *Search summaries only,* through Ali & Dey 2023, who say there is no consensus. I found no statement of B, in one search.

**Count: 0.** No candidate was solved or compared with data; the three functions g were evaluated as numbers only.
