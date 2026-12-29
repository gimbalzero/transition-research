CARD  claim=O2  round=v7-2

**Core.** A shared thing loses by how far its holders have been moved apart, net, since they began sharing; instant speed of parting says nothing, and an undone parting is no loss. Picture: walkers who part and turn back early are still together. Carried: the shared quantity and where its members were.

**Frame.** Mean flow, frame rotation and viscosity go exactly into the linear motion: known, the same for all like trios, not forgetting. What swirls carry is measured by the members' three mutual separations, their components turning with the fluid. Common shift and common turning are then zero by build. Common stretching changes separations, so it counts, and is undone if they return. "A linear map is free" (relabel k -> F^-T k, k.r unchanged) is the other choice: the equations don't say which stretched trio is the same one.

**Law the equations give, and where it stops.** For carried values, with a carrier independent of the source S:
T(x1,x2,x3,t) = integral_0^t < S(X1,X2,X3, t-a) > da, Xi = where member i was at age a.
Exact, no number. Memory is the whole spread of past separations, not one number. Not handled: a real carrier is not independent; pressure and vector components act on the way.

**Forms**
- **A, phase clock (a number per trio).** theta = int_0^inf exp(-nu(k²+p²+q²)a - <Phi²>/2) da; <Phi²> = 2 int_0^a (a-r) C(r) dr; C = two-time correlation of the mismatch rate sum k_i.V(x_i). Very short carrier memory tc: loss rate ~ sigma² tc; lasting: sigma² a² in the exponent. Chosen: Gaussian; **the positions x_i, which nothing gives** (waves are everywhere; independent uniform positions bring back harm from uniform sweeping).
- **B, transport of separations (a field).** The law above, with the spread of X taken from the carriers' statistics. Short-memory limit: diffusion in separations with D(0)-D(r), no choice for given carriers. Otherwise a Gaussian spread is chosen. In waves it moves exchange from trio to neighbouring trios, gain with loss.
- **C, carried strain (material).** Each fluid element carries its deformation since the trio's birth, in the turning frame; memory falls with its scatter. Net deformation, never summed |strain|. Unfilled: the coefficient from deformation to loss.
No constants; none calibrated. In plain shear the mean part is exact; every swirl-carried term stays.

**Limits.** Zero carrier or r -> 0: no carried loss. No viscosity: finite if carriers decay. Wall: V = 0 there, so carrying stops; not worked. Frame change: shift and steady rotation drop out.

**Sheet** (by hand, on structure; none gives anything on space-less nets)
A, once positions are supplied: M1-M5 and M7 can't fail (mean in the propagator); M6, M8 can't be tried.
B: M1 can't tell (pressure); M2-M5, M7 can't fail (M4 for carried values); M6, M8 can't be tried.
C: without its coefficient it gives no T: all rows can't be tried. As first written (mean strain counted) it broke M7; repaired.
**Unknowns.** A: one theta per trio from two-time carrier correlations and positions, neither supplied. B: a three-point field plus two-time path statistics. C: six history fields and a coefficient. Each takes more than is given.

**Screen numbers** (plane flow, 42 waves; 38 small ones with their own couplings, carried by 4 given large waves of equal instantaneous variance V2; exchange from a Gaussian start; share of the no-carrier exchange left, age 0.4; batch error about .02-.04)

| carrier | lasting | tc .4 | tc .1 | tc .025 | reversed every .2 | every .05 |
|---|---|---|---|---|---|---|
| V2=1 | .59 | .63 | .69 | .89 | .94 | 1.00 |
| V2=4 | .13 | .17 | .30 | .66 | .81 | .99 |

Half step: same digits. On 72 waves, V2=4: lasting .29, tc .1 .44, reversed .2 .84: order holds, sizes move. Reversed every .2, at ages .2, .6, 1.0 (same displacement) the share is .59, .59, .58 (lasting at .2: .59).

**One drift curve, no free number.** Read F(age) from the lasting run alone; predict the others from their own piled-up drift (assumes the source constant in birth time). rms miss of the share, ages .1-1.2:

| V2=1 | tc .4 | tc .1 | tc .025 | rev .2 | rev .05 |
|---|---|---|---|---|---|
| drift curve | .05 | .07 | .03 | .05 | .01 |
| "same unevenness, so same as lasting" | .08 | .28 | .57 | .68 | .74 |
| all energies equal (zero exchange) | .51 | .61 | .84 | .93 | 1.00 |

V2=4, drift curve: .02, .07, .02, .12, .04. Pairs with whole memory: not run, so no closeness claim against them.
**Miss:** at full return (ages .4, .8, 1.2, V2=4) exact .81-.82, curve .57-.58. More comes back than a function of net drift allows; and not all: about .19 stays lost. Drift alone is not the whole law.

**Surprise.** Two flows with the same carrier strength and squared strain at every instant: in one the large shear flips often. At V2=4, age .4, one keeps 13% of the exchange, the other 81% (99% when flipping four times faster). A rule reading one-time strength gives them the same. Kin (from memory, nothing read): motional narrowing (Kubo), Taylor 1921; path-following closures (Kraichnan, Kaneda) already hold two-time strain.

**Answer to the round's question, could be false.** Carrying counts as forgetting exactly as far as it has, net, changed the members' separations since they began sharing: a very slow large carrier counts only through what differs across the trio (falls as (d/k)²: judged for direct harm, not run here), a like-sized one piles up until it turns back, a long lasting streak counts in full and grows as age² until something reverses it.

**Kills.** A: positions can't be had from the equations. B: Lagrangian spread can't be had without a chosen shape. C: no coefficient follows. Core: in a full flow, two equally strong carriers where the sooner-reversing one leaves the shorter memory; or equal net separations, well past viscosity, with clearly unequal loss.

**Weakest point, as fact.** The exchange is made from three values at one point, and one carrier moves a point identically: the difference is zero. The space mean of a product of three carried fields is unchanged by any incompressible carrier. So carrying moves exchange between trios; "what a trio has left" depends on which trio is called the same, and on the kept set. In the run, waves with 3<=k²<=8 and beyond the box are absent.

**Log: 8 tried, 3 carried.** (Comparisons run: 12 carrier cells, 10 drift-curve cells, one step and one box check.) A, B, C. Wave twin of B (walk of trios; same law, not counted). Dropped: D, remove the best linear fit first (another claim; needs a region). E, smooth the carrier to each member's size (window). F, independent positions per wave (uniform sweeping returns). G, scatter of full displacement in a fixed frame (fails M2).
