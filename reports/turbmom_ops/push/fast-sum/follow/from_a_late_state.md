# From a late real-time state to a steady one: three ways on paper (Fitzwilliam, 2026-12-26, for Emmeline)
**Nothing was run and no word of a run was read.** For your [direct_search.md](../../bench/direct_search.md) (1e085c8d). Assumed: Re_tau 150, net A, state still changing by 1 to 2% in 5 units. "Guess" marks what isn't timed.

## First, and free: read the drift
If the late change is one slow motion with rate r, what is left to go is (change per unit) / r. A change of 0.2 to 0.4% a unit means:

| Rate r | 1 | 0.1 | 0.016 (mean flow by viscosity alone, (pi/2)²/150) |
|---|---|---|---|
| Still to go | 0.2 to 0.4% | 2 to 4% | 12 to 25% |

So a quiet run needn't be near its end. Three states at equal distance in time give r: with d1, d2 the two changes, p = <d1, d2>/<d1, d1>. **p under 1:** first guess R3 + d2 p/(1 - p), same for the mean flow. **p near or over 1:** no end in sight, and no near start either. If d2 isn't parallel to d1, there is more than one slow motion and this isn't to be used. The guess can have negative averages: look before use.

## The three ways
| | Cost at Re_tau 150 | Can show | Can't show |
|---|---|---|---|
| **(a) Newton on the real-time map over a time T,** memory in the state | step 0.02, window 3: about 37 s a step (from your timings, carried on), so 31 min a direction for T = 1. 10 to 20 directions (guess): **5 to 10 h a Newton step.** Each direction holds a whole history, about 0.5 GB | a rest state of the very program that ran; also **growth rates in the directions it met** | steady for longer memory than the window; it is too dear here |
| **(b) Rounds** (memory held) started there | evaluation 7 s, a round 4 to 8 min on net A; 3 to 25 rounds: **12 min to 3 h** | a steady state of E1 to E3, if they settle | anything if they don't. **A near start doesn't help if the rounds themselves run away:** whether the error shrinks a round is a property of the state, not of the distance |
| **(c) Running on** | 31 min a unit. Error ten times smaller: 2.3/r units, so at r = 0.1 **about 12 h**, at 0.016 over 70 h | that this state attracts, from this start | an unstable steady state; anything before the slow motion is over |

## What I would do: (d), Newton with the memory's answer in it
My rounds leave out how the memory changes with the averages. On the small flow failed rounds jumped or ran out, and one joint solve with the memory held cured none ([joint.md](joint.md)). So put it in: the derivative is the difference of the **whole** residual, memory computed anew, at (R + e d, U + e times the mean flow's answer to d).
- **Cost:** one evaluation a direction, 7 to 16 s. My guide (`solve_waves`, loss held, no time step) needed 6 to 15 directions at state 15 of net A with the memory held; with the memory's answer perhaps 10 to 30 (guess): **2 to 8 min a Newton step.**
- **Your residual** (x less one implicit step) has the same zeros. As a guide it is weak where dt is short: slow motions then hardly count. With F held and dt long, a round removes only 1 to 7% of the error (counted in a round field), so GMRES would need many directions. I'd guide with the loss held and the gain left out, dt infinite.
- **Step e:** F is quadratic; a step of 1e-3 left 25% on a nearly singular system, 1e-6 was as good as two-sided (small flow). With the memory in, e must also stay clear of kinks. At a stirred state at Re_tau 20 the balance answered in proportion from 1e-2 to 1e-6; near laminar flow at 150 the cap cuts in 57 of 63 waves, and I don't know.
- **It finds unstable states too,** so "converged" says nothing about lasting. Your march from both sides stays needed.

## Two warnings for the lines
1. **Two different sets of ages.** The run has even steps of 0.02, the steady equation ages by ratio 1.15. Barnaby found 1.6% error by ratio and 0.7 to 3.3% for even steps, on another small flow. That is as large as the drift. So a steady state 2% from the run's state may be the same one. Solve once with half the age step before calling two states different, or the same.
2. **Your 20% line** compares the exchange with a constant past against the run's own. The drift alone changes the past by about 1% over a window of 3, so I'd expect a few per cent. Between 5% and 20% I'd first ask why.

**Order I'd take:** drift (free), the one evaluation from the run's state and from the guess, (d) from the better one, (b) only as a cross-check, (c) meanwhile on its own machine. **Not checked:** all of (d); no direction count at a turbulent state exists.
