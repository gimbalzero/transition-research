GROWER REPORT  idea=Carried stamp  commit=a9ab03fb3b839abf60c3fab75eeb009022b1ac8f

**Short of it.** I have an exact statement of what the stamp delivers, one testable claim about momentum, and no closed equation. **PARKED** for one thing: a parameter-free rule for how often and from where fluid comes home. Equivalently, how fast viscosity merges stamps.

Marks: X exact, C claim that could be wrong, M from memory and unchecked.

## The card

**Core, my sharpening.** A piece of fluid carries a value it got from a wall, and the push changes it on the way. The mean at a height is the average of what arrives. The swirl strength is the scatter of what arrives, **minus what viscosity has already merged**. Nature would have to keep the stamp well enough that pressure does no net work on it along the routes home.

**Everyday picture.** Travellers' watches. Each was set at the gate where the traveller last left and has run since. The mean is the average reading. The strength is how much neighbouring travellers disagree, after those who walked together have settled on one time.

**What is kept: three candidate stamps in 3-D**

| Stamp | Kept? | Cost of choosing it |
|---|---|---|
| Point momentum u_x | No: pressure gradient kicks it | Gives the flux directly |
| Vorticity (vector) | Only as stretched Cauchy vectors, in the mean, backward in time (Constantin–Iyer) | Stretching grows exponentially; flux needs the Taylor identity |
| Circulation of a loop winding once along the stream | Yes: dΓ/dt = G·L_x + ν∮∇²u·dl (X). Pressure drops out and stretching is inside | The loop wanders over all heights and can meet walls; no local Γ |

The loop is what the fluid truly keeps. I could not make it give a value at one height. Forms below use u_x, with the pressure as claim P.

**Homecoming identity (X for a dye θ with ∂θ/∂t + u·∇θ = G + ν∇²θ, wall values = wall speeds).**
Follow backward routes dX = u ds + √(2ν) dW until they reach a wall, at age a.
- Mean: Θ(y) = ⟨U_home + G·a⟩.
- Strength: ⟨θ'²⟩ = Var(U_home + G·a) − ⟨∫2ν|∇θ|² ds⟩, the integral taken along the route (standard stochastic calculus, M for attribution).
- Couette: G = 0, so U/U_w = (odds home is the top wall) − (odds it is the bottom). **No vorticity supply is needed**: the momentum stamp has wall values ±U_w.
- Channel: G = u_τ²/h, so U = G·(mean age). Pipe: G = 2u_τ²/R.
- Laminar check (finite differences): ages (h²−y²)/2ν and (R²−r²)/4ν give Poiseuille. In Couette the route scatter is U_w² − U² and the merged part equals it (difference 7e-12). Channel case: they agree to 4e-5. True strength is zero, as it must be.

**This corrects seed A** ("the swirls are exactly the scatter of those routes"). With ν > 0, laminar flow has route scatter U_w² at the Couette centre and no swirls. Only the scatter left after merging is strength.

**Claim P (C).** Momentum u_x = θ + e, with De/Dt = −∂x p'/ρ + ν∇²e. P says e has no mean and no mean cross-stream flux: −⟨uv⟩ = −⟨vθ⟩. The mean profile is then fixed by homecoming statistics alone.

## Forms (7 tried)

| # | Kind | Equation | State |
|---|---|---|---|
| F1 | local algebraic | ⟨u'²⟩ = (U−lo)(hi−U), stamps never merged | **Dropped.** Gives U_w² − U² in laminar Couette. Failed assumption: stamps cannot merge. Repair is F2 |
| F2 | carried (routes) | homecoming identity + claim P | **Stands as a representation.** Mean and u-strength come from one object; route statistics and merging are open |
| F3 | integral over a neighbourhood | stamps in a ball reaching the wall, uniformly mixed: k_x = ∫w(r)[U(y+r)−U(y)]² d³r | **Incomplete.** In a log layer it scales as u_τ². Weight w and reach are unforced; no flux, so no mean; same laminar failure without merging |
| F4 | rate balance (seed A) | growth of a typical route pair λ = viscous merging ν/δ² | **Dropped as stated.** For any λ > 0 the scale δ = √(ν/λ) exists, so it selects no λ unless δ is supplied. Choosing δ = wall distance is unforced |
| F5 | down-gradient vorticity | ν_t dΩ/dy balances the wall supply | **Dropped.** Couette with zero supply gives a straight line (prior-art page); no rate; stretching neglected |
| F6 | variational | most mixed subject only to the viscous merging budget | **Incomplete.** As I read it, this becomes an upper bound on transport (Howard–Busse, M), whose drag does not fall with Re. It bounds the flow; it does not pick it. I did not derive this |
| F7 | local, all ones | reach = y, v' = u', correlation 1: −⟨uv⟩ = y²U'² | **Dropped.** Every "1" is a free choice. It is Prandtl mixing length with slope κ = 1, a miss against the measured slope |

"Most mixed" and "pair growth = merging" are **two ideas**. The first is about the distribution of stamps at one instant. The second is about rates. F2 needs the second kind.

**Constants.** None in F2. It is incomplete instead. No calibration flow is used.

**Terms vanishing in plain shear.** In homogeneous shear there is no wall home, so F2 as written gives nothing there. The stamp is then the value at an earlier time, and the initial mean gradient must be supplied.

## Exact limits of F2
- **Wall:** a = 0, one stamp, so U = U_wall and θ' = 0 (X).
- **Zero stress (channel centre, pipe axis):** flux zero by symmetry, strength nonzero (X). The mixing there does not depend on a local gradient.
- **No shear and no push:** all stamps equal, strength zero (X).
- **No viscosity:** merging ⟨2ν|∇θ|²⟩ does not go to zero (dissipation anomaly, M). Routes stay spread. The limit is not handled.
- **Change of observer:** adding a speed to all wall stamps shifts Θ and leaves the scatter (X).
- **Spanwise rotation:** the point stamp becomes u − 2Ω_z y, with the same pressure caveat (X). Where homecoming levels it out, U' = 2Ω. Such regions are already observed (prior art, search summaries), so this is not new. Curvature and swirl: not worked out.

## The prediction
**Momentum and a dye are mixed identically.** Take plane Couette flow with the dye held at the two wall values, or a channel or pipe with uniform heating, at Prandtl number 1. The mean dye profile equals the mean velocity profile **at every height and Reynolds number**: turbulent Prandtl number exactly 1.
- The usual models take about 0.85 to 0.9 (M).
- Nothing forces it. Pressure–strain is a leading term in the ⟨uv⟩ budget and is absent from the dye's.
- It may already be contradicted. My memory is that simulated scalar channels give a turbulent Prandtl number near 1 by the wall and lower farther out (M, not checked). A librarian should settle this first.
- It is the old Reynolds analogy, sharpened. I claim no novelty.

**A consequence in the same spirit.** If P holds, the centreline speed is a clock: U_c⁺ = mean age since wall contact, in h/u_τ. Centre fluid would on average be tens of h/u_τ old by the viscous random-walk count. An eddy-viscosity model satisfies the same age equation, so it would not be surprised.

## Choices and what forces them

| Choice | Forced? |
|---|---|
| Stamp = u_x, not vorticity or loop | No. Picked because it gives flux; costs claim P |
| Routes with √(2ν) noise | Yes for the dye (X) |
| Wall values as boundary stamps | Yes (no slip) |
| Pressure dropped | **No. This is claim P** |
| Strength = dye variance | No. It could at best be the u-component; v and w get nothing |
| Route statistics | **Open gap** |

## Reach and cost
- **Channel, pipe, Couette, Couette–Poiseuille:** one formula, differing in G, wall values and geometry. No switch.
- **2-D and 3-D:** routes work in any geometry with a vector stamp. The push term is then not uniform, pressure cannot be dropped with any confidence, and boundary layers also need an inflow stamp. The loop stamp needs a periodic direction.
- **What F2 predicts today:** no profile, drag or strength, since the routes need the 3-D time-dependent velocity.
- **Cost:** computing the routes means computing the flow, at least the cost of a direct simulation (about Re_τ^3.5 for a channel, M). The hoped-for closed version would be a 1-D problem, with points growing about like ln Re_τ plus route statistics. It does not exist.

## What would kill
- **F2 with claim P:** a resolved Couette or uniform-source channel flow where the Pr = 1 dye mean and velocity mean differ beyond numerical error.
- **The homecoming identity:** nothing for the dye. It is exact and therefore carries no physics by itself.
- **The core** (mean and strength from one carried stamp without swirl-group forgetting): a proof that the route statistics and merging rate cannot be fixed by any condition short of following the velocity field itself. Or a flow where the same mean wall supply and route statistics go with different strengths.

## What is missing
1. A **derivation** of one condition on route statistics with no δ, reach or weight in it. The most promising place I see is self-consistency: the routes are made by v and w, which the u-stamp does not supply. A vector stamp would have to supply all three, and then the pressure returns.
2. A **measurement or computation:** dye against velocity means at Pr = 1 (tests P).
3. A **computation** from existing route data, if any: age and home-wall statistics, to see whether they have any simple invariant.

## Lab book entry
- **Question:** does a carried stamp fix mean and strength together?
- **Reasoning:** dye with push and wall values, backward noisy routes, strength = route variance minus accumulated merging.
- **Outcome (exploration, not evidence):** exact representation; mean closed only under P; routes open.
- **What broke:** unmerged histograms, and scatter-equals-strength, both fail on laminar flow.
- **What it taught:** wall momentum values remove the Couette no-supply obstacle that vorticity mixing has. The price is pressure. Loop circulation removes pressure but loses locality.

## QUESTIONS FOR THE LIBRARIAN
1. Is there any recorded dye-versus-velocity comparison at Pr = 1 (channel with uniform source, Couette), with its turbulent Prandtl number by height?
2. Did round 4's Constantin–Iyer work (Ignatius) or vorticity loops (Sibylla) already find the laminar scatter problem, or a way to close the route statistics?
3. Has a winding-loop circulation stamp with walls been tried or ruled out?

Scripts: one small laminar finite-difference check, run in my own scratch directory, which I have removed. The method is stated above with its numbers. No repository files were written or committed. I opened only the packet files and ran no wall-flow solve of turbulence.
