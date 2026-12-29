# Card D
Numbers are rough, one hand, not checked.

## Claim
Each time a member gives energy away, the matching part of what was shared goes with it.

## Picture
What three eddies share is like a sum held on their energy. It doesn't age on the shelf. So a group giving nothing away keeps its pattern, however carried.

## Forms
T = <u_a u_j u_k>, E_x = R_x/2. Viscosity takes, per second, 2 nu k_x² E_x from each member and exactly nu (k_a²+k_j²+k_p²) T from T. So T loses half the fraction of energy each member gives up. Also exact for independent stirred, damped swirls. L linear terms, S = sum A R R. No constants.

- **F1, net per trio (algebraic).** T = S/(N_a+N_j+N_p), N_x = nu k_x² + sig_x, sig_x = sum over x's trios of max(0, -A_x T)/R_x.
- **F2, each one-way channel.** sig_x = sum theta (-A_x A_y)_+ R_z (y, z the two partners, either order); d theta/dt = 1 - (sum of N) theta; T = theta S.
- **F3, carried balance.** dT/dt = L T + S - (sig_a+sig_j+sig_p) T, F1's sig at that moment: memory runs on energy spent, not on time. Settled, F3 = F1.

With very many partners, spending counted only inside the trio gives sig -> 0 (falls about N^-2.4; no memory loss but viscosity). So: a trio's memory is ended by its three members handing energy to all their partners and to heat. Reach: decay, forced, shear, walls, 2-D, 3-D.

## What it says about being carried
In F1 a uniform ride counts for nothing. F2 counts all of it, divergent.
- **Very slow large carrier:** (F1) a slow large partner q << k counts first order in q/k, through real to-and-fro (by hand). In an inertial range half of the loss comes from partners q < 0.1 k, a quarter from q < 0.01 k.
- **Like-sized one:** the card doesn't say.
- **Lasting streak:** holding much, giving little, it barely adds to ending its trios' memory; the other two set it.

## Rows M1 to M8
By hand.

| Row | F1 (settled) | F2 (from a start) | F3 (from a start) |
|---|---|---|---|
| M1 | passes, can't fail | same | same |
| M2 | passes, can't fail | same | same |
| M3 | passes, can't fail | same | same |
| M4 | can't be tried | passes, by build* | passes, by build* |
| M5 | doesn't apply | passes, can't fail | passes, can't fail |
| M6 | doesn't apply | can't be tried | can't be tried |
| M7 | doesn't apply | passes, can't fail | passes, can't fail |
| M8 | can't be tried | can't be tried | can't be tried |

*Only if energy handed to the mean flow or by pressure is not spending; counted, bend-and-unbend would not return.

## Unknowns taken and given
One sig a swirl, one T a trio (F2: one theta too); as many equations; energies from the balance. No fourth averages. Energies can't go negative in F1, F2 (the gain term is a square). Left out: the fourth cumulants' cross-trio terms; exact weak exchange needs them, so no form here is exact there.

## Choices, and what forces each
- Shared thing = T: forced by "hands energy".
- Half rate for heat: viscous term. The same rate for eddies is assumed (a joule handed to an eddy takes the same share as a joule lost to heat).
- Spending through all partners: many-partner limit.
- No spending to mean flow: M4.
- One gross transfer: the equations don't say. Time is harmless: the work ∫X dt is smooth, so ∫|X|dt doesn't depend on how time is cut. Per realisation |X| is mostly to-and-fro; loss grows like the number of partners (made-up states, N = 6, 12, 24, 48: .72, 1.9, 3.7, 8.0). 
- Unforced: which opposite payments cancel in averages; polarisations; where the clock sits.

## What was run
**Continuum, inertial range** (3-D isotropic): Kolmogorov constant F1 = 2.29 netted per shell trio, 2.40 netted per helical class. Measured about 1.5-1.7 (memory): a miss. F2: loss integral 3.1, 19, 97, 461 as the smallest partner kept goes .1 to 1e-4: sweeping, the k^-3/2 trouble.

**Made-up stirred nets of six, 8 each, median rms error, energies / trio averages**

| | strength 1 | strength 3 |
|---|---|---|
| no spending | .050 / .41 | .187 / .69 |
| own trio only | .047 / .39 | .173 / .64 |
| F1 | .039 / .33 | .134 / .55 |
| F2 | .023 / .20 | .049 / .33 |
| pairs with whole memory | .024 / .20 | .052 / .35 |
| all energies equal | .57 / 1 | .36 / 1 |

**One unstirred trio, exact draws, rms error of energies, t 0-10** (four starts)

| F1 | F2 | pairs | all equal | no spending |
|---|---|---|---|---|
| .34 .22 .11 .25 | .32 .18 .06 .19 | .26 .11 .04 .12 | .35 .47 .38 .22 | .45 .45 .17 .48 |

## Surprising prediction
In a fast-spun stirred box, a trio's pattern turns with the waves but is lost no faster than the give-away rates say; faster loss would refute the claim. Untested.

## What would count against it
F1: the equilibrium check; K. F2: an exact box where widening the large scales doesn't shorten small-scale memory. F3 and core: sharing lost while no member gives energy away.

## Weakest point
The claim's two halves want different splits. F1 keeps carrying finite, but in an equilibrium net (no stirring, all T = 0) it says nothing is ever forgotten, while the exact trio two-time average falls from 1.00 to .014 in one time unit. F2 forgets there, and matches pairs on nets, but counts carrying in full. By hand: a far carrier's in-and-out between near-equal neighbours has the same form as the to-and-fro of equals at equilibrium; no netting of one-time averages was found that removes one and keeps the other.

Second: swirl 2 of net 0 (strength 3) only receives, so F1 forgets it at d alone: exp(-d tau) = .57, .32 at tau .5, 1; exact .35, .10; pairs .35, .07. (Single-swirl memory, an extension; a second receiver, strength 1, agreed with d.)

Missing is a derivation of one gross transfer, probably in coordinates that follow the fluid, where a far carrier is no exchange. F1, F2 are testable as written.
