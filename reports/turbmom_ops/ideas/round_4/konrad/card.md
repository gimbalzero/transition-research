INVENTOR REPORT  blocker=short steady equation that knows more than pair averages  commit=e2544b9b

# Exact and repeating solutions: what they can and can't close (Konrad, round four, 2026-12-25)

Paper only, unjudged. No flow solved or stepped. Algebra checks: `check.py`, `check.log` (under a second).
**First core, noted before reading:** the mean is a sum over unstable exact solutions, weighted by their instability; at high speed each reduces to a local streak-roll-wave state.
**Where I ended:** that core gives a negative result with conditions (section 1). What it leaves open is one local state *per size*, each just able to exist (section 3). I expect its present form to miss the slope.

SUMMARY
1. Weights from instability: exact in principle; no finite set can do it for the whole flow. Two forms.
2. **Fold ladder** (worked out): every size holds one steady state at its turning point, fed by the larger, damped by the smaller. Three forms.
3. Whole distribution at one size, chosen by vanishing molecular noise. Two forms, parked.
4. Vortex-wave limit alone: a reductio. One form, one repair.

## 1. The argument: what can't work, and why

**Result A (exact). No steady identity can choose the answer.** Let "average" mean any average that does not change in time under the equations. Laminar flow, each steady wave, each repeating solution and turbulence all give one.
Each one satisfies *every* steady averaged equation: momentum, energy, size by size, products of any order, uniform carrying, possible averages. These equations are linear in the average, so every weighted sum satisfies them too.
- So in a channel the complete endless list of steady averaged equations still has the laminar flow as a solution, and all mixtures with it. A steady theory needs one statement more: *which* solution. That statement is not an identity.
- No weight can come from "an optimum forced by an exact identity": all identities are already met, whatever the weights.
- *Conditions:* steady averages; same geometry and drive. Inequalities and stability statements are not covered: they are where the choice must come from.
- *Meaning for us:* knowing more than pairs is needed, but not enough. A steady equation must also say why its state is the visited one.

**Result B (exact under its conditions). A finite set is never the turbulent average, and the set needed grows without useful bound.**
Take n solutions, visited in random order, each visit lasting at least T. The disorder this makes per unit time is at most ln(n)/T. For the observed average of a chaotic flow, disorder per time equals Lambda, the sum of the positive growth rates (Pesin; Ruelle; the project's own page `first_principles/EXTREMUM_from_equations.md`, section 4, has this principle).
Hence **n >= exp(Lambda T)**. With no switching the disorder is zero, so any fixed weights on a finite set of unstable solutions miss it.
- Lambda adds up over independent pieces of flow. Estimate: one growth rate per smallest swirl, 1/(size³ x its time), smallest size+ about y+^(1/4), time+ about y+^(1/2). Integrated over a channel, this gives about Re_tau² per area h². One large turnover then makes **ln n grow about as Re_tau³**; for one attached tile of height y it grows about as y+³.
- Toy check: with M independent copies and visits of 4 steps, n is at least 12 for M = 1 and 4e10 for M = 10.
- *Conditions:* the flow is chaotic in the regular sense (hypothesis, as on the project's page); the set is to reproduce the whole average, growth rates included; the solutions are of the full equations.
- *What escapes:* (i) only the mean profile is asked for. Then a few solutions with the right weights always exist (a profile on m heights needs at most m+1, if it lies between them), but the weights are free numbers. (ii) Pieces small enough that Lambda T is of order one, with smaller motion replaced by its effect. Then n doesn't grow with speed. **(ii) is the only door I see; section 3 goes through it.**

**Result C (exact, simple).** Without a drive or a mean gradient the only steady flow in a box is rest: energy in is zero, so loss is zero. A freely decaying box, and a jet in fixed coordinates, have no such solutions. They can exist only against a gradient kept up by something larger, or in coordinates that spread with the jet.

**Result D (scaling). One layer of vortex-wave states with molecular viscosity can't carry turbulent stress.** Lower-branch states have streaks of order one and rolls of order nu/size (Wang, Gibson & Waleffe 2007). So rolls times streaks carry (nu/size)(S size) = nu S, whatever the size. The wave's own stress is smaller (my scaling).
Stress is then a fixed multiple of the viscous one, at any speed and any cell size. With constant stress the mean is a straight line, not a logarithm. This is a hand reason why single states run far too fast.
Blackburn, Deguchi & Hall (2021) do derive a logarithm from arrays, with a second condition from higher order. I read the abstract only, so I can't say how that fits.

## 2. The candidates
**C1. Weights from instability.** *Core:* a flow spends time near a solution in proportion to how slowly it is thrown out.
- Form 1a, cycle expansion: weight of orbit p is 1/|product of its unstable factors|. Short orbits first; long ones enter only as differences from products of short ones. Toy: 0.700, 0.594, 0.548, 0.526 ... 0.503 at length 8; exact 0.5. Equal weights give 0.301; single solutions 0, 1 and 0.247.
- Form 1b, hopping between local states of one tile, rates from growth rates and connections, tied by "disorder = expansion".
- Steady, nothing fitted, but Result B rules it out for whole flows. In one tile of section 3 it is the natural second form. **PARKED:** no rule says beforehand when the sum may be cut.
- Published: weights tried in two-dimensional box flow did no better than equal ones, with too few solutions; later weights were *learned from data* (Chandler & Kerswell 2013; Page et al. 2024).
- *Kills form:* truncations that don't settle in one tile. *Kills core:* a settled sum that misses the tile's own mean.

**C2. Fold ladder.** Section 3.

**C3. The whole distribution at one size.** *Core:* molecular agitation, however weak, picks one average out of the many of Result A; its strength drops out.
- Form 3a: the steady probability equation for one tile's amplitudes, with thermal noise, noise to zero. Linear, with one solution for a tile cut to finitely many amplitudes, if the noise reaches all of them.
- Form 3b: the same as a hopping matrix between cells of the tile's state space.
- It answers Result A honestly, but its unknown depends on as many variables as there are amplitudes, not two. **PARKED:** missing is a derived reason to keep only a few.
- *Kills form:* the answer moves with the number kept. *Kills core:* the average depends on the noise strength as it goes to zero.

**C4. Vortex-wave limit in every layer.** *Core:* only the cross-plane pattern and one wave matter. Form 4a, molecular viscosity: fails by Result D. Repair 4b: viscosity from smaller sizes. Then stress fits at any height, but speed has been scaled out and nothing fixes the size. A turning point needs *finite* speed, which leads to C2. **PARKED:** a size condition is missing.
- *Kills form:* Result D, for 4a. *Kills core:* tile states whose stress needs many wave lengths along the stream.

## 3. The fold ladder, worked out

**Core.** *Turbulence holds one self-sustaining pattern of each size. To the next larger pattern, all smaller ones together are nothing but extra viscosity. A new size appears as soon as it can live, so every size sits at its turning point: a little smaller, and it could not exist.*

**Mechanism.** The mean momentum equation needs more flux than viscosity gives. The smallest pattern that can live in the present shear appears and carries flux, which raises the viscosity felt by anything larger. The next must therefore be bigger to live, by a factor the pattern itself decides.
The sequence goes on until the next size no longer fits the flow. Lower-branch and upper-branch states meet at the turning point, so no branch is chosen.

**Unknowns, for sizes n = 1 (smallest) to M:** mean U(y); per size a steady wave u_n(x, y, z), p_n, its speed c_n, its width l_n, its shape a_n (length over width) and its direction in the plan.

**Closed equations (form L1, layer by layer)**
1. Mean: (nu + sum over n of e_n) dU/dy = total stress(y), exact momentum law. e_n is the viscosity added by size n.
2. Viscosity felt by size n: v_1 = nu, v_(n+1)(y) = v_n(y) + e_n(y).
3. Strength of shear felt by size n: S_n² = (dU/dy)² + sum over larger m of <2 s_m:s_m>, s_m the strain of pattern m, averaged over the plan.
4. Pattern n, steady in its own frame: (S_n-flow + u_n - c_n).grad u_n + v S_n e_x + grad p_n = div(2 v_n s_n) + mean of its own stress; div u_n = 0; no slip at every wall. "S_n-flow" is the shear flow with slope S_n(y).
5. Added viscosity: e_n = -<u v>_n / S_n.
6. Turning point: the linearised form of 4 has a zero mode beyond the two shifts. This fixes l_n.
7. Shape and direction: l_n is least with respect to both.
8. Stop: the last size is the last one for which 4 to 7 have a solution in the given flow. If none, nothing is added and the flow is laminar.

**Count.** U from 1; u_n, p_n from 4; c_n from fixing the pattern's place; l_n from 6; a_n and direction from 7. As many conditions as unknowns between walls. **Without walls one is short:** how far apart copies of one size sit *in height*. Conditions 6 and 7 give a curve there, not a point. That is a missing number.

**Exact consequences (homogeneous case, checked to 7e-16 on 1000 random ladders)**
- Energy: size n gains e_n S_n² and loses v_n<2 s_n:s_n>. That loss splits into heat (nu) and the supply of each smaller size. Total supply equals total heat. If sizes are fed by the mean alone, energy vanishes (control: 8.00 against 4.00).
- The same flux passes every size: **eps = v_(n+1) S_n²**.
- At the turning point let N = v_(n+1)/v_n and R = S_n l_n²/v_n. Both are properties of one pattern. Then l_(n+1)/l_n = N^(3/4), v grows as l^(4/3) and swirl energy as (eps l)^(2/3). Richardson's and Kolmogorov's laws come out; they are not put in.
- In a wall layer the largest pattern at height y sees the mean shear, and the slope constant would be K = (l/y) sqrt(N/R). N/R is just the friction coefficient of the tile.
- So box constant and slope constant come from the same N, R and pattern. Neither can be adjusted alone.

**Form L2, one attached pattern.** For a long constant-stress layer put l_n = l_0 r^n, v_<(y) = u_tau l g(y/l), and require the stress shares T(y/l_n) to add to 1 at every height. One steady pattern in log height; unknowns u, c, r, shape and the shear function; r is the least ratio for which a solution exists. Assumed, not shown: such a least ratio exists at a finite shape.
**Form L3, instability instead of the fold.** Same ladder, but each size sits where tile turbulence neither dies nor lasts: escape rate zero, from C1's sum. This is a statement about visits, so it meets Result A more honestly. **PARKED:** needs C1's cut rule.
Forms tried: L1; L1 with sizes fed by the mean alone (**broken**, energy); L2; L3. Four in all.

**Exact:** 1, 8's laminar case, the energy sum, Richardson scaling given the rest.
**Assumptions (4):** (a) smaller sizes act as a scalar viscosity; (b) one steady pattern per size; (c) no room is left, so each size sits at its fold; (d) only the plan-averaged strength of the larger motion matters, its direction not.
**Choices (2):** which symmetry families are searched for the least size (that it is the least of all can't be certified); sizes are filled from the smallest upward. *Numerics:* grid and number of wave lengths along the stream; both must settle.
**Missing numbers (1):** the spacing in height without walls. No number is taken from experiment, simulation or a known answer.

**Demands**
| Demand | State |
|---|---|
| Energy | exact over all sizes (above) |
| Possible averages | each pattern: yes. The smaller sizes' stress as a scalar viscosity needs shear stress at most 2/3 of their energy: must be checked, not guaranteed |
| Uniform carrying | each pattern has its own frame; larger ones enter by gradients only, so a swirl 10 times larger at equal energy counts 100 times less in S_n² |
| Turning | the direction is an unknown, found by 7, so a spiralling mean needs no extra rule |
| No slip, y³ | u about y, v about y²: e_n falls as y³ |
| Laminar | exact solution, and the only one below the first fold |
| Rotation | Coriolis force stands in every pattern; big ones feel 2 Omega/S_n most. Assumption (d) is worst here |

**Flows.** *Box:* the supply comes from the stirring; needs the spacing. *Jet:* the largest pattern must live in the jet's own shear, in coordinates that spread; none can sit on the axis, where shear is zero. Published states sit at a jet's edge (Deguchi & Hall), and equilibria in unbounded shear exist (Sekimoto & Jimenez 2017), so no wall is needed as such.
*Curved, turning channel:* as written, with the curvature terms. *Unequal walls:* two ladders grow from the two walls with their own stress; where they meet, 7 decides. *2-D and 3-D:* smaller sizes stay local; the largest patterns need the cross-section. Non-local quantity used: the pattern over its own height.

**What it carries that pairs lose.** The phase between three members of a pattern. By hand: a1' = g a1 + b1 a2 a3, a2' = -n2 a2 + b2 a1 a3, a3' = -n3 a3 + b3 a1 a2, b1+b2+b3 = 0. Steady state: a1 a2 a3 = g n2 n3 /(-b1 b2 b3), no memory time needed.
Flip one sign: all pair averages are the same, the exchange is reversed and the state is not steady. Pairs can't tell the two apart; a pattern can. Pair theories must build the exchange from a memory.

**Cost.** Estimate, not timed. Pattern: about 50 heights x 32 across x 8 along, because each size sees only its own moderate R. One direct Newton step on blocks of about 32 x 9 x K rows: 8 s at K = 1 kept wave, 9 min at K = 4. With 30 steps and 10 rounds between sizes: 0.7 core hours per size at K = 1, about 45 at K = 4; iterative solving should give about 0.5 to 5 per size.
A few sizes at Re_tau 180: **about 2 core hours at K = 1, 2 to 20 with several waves.** The number of sizes grows as ln(Re_tau), so p is about 0 and the line is 30. It passes at K = 1; with more waves it is within a factor 3 of the line, so it must be timed. In long wall layers the sizes repeat and one solve serves all.

**Constraints and ledger.** R1, R2, R3, R5, R7, R8 by construction. At risk: R10 (jet spacing, zero shear), R6. Neighbours:
- *D78* (marginal stability can't set the constants): linear and energy conditions on the *mean*, with full eddy viscosity. Here a *nonlinear* state's existence is at stake, with the smaller sizes' viscosity only. D78's assumption A78.1 (no gap between sizes) hits (a) in full.
- *Scout 2026-12-16, wall offset, charter 1:* one state for the buffer layer, branch chosen. Here all sizes, no branch.
- *Leontine's ladder* follows motion in time. *Restricted model:* K = 1 resembles it, but keeping more waves is numerics here.

**Surprising prediction.** Raise Re_tau slowly: the mean flow does not change smoothly. Each time a new largest size fits, friction jumps up, at speeds in a fixed ratio N. I know of no such steps in data.

**Kills**
- *L1, L2:* N not well above 1. Then neighbours are about equal in size and (a) contradicts itself. The solve tells this without any data.
- *L1, L2:* the tile's friction coefficient at the fold too small for a wall layer. **Do this first; it needs one tile only.**
- *Core:* if the greatest friction coefficient over *all* states of the tile, fold or not, is too small, then no ladder of single patterns over a scalar viscosity can work. That kills the core as worded.
- *Core:* measured large patterns that lose energy to smaller ones in a way unrelated to their strain.

**Weakest point.** Friction coefficients fall as R rises, and known folds lie at R in the hundreds while N at a fold is modest. So I expect the slope constant far too small, that is, a mean flow far too fast, like published single states.
*Disclosure:* I made this rough estimate in my head from remembered fold values. No number was computed or used to choose anything, but I am not blind to its direction.
Next weakest: exact states exist well below the speeds at which turbulence lasts, so onset comes too early in Couette flow (from memory). L3 is meant for that. And of 96 equilibria in a two-size Couette model none had the right energy balance; long repeating solutions did better (McCormack et al. 2024). That speaks against (b).

## 4. Who had it before
- Attached and small-scale exact states: Yang, Willis & Hwang 2019; Eckhardt & Zammert 2018. Neither gives a slope constant, as far as I saw.
- Turning point against an eddy-viscosity length in unbounded shear: **Sekimoto & Jimenez 2017, nearest to L1.** There the length is a parameter. I found no use of the fold to *fix* it (abstract read). It holds the fold value the first kill needs; I did not look it up.
- Repeating solutions with a model viscosity in a box: van Veen et al. 2018, over 200 unstable directions, so one orbit at high speed is far from simple.
- Every size marginal: the spirit is Malkus 1956, with linear waves. Fold at every size, setting the ratio of sizes: not found in one extended search. Low confidence.
- Results A and B follow from standard theorems. I found no source that uses them to rule out steady closures or count solutions for a channel.

**Our own work in other words.** Terms: exact coherent, invariant solution, periodic orbit, edge state, vortex-wave, travelling wave, Nagata, Waleffe, self-sustain, marginal, turning point, saddle-node, invariant measure, ergodic, Malkus, local Reynolds, greedy.
Hits: scout pages 2026-12-12c, 12-16 (three), D78, `EXTREMUM_from_equations.md`, round-four prior art, the first rung (one viscous rung, fitted). None holds the fold ladder or the count n >= exp(Lambda T).

PAPERS (a: abstract or summary only; m: from memory)
- Wang, Gibson & Waleffe 2007 (a) arxiv.org/abs/physics/0703072 | Hall 2018 (a) doi 10.1017/jfm.2018.425 | Blackburn, Deguchi & Hall 2021 (a) doi 10.1017/jfm.2021.616
- Sekimoto & Jimenez 2017 (a) arxiv.org/abs/1609.06040 | Yang, Willis & Hwang 2019 (a) eprints.whiterose.ac.uk/139818 | Eckhardt & Zammert 2018 (a) arxiv.org/abs/1710.00741
- McCormack, Cavalieri & Hwang 2024 (a) arxiv.org/abs/2306.16944 | van Veen et al. 2018 (a) arxiv.org/abs/1809.08649 | Page et al. 2024 (a) arxiv.org/abs/2212.11886
- Chandler & Kerswell 2013 (a) arxiv.org/abs/1207.4682 | Deguchi & Hall, canonical states and the planar jet (a) | Malkus 1956, Pesin, Ruelle (m)
