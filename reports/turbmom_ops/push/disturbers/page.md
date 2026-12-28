# How long a disturbance remembers, and which demands go together (Irmtrud, 28 December 2026)
Read at c3aaf3c1. **JUDGED (Adelswind, [report](../../judge/push_disturbers_derivation.md), whose wordings bind): (1) sound with limits; the ladder (2) sound only where no energy is exchanged; L, G1, G, H are hints. Unsound as worded: "any three of four" (two triples are shown), G1's proof beyond one trio, G1's accuracy row (run with rho = 0).**
**Before the ruling: one hand, screen-grade, made-up nets.** No scored flow, no measured number, nothing fitted.

## In five lines
1. **The ratio isn't one number, and no finite count of exact Gaussian averages can give it.** Exact cases: 1.556 (equal strangers), without limit (disturbers that forget fast), irrelevant or 2 (slaved swirl, by form).
2. What can replace it: **follow more rungs and close higher up.** There the ratio is forced to 1 *if the rungs' strengths grow evenly*. With losses, two exact bounds close in with no assumption. On small nets growth isn't even.
3. The inequality has an exact source: int b^H T **is** the order gained. In a steady flow it grows for ever, at the rate -tr L.
4. **Form B, marched, empties a swirl that the exact flow keeps** (1 start of 48). So B doesn't keep R possible.
5. I get any three of: possible R, exact first slope, fed slaved swirl, energy per trio. I have no form with all four, and no proof that none exists.

## 1. What is exact
Notation as in `trio-memory`: T = int K b, b = V^H R^-1 on each leg, R3 = product of the legs' R, L3 = L on each leg.

**The order gained.** Let rho be the true density, g the Gaussian with its R, D = int rho ln(rho/g) >= 0. Without noise,

    d/dt (true disorder) = tr L,   d/dt (½ ln det R) = tr L + Re b^H T   =>   D(t) = int_0^t Re b^H T      (1)

White noise turns "=" into "<=". In a noiseless steady state b^H T = -tr L > 0 for ever. So D has no end, though averages settle. A closure with finite order must therefore *lose* order at exactly -tr L. That is the pair balance summed: it fixes a sum, not the ratio.

**The ladder.** For equal energies the projected motion is a chain: rung m holds m swirls, f_m > 0 is the exact strength of the step up, l_m the outside loss:

    Theta_m = 1/( l_m + f_m Theta_{m+1} ),   m = 3, 4, ...        r = Theta_3/Theta_4                       (2)

- *No finite number of rungs fixes r without loss:* given f_3 ... f_M, the free Theta_{M+1} may be anything in (0, infinity), and so may Theta_3. Stationarity, energy and symmetry enter only through the f's.
- *With loss* 0 <= Theta_{M+1} <= 1/l_{M+1} gives **exact bounds from both sides** (`bounds.py`, f_m = m, l_m = lm). At l = .3: .61 to 1.24 of the answer with rung 4, .997 to 1.001 with rung 10. At l = .03 rung 20 still leaves .74 to 1.30.

**Where r is known**

| case | r |
|---|---|
| only outside losses | (four swirls' losses)/(three swirls') |
| equal strangers without loss, trio memory C³ | **1.556**; r = 1 makes the area 20% too small |
| disturbers forget much faster than the trio | grows without limit |
| slaved swirl, balanced form (B) | drops out, since f = 0 |
| slaved swirl, form with a sign (G1 below) | **2** |

"Four strangers' memory C⁴ against C³" gives 1.152, not 1.556: what the projected law calls the disturbance's memory isn't four swirls multiplied. So r depends on the four swirls' own losses, how fast the disturbers forget, and the strengths above.

## 2. Forms
### L. Close higher up
**Sentence:** *high up no rung is special: strengths grow evenly from rung to rung.*

    (2) for m = 3 ... M,   Theta_{M+1} = Theta_M,   then M raised until Theta_3 stands still                 (3)

- *Why 1 is forced:* if f_m grows like a power p, the smooth solution without loss has Theta_m/Theta_{m+1} = 1 + p/(2m) + ... -> 1. For f_m = m it is a Gamma function: r = 3 pi/8 = 1.178 at rung 3.
- *Any other fixed ratio never converges* (`ladder.py`): r = 4/3 stays 13 to 15% off for ever; r = 1 is off by 8, 4, 2.5, .4% at M = 1, 4, 8, 64 rungs. Strangers: 20, 13, 9, 4, 2% at 1, 2, 3, 10, 24. Errors change sign from rung to rung.
- Dropping rungs instead gives zero or infinity in turn.
- *Many trios:* each rung is the last one hit by swirl on swirl, less its lower part; f_m is a matrix. Unequal energies: f_m has no sign, and the bounds are lost.
- **Against it** (`six.py`, three nets of six, equal energies): strengths over the first run 1, .8, 2.7, 6.8, 10 and 1, 3.3, 4.2, 6.6, 12. Not even. The draws' memory hasn't ended at age 30, so nothing can be scored. (These nets keep a second quadratic quantity.)

### G1. Order followed, one partner variable
Write z = R3^-1/2 T, beta = R3^1/2 b, g_k = the exchange's growth rate of swirl k's amplitude, om_t = sum of g over the legs. Equations for one trio, without stirring; beta_i = A_i sqrt(E1E2E3)/E_i:

    z' = beta - sqrt(M0) y,    y' = sqrt(M0) z - rho y,    M0 = f + 2 om(beta) = 4 sum beta_i² - 2 beta²     (4)

- **Proof.** int b^H T = ½z² + ½y² + int rho y² >= 0 (rho >= 0) for any L, feeding and unequal losses included, in changing flow.
- **M0 >= 0 for one trio follows from energy keeping:** sum A_i = 0 puts one beta_i against the other two, so beta² <= 2 sum beta_i². For four trios, 400 random nets: beta.M0.beta > 0 in all; the matrix M0 isn't positive in 58, f in 142 (`budget.py`).
- T is exact through its third derivative. A later birth's memory starts with slope L3 + om, not L3.
- **Slaved swirl: half** (rho as in r = 1). It needs r = 2.

**G.** Take rho = 2 om: the disturber is the trio with itself, and both copies are thinned as their legs grow. Slaved swirl: exact (`slave.py`: 1.0007). The proof then needs 2 om >= 0, and **it fails at the start where B fails**.

### H. Each leg its own
**Sentence:** *a swirl is driven by its push, and the push is a linear random motion of its own.*

    R_k' = L R_k + R_k L^H + W_k + W_k^H,   W_k' = W_k L^H + N_k + A_k R_k + B_k W_k,
    N_k' = B_k N_k + N_k B_k^H + A_k W_k^H + W_k A_k^H + q_k,    q_k >= 0                                     (5)

N_k = <n n^H>, A_k = what partners lose to k, B_k = L on the partners less forgetting by strangers; Gaussian at start.
- The joint average of u_k and its push has a real system behind it: **R possible by proof**. u' = L u + n is never closed: **slaved swirl exact** for lasting pushers. First slope exact when B_k is followed trio by trio.
- **Price: energy.** Each leg gets its own T, so sum V T = 0 fails once forgetting starts. One shared T with a forgetting rate mu >= 0 mends one trio. Exact T''' needs mu ~ f t/2 there, and f < 0 occurs (6.6% of my random trios). So *a shared leg system and the exact third derivative exclude each other* there.

### E. Least told at rung four (broke)
Density exp(-quartic) with u, n and their squares followed. On paper (1) holds as an equality and the slaved swirl is contained. **From a Gaussian start it has no density:** the quartic starts as ½t² n.grad(b.X), which has no sign. The program breaks down at t = .24 to .32 (`told_start.log`; `told.log` broke off). PARKED: missing is a family that can always be normalised.

## 3. The demands

| | L | G1 | G | H | B |
|---|---|---|---|---|---|
| Energy per trio | yes | yes | yes | **no** | yes |
| R possible | open | **proof** | no | proof | **no** |
| First slope | exact | T yes, later births no | as G1 | exact | exact |
| Slaved swirl | as B, if f stays balanced | half | exact | exact | exact |
| Uniform ride | exact | exact | exact | exact | exact |
| Second order with L and feeding | exact | exact | exact | trio by trio only | exact |
| Steady memory, end | bounds, with loss | not shown | not shown | not shown | can be none |

**B marched** (`marchB.py`, averages taken at birth, as the exact law says): A = (-.251, 1, -.749), E = (.178, 2.753, .070), losses (.347, .001, .231). The second energy reaches zero at t = 2.55, 2.575, 2.588, 2.594 for steps .05 to .00625. Draws: smallest energy .068. *Root-mean-square miss in E(t) over the change exchange makes, median of 24 starts, without / with loss:* B .35 / .15, G .64 / .56, G1 .66 / .61. **B is far nearer; the proof is paid for in accuracy.**

**Marching.** G1, G: one y beside each T, no ages stored. H: three matrices a leg. B: all pairs of ages. L: one amplitude a rung; its form in changing flow isn't written. Cost not counted.

## 4. Choices

| choice | forced by |
|---|---|
| last rung M | numerical limit, *if* strengths grow evenly |
| r = 1 at the last rung | even growth; else **gap** |
| which direction a rung follows, unequal energies | **gap** |
| splitting M0 as root times root | the sign wanted for the proof: **gap** |
| rho in G1 | **gap** (the ratio again) |
| 2 om in G | slaved limit only: **gap** |
| q_k, forgetting in B_k | **gap** |

None is ready as a final equation.

## 5. Tests for somebody else
1. **L:** 10 to 28 real waves, equal energies, strengths of rungs 3 to 7. *Kills:* uneven growth, or Theta_3 not settling. Do this first.
2. **B:** the start above, by another program. *Clears it:* no zero.
3. **G1:** settled nets. *Kills:* worse than pairs with their own memory; likely, given the misses.
4. **H:** energy drift against total exchange; over a few percent kills.

**Disagreement.** The ratio is an answer, not an ingredient: don't look for one.

## 6. Not checked; sources
Not checked: real waves, walls, shear, stirring in G1/G; H in any program; M0 > 0 for many trios by proof; bounds for unequal energies; novelty. Nothing refused, no closed file opened, repository untouched.
**Seen as search summaries only:** higher rungs in glass theory, where closing later converges in schematic models ([1510.07636](https://arxiv.org/abs/1510.07636), [2006.04476](https://arxiv.org/abs/2006.04476)); strengths continued up a chain ([1812.08657](https://arxiv.org/abs/1812.08657), [2312.02656](https://arxiv.org/abs/2312.02656)). **From memory:** Robertson; Levermore and Junk on least-told densities; two-sided bounds of continued fractions (Stieltjes). A search for entropy production with Robertson's projector gave no source for (1).

---
## Lab book entry
### The disturbance's memory, and order as a budget (Irmtrud, 28 December 2026)
**Question.** What fixes how long the four swirls that disturb a trio remember? Can possible R, exact first slope and a fed slaved swirl be had together?
**Reasoning.** Theta_m = 1/(l_m + f_m Theta_{m+1}). Finite rungs leave the end free; loss gives two bounds; evenly growing strengths send the ratio to 1 high up. Possible R is a budget: D = int b^H T.
**Outcome.** The ratio is 1.556, 2, unbounded or irrelevant in four exact cases. Close higher up (L). G1 has the proof but half the slaved energy; G has the slaved swirl but no proof; H has both but loses energy per trio. B marched empties a swirl.
**Label.** HINT, one hand, unjudged.
**What broke.** "As long as the trio" as a law at rung three. "B probably keeps R possible." The least-told density at rung four, at once.
**What it taught.** (1) The ratio is an output. (2) A slaved swirl belongs to a leg, energy to the trio; that is where the demands pull apart. (3) Energy keeping gives a weaker sign than positive type, and it is true for one trio.
