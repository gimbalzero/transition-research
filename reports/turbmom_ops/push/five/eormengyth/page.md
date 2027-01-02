# From pairs to the drag: what the drag can feel, and which gap it hangs on (Eormengyth, 2 January 2027)

**JUDGED (Cyneswith, 2 January 2027, [report](../../../judge/push_five_chain_to_the_drag_derivation.md)): SOUND WITH LIMITS for the algebra of section 2; UNSOUND as worded for the claim at the top, sections 3 and 4 and the two-motion case.** Withdrawn: the ranking of the gaps and "the streak's push is the weakest lead" (two yardsticks mixed; no size at a wall is known; the streak's push is mostly short through pairs' own swirls). "Within 4%" is contradicted by toy3.txt; "exact" for 1/(1-q) only if the streak isn't kicked; section 3 holds only for the finished stress; T0955 isn't answered. Stands: the weight lam, the worth of kicks and brakes, the factor a2, the sum of elasticities. Which gap the drag feels most isn't known.
On paper, unjudged, one hand. No wall flow solved. [EXACT] follows from the equations named; [ARGUED] counting or a physical step; [GUESS].

**Claim (could be wrong).** The known gaps are not four independent holes. They are pieces of one object, what pairs leave out of the exchange, and provided the mean shear's answer can be inverted stably (section 2), the drag leans hardest on the piece where partner swirls are of the wave's own size, at every height where stress is carried. The streak's push, mended alone, is the weakest lead.

## 1. The chain (half gap 1, u_tau 1, nu = 1/Re; y from a wall; S = U'; T = -<uv>)
    (1) G_k(w) = [-iw - L_k[S] - Sig_k(w)]^-1                     answer of wave k
    (2) C_k(w) = G_k Phi_k G_k^H ,  Phi_k = D^ + D^H              its fluctuations (no stirring)
    (3) Sig_k(a) = 4 sum A G_p(a) C_q(a) A ,  D_k(a) = 2 sum A C_p(a) C_q(a) A*      the pair assumption
    (4) T(y) = -2 Re sum_k phi_u [int C_k dw/2pi] phi_v*
    (5) nu S + T = 1 - y
    (6) U_b = int (1-y) S dy                                      the drag (low U_b = high drag)
(1),(2),(4),(5),(6) keep their form in the exact theory for the swirls' second moments (formally, with exact Sig, Phi). Only (3) is assumed.

## 2. The exact response
Let t(y) be any change of the stress at held mean shear (from any change of kicks, brakes or memory) and K(y,y') = dT(y)/dS(y') the swirls' own non-local answer to shear:

    (nu + K^T) lam = 1 - y ,      dU_b = - int lam t dy                                    [EXACT, first order]

lam is the worth of a stress error at height y; laminar, lam = (1-y)/nu (the FIK weight). For kicks Phi_x and brakes Sig_x added at wave k, frequency w: dC = G Sig_x C + C Sig_x^H G^H + G Phi_x G^H, plus the reaction of G, C through (1)-(3), and

    dU_b = sum_k int dw/2pi { tr[P_k Phi_x] + 2 Re tr[B_k Sig_x] } ,  P = G^H Th_C G ,  B = C Th_C G + G Th_G G

Th_C, Th_G solve the transposed linear problem of (1)-(3); their source is the lam-weighted stress, a "production by a mean shear lam". P is the worth of a kick, B of a brake, kernels in (y,y'). A change of memory is one particular (Sig_x, Phi_x). [EXACT for the closure]

**Smallest case by hand.** Two motions du = -mu u - S v + kick, dv = -mv v - K u + kick. Stress at held shear: dln T/dln S = 1/(1-q), q = SK/(mu mv). At held stress (what (5) does) the shear moves by -q (roll push K), q+(1-q)(a share) (each brake), -(1-q) (kicks). The large 1/(1-q) drops out [EXACT; earlier/check.txt]. Near self-keeping (q -> 1) the shear needed is mu mv / K: brakes and push count one for one, the kicks' size hardly at all.

**Far above the wall** (no viscosity, no size) homogeneity alone gives int K(y,y') dy'/(kappa y') = 2, hence **lam = 1/(2 kappa y) = S/2** as the far-field solution for any closure without a size, however non-local [EXACT; toy1.py]. **But it is the answer only if what the wall and the centre add to it dies away, and that is a property of K, not of scaling.** My second route (toy3.py: finite domain, made-up kernels) shows it: with half the kernel local, lam is within 4% of it between y+ = 100 and y = .1; with smooth kernels and no local part, lam can be huge and change sign (tiny stress errors then move U_b enormously). Pairs' K has not been looked at; it should be, first. Where lam = S/2 holds, a relative error e of the stress-at-given-shear costs

    dU_b+ = - (1/2 kappa) int e dln y          every doubling of height counts the same.

At the wall lam t ~ y^3; at the centre lam -> 0. In the buffer layer there is no scale-free form: one number, int lam t dy+, a symbol here. An error present far up changes kappa; one confined to the wall layer only the additive constant.

**A factor a2 on the whole exchange** (brakes and kicks): u -> u/a is exact, and with time units [EXACT; 6 digits on a made-up damped mixing length, toy1.py]

    dln U_b/dln a2 = (1+n)(1-w)/2  ->  (1+n)/2 - c_w/U_b+  at large Re,   c_w = int S+/(1+K+) dy+ (local K),  n = -dln U_b/dln nu
This answers T0955: an exchange error is cancelled by exactly the viscous share w = int lam nu S / int lam (1-y). No thinner layer is assumed; c_w converges and is an output of the closure's wall layer. Hence sum over all (P Phi + 2 Re B Sig) = (1+n)(1-w) U_b/2, a test for any adjoint program.
**Brakes and kicks apart:** factors al on Sig, be on D, stirring Q: dlnT/dln al + dlnT/dln be - dlnT/dln Q = -1, whole memory included [EXACT; one made-up trio, 7 digits, toy2.py]. Only the sum is fixed. NS needs al = be (no energy made); mending one side alone breaks that.

## 3. Changes that cannot move the drag (first order)
- Anything in the swirls' averages without an x-y part after the plane average: uu, vv, ww, vw, uw, anything isotropic, anything odd under z -> -z. [EXACT]
- A common constant carrying on all three legs (k = p+q). [EXACT] A random one cancels in the fluid and not in pairs (T0769).
- Stress moved between heights with int lam t = 0. [EXACT]
- Nothing else I can show. Kicks and brakes changed "in balance" leave C at once but change every memory.

## 4. Which gap
Fact used [EXACT, formal series]: Sig_exact - Sig_pairs and D_exact - D_pairs are all dressed-corner terms. Paths that add or cancel, the miss inside one trio, the crowd's kicks and brakes turned under a wave, and the push on a streak (-Sig_vu of that wave) are pieces of this one difference; its lowest term holds the first of each. **A separate mend for each would count some terms twice.** No symmetry of section 3 removes any of them. So rank them by the size ratio partner/wave:

| rank | piece | where it sits, its weight | what is shown | label |
|---|---|---|---|---|
| 1 | comparable sizes (paths; one trio) | every height, full lam; ky ~ 1 where stress is | pairs miss about .4 of the g^4 term, one trio or a dense net (judged, made-up nets). Size and sign at a wall: unknown | weight ARGUED, size open |
| 2 | memory lost to slow carrying | every height; carrying speed^2 grows like ln(h/y) | that pairs are wrong here: EXACT (T0769). If carrying V >> u_k: exchange ~ u/V, stress at given shear up, more drag, no pure log (N2, log-layer page) | effect ARGUED |
| 3 | wide waves over small swirls: kicks, brakes frozen | waves ky << 1 carry stress ~ ky each; exchange from separated sizes falls like R^(-4/3) | frozen kicks change push and brake in models (judged); size in pairs unknown | ARGUED |
| 4 | the roll's push, alone | the streak-roll cycle | one cut box, viscosity included: push .56, brakes .80 and .71 of true, so push/(brake x brake) = .99; roll held 1.02 to 1.05 (judged). Mending the push alone would spoil it | SHOWN there only |

Rank 1 above 2 is a GUESS at moderate speed: both are order one where V ~ u. At high speed 2 grows and 1 doesn't.
T0768 (pairs' wall layer independent of flow speed) is not ranked: a conditional scaling, not known to be a fault.

## 5. Weighing instead of guessing, and what it costs
The sizes can't be had on paper. They can be had **without solving a better closure**: solve pairs once, solve the adjoint once, then put each missing term, evaluated on the pair solution, into dU_b = int (P Phi_x + 2 Re B Sig_x). First order, with gaps of order one: it ranks, it does not correct, and it never goes into a result. Warning on file (T0765): in one small flow the first dropped term at first order moved the stress the wrong way and the series overshot, so even the ranking by first order may mislead.
Counts (N waves, d motions, M ages; 1e10 flop/s, one core; estimates unless said):

| | per turn grows as | coarse (N 14, d 8, M 50) | the smallest counted wall net (220, 64, 800) |
|---|---|---|---|
| pairs (by transforms; last column measured rates) | below N^2 d^4 M | seconds | 1 core hour a turn, 31 a solve, 23 GB (Wulfhild) |
| adjoint | 2 to 3 pair turns per step | seconds | about 100 core hours |
| carrying term (a ride put in by hand) | as pairs | seconds | about a turn |
| lowest loop | N^3 d^5 M^3 | about an hour a turn | about 1e25 flop a turn: impossible |
So loops can be weighed or solved only on coarse wall nets; whether a coarse net keeps the ranking is not known.

## 6. Assumptions in the chain
| assumption | tested? | how the drag leans |
|---|---|---|
| Navier-Stokes, smooth straight walls, no slip | given | all |
| steady, alike in x, z, mirrored in z; long enough box | not as assumptions | (5) and section 3 |
| pairs (3) | yes: wrong at g^4 and T0769; a steady state on one small net | through t, weight lam |
| which solution counts (laminar, flat families) | no | everything |
| the turbulent state is there and stable at this speed | marched once, Re_tau 60 | the linear response needs it |
| lam settles, and stays >= 0 | no; false for some made-up kernels (toy3.py, earlier/check.txt) | the whole weighting in height, and the sign of "more exchange, faster" |
| first order is a guide for order-one gaps | no | the ranking by P, B |
| integrals over age end | one case (last age doubled: no change) | small if so |
| no energy carried across the log layer | argued (Theobald) | not used here; lam needs homogeneity only |
| a log layer exists (no size) | fails for pairs if N2 holds | lam = S/2 then only approximate |

## Choices, and what would kill this
Choices: "drag" = U_b at held pressure (equivalent to friction at held speed); gaps split by size ratio (not forced: my reading); first order (all that can be had without a solve). Nothing fitted; no number from a flow enters an equation; the box figures in rank 4 are evidence only.
**Would kill it:** a pairs-plus-adjoint weighing where the comparable-size loop weighs less than another piece; a piece of Sig - Sig_pairs that is no dressed corner; a solved K whose lam does not settle to 1/(2 kappa y) (then the height weighting above is void, and the mean equation itself is nearly singular).
**What failed:** "equal weight per doubling for any closure" as first written: toy3.py made it conditional. Expected lines: expected.md.
**Not checked:** K, lam for pairs; the adjoint formulas of section 2 by a program (algebra only); P, B on any net; the R^(-4/3) and ky counts (Theobald's estimates); the loop's count by a program; convergence of the dressed series.
