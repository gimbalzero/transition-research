# The strength when a wandering ladder drains it: claim and prediction (Vivienne, 31 December 2026)
**By hand, before any run, unjudged.** Map boxes 8, 9, 11, 28, 12. Constants: [numbers.py.txt](numbers.py.txt), output [numbers.txt](numbers.txt). What the runner is told: [task.md](task.md).

## The claim, in words
**Swirls lean and hand on energy only for as long as they remember. So the strength of turbulence is the push divided by the geometric mean of two memories: how long the mean flow's strain is remembered, and how long a trio across two sizes is.**
What could be wrong: that the memory which counts is the one swirls have *in their own company*, undisturbed by the mean flow and by the other sizes.
**Against the split "the push sets the strength, the drain sets the speed":** here a weaker drain must raise the strength *and* slow the mean flow.

## The smallest flow I can find that holds it
```mermaid
flowchart LR
  P["push f"] --> M["mean flow m"] -->|"strain, g"| A["rung 0<br/>N parts, wandering"] -->|"g"| B["rung 1<br/>half the size"] -->|"g"| C["rung 2"] -->|"g"| D["..."] --> V["viscosity"]
```
Every rung n has N parts x_i; k_n = 2^n. In a rung, trios p, q, r with x_p' += k_n A_p x_q x_r and A_p + A_q + A_r = 0, drawn at random: energy and volume kept.
Between neighbouring rungs the same kind of trios (two parts from one rung, one from the other, both ways), times g sqrt(c2) and k_(n+1). The mean flow:

    m'  = f - (g/N) x^T S x          x' = ... + g m S x   on rung 0        S symmetric, trace 0, tr S^2 = N/2

It holds what the ladder that stands still lacks (wandering, a stress that is a leaning) and what nine parts lack (energy handed on without end). Take away the trios in a rung and nothing wanders; the ladder, and nothing drains; S, and nothing feeds.

## By hand
E_n is the mean square of a part of rung n. One small number, g: a rung mixes g^-2 times faster than it gains or loses.
1. **Exact.** Rate of energy per part: f m comes in; the same crosses every rung that viscosity spares.
2. **Claimed** (each rung mixes evenly, fast against all exchange): at any moment a rung is near equal sharing at its own E_n. Everything else follows from steps 3 to 5, exact as g to 0 and N to infinity.
3. **Memory of a part.** With many random trios r' = -int_0^t r(s)^2 r(t-s) ds, time in 1/(k_n sqrt E_n). Known: Kraichnan's equation at equal energies. No constant in it.
4. **Leaning.** Straining an evenly mixed rung gives stress = g^2 m sqrt(E_0) I2, I2 = int r^2 dt = .87908. (Response = memory of the stress, exact at equal sharing.)
5. **Handing on.** A trio with two parts at E_a, one at E_b gives, averaged over the draw, E_a(E_a - E_b) times the time its three memories overlap; likewise the other kind. So

       Pi = g^2 c2 k_(n+1)^2 (Th_aab E_a + Th_abb E_b)(E_a - E_b)

   The drain is a *difference* of energies per part: swirls hand on because the smaller ones are poorer. Constant Pi without end gives E_n = E_0 2^(-2n/3) and Pi = g^2 c2 K E_0^(3/2), K = 4 (Ia + rho Ib)(1 - rho) = 1.33645, with rho = 2^(-2/3), Ia = int r(t)^2 r(2^(2/3) t) dt = .58368, Ib = int r(t) r(2^(2/3) t)^2 dt = .50676.
6. **Two balances, two unknowns:** f = g^2 m sqrt(E_0) I2 and f m = Pi. Hence

       E_0 = f / (g^2 sqrt(c2 K I2)),      m = sqrt(c2 K E_0 / I2)

   Viscosity is gone. Halving the drain (c2 = 1/2) must raise E_0 by sqrt 2 and lower m by 2^(1/4).

## Prediction (f = g^2)
Endless ladder: E_0 = .9226, m = 1.1843. **Tested on a ladder of six rungs**, viscosity g^2 v1 k_n^2 on the swirls, same formulas with that sink:
| limit g to 0, N to infinity | m | E_0 | E_1/E_0 | E_1 | E_2 | E_3 |
|---|---|---|---|---|---|---|
| **case 1:** c2 = 1, v1 = .0125 | **1.209** | **.886** | **.602** | .533 | .311 | .173 |
| **case 2:** c2 = 1/2, v1 = .00625 | **1.013** | **1.262** | **.607** | .766 | .454 | .261 |

Between the cases E_0 changes by **1.425**; "push alone sets the strength" says 1.00.

**Lines**, on m, E_0, E_1/E_0 of both cases, taken to g^2 = 0 and 1/N = 0 by straight lines through the runs (g^2 = .04, .02, .01; N = 48, 96):
*agrees:* all six within 5%, and misses at g^2 = .01 smaller than at .04. *Fails:* any off by more than 10% beyond its error. Between: smaller g^2 decides by the same lines.
Not proven: that the settled state is reached from any start, and that it is the only one.

**What each outcome means.** *Agrees:* the drain of a wandering ladder is understood while joints are weak; next is g = 1, the fluid's case, where a rung is disturbed by its neighbours as much as by itself, and few parts a rung, where the strength itself wanders. *Fails:* step 2 broke (3 to 5 are algebra once it holds), or my algebra.

## Known already, and what I didn't read
Large nets with random couplings and their memory equation: Kraichnan; many copies of a ladder: [Pierotti 1997](https://arxiv.org/abs/chao-dyn/9701015), [L'vov and others](https://arxiv.org/abs/chao-dyn/9903030). Weakly joined chaotic parts pass energy by a law for the energies alone: Dolgopyat and Liverani.
Seen in search results only, not read. Two searches found no such ladder under a mean flow; I don't call it new. Step 5 is the usual three-swirl balance; what is ours is that here it is a limit with a reason (g small), not a guess.

## Free choices (rule 11)
| Choice | What forces it |
|---|---|
| Even sharing in a rung | volume and energy kept, *if* it mixes: claimed |
| g small | nothing in a fluid. **The gap.** It is what makes the sum solvable |
| N large | nothing; removes the wandering of a rung's own energy |
| Random trios, both kinds alike | nothing; no kind singled out |
| Halving; neighbours only; k_(n+1) in the joint; tr S^2 = N/2; six rungs; v1 | nothing: the toy |
| Lines 5% and 10% | nothing |

**No number here says anything about a real flow.** What could carry over: strength = push / sqrt(two memories), and that the drain needs the smaller swirls to be poorer.

---
**Added after the push, before any result was seen; nothing above was changed.** Ada's objection, accepted: with N large and random trios Kraichnan's pair closure should be exact at any g, g = 1 included. So agreement here tests the algebra and "a rung mixes evenly", **not a fluid**:
a fluid's trios aren't random, and there pair closures miss. The step to g = 1 at large N, named above as next, is therefore dropped. Next is where partners meet again: [few parts a rung](../few-parts/claim.md).
