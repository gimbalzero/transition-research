# Card A
Numbers are rough, one hand, not checked.

## Claim
A shared thing loses by how far its holders have been moved apart, net, since they began sharing; instant speed of parting says nothing, and an undone parting is no loss.

## Picture
Walkers who part and turn back early are still together. Carried: the shared quantity and where its members were.

## Forms
Mean flow, rotation, viscosity: exactly linear. Carrying: the three mutual separations, turning with the fluid.

For carried values, with a carrier independent of the source S:
T(x1,x2,x3,t) = integral_0^t < S(X1,X2,X3, t-a) > da, Xi = where member i was at age a.
Exact, no number. Not handled: dependent (real) carriers; pressure, vector components.

- **A, phase clock (a number per trio).** theta = int_0^inf exp(-nu(k²+p²+q²)a - <Phi²>/2) da; <Phi²> = 2 int_0^a (a-r) C(r) dr; C = two-time correlation of the mismatch rate sum k_i.V(x_i). Very short carrier memory tc: loss rate ~ sigma² tc; lasting: sigma² a² in the exponent.
- **B, transport of separations (a field).** The law above; spread of X from carrier statistics. Short-memory limit: diffusion in separations with D(0)-D(r). In waves it moves exchange from trio to neighbouring trios, gain with loss.
- **C, carried strain (material).** Each element carries its deformation since the trio's birth (turning frame); memory falls with its scatter. Net deformation, never summed |strain|. Unfilled: the coefficient from deformation to loss.

No constants. Zero carrier or r -> 0: no carried loss. No viscosity: finite if carriers decay. Wall: V = 0 there, so carrying stops; not worked.

## What it says about being carried
Carrying counts only as far as it has, net, changed the separations.
- **Very slow large carrier:** counts only through what differs across the trio (as (d/k)²; not run).
- **Like-sized one:** piles up until it turns back.
- **Lasting streak:** counts in full and grows as age² until something reverses it.

## Rows M1 to M8
By hand; none gives anything on space-less nets.

| Row | A (once positions are supplied; mean in the propagator) | B | C (without its coefficient, no T) |
|---|---|---|---|
| M1 | can't fail | can't tell (pressure) | can't be tried |
| M2 | can't fail | can't fail | can't be tried |
| M3 | can't fail | can't fail | can't be tried |
| M4 | can't fail | can't fail (for carried values) | can't be tried |
| M5 | can't fail | can't fail | can't be tried |
| M6 | can't be tried | can't be tried | can't be tried |
| M7 | can't fail | can't fail | can't be tried |
| M8 | can't be tried | can't be tried | can't be tried |

## Unknowns taken and given
A: one theta per trio from two-time carrier correlations and positions, neither supplied. B: a three-point field plus two-time path statistics. C: six history fields and a coefficient. Each takes more than is given.

## Choices, and what forces each
- Separations as measure; the other choice, "a linear map is free" (relabel k -> F^-T k, k.r unchanged). The equations don't say which stretched trio is the same one.
- A: Gaussian, and the positions x_i, which nothing gives (waves are everywhere; independent uniform positions bring back harm from uniform sweeping).
- B: no choice for given carriers in the short-memory limit; otherwise a Gaussian spread is chosen.
- C: coefficient unfilled.

## What was run
Plane flow, 42 waves: 38 small coupled ones, carried by 4 given large waves of equal variance V2; Gaussian start. Share of the no-carrier exchange left, age 0.4; batch error about .02-.04.

| carrier | lasting | tc .4 | tc .1 | tc .025 | reversed every .2 | every .05 |
|---|---|---|---|---|---|---|
| V2=1 | .59 | .63 | .69 | .89 | .94 | 1.00 |
| V2=4 | .13 | .17 | .30 | .66 | .81 | .99 |

Half step: same digits. On 72 waves, V2=4: lasting .29, tc .1 .44, reversed .2 .84: order holds, sizes move.

One drift curve: F(age) from the lasting run predicts the others from their own drift (source assumed constant in birth time). rms miss of the share, ages .1-1.2:

| V2=1 | tc .4 | tc .1 | tc .025 | rev .2 | rev .05 |
|---|---|---|---|---|---|
| drift curve | .05 | .07 | .03 | .05 | .01 |
| "same unevenness, so same as lasting" | .08 | .28 | .57 | .68 | .74 |
| all energies equal (zero exchange) | .51 | .61 | .84 | .93 | 1.00 |

V2=4, drift curve: .02, .07, .02, .12, .04. Pairs with whole memory: not run, so no closeness claim against them.

**Miss:** at full return (ages .4, .8, 1.2, V2=4) exact .81-.82, curve .57-.58. More comes back than a function of net drift allows; and not all: about .19 stays lost. Drift alone is not the whole law.

## Surprising prediction
Two flows with the same carrier strength and squared strain at every instant: in one the large shear flips often. At V2=4, age .4, one keeps 13% of the exchange, the other 81% (99% when flipping four times faster). A rule reading one-time strength gives them the same.

## What would count against it
A: no positions from the equations. B: no spread without a chosen shape. C: no coefficient. Core: in a full flow, two equally strong carriers where the sooner-reversing one leaves the shorter memory; or equal net separations, well past viscosity, with clearly unequal loss.

## Weakest point
The exchange is made from three values at one point, and one carrier moves a point identically: the difference is zero. The space mean of a product of three carried fields is unchanged by any incompressible carrier. So carrying moves exchange between trios; "what a trio has left" depends on which trio is called the same, and on the kept set. In the run, waves with 3<=k²<=8 and beyond the box are absent.
