# What do the exact equations fix about the lost exchange at one instant? (Solvor, 29 December 2026)
**JUDGED UNSOUND as a set ([report](../../judge/v4_one_time_derivation.md), its wordings bind): the steps hold with limits, my conclusion for version 4 didn't follow. This page now says only what was upheld.**
**Not mine:** the main step is Notburga's statement A (`../other-foundations/page.md`); its exact form and the condition in step 2 are in Ludmilla's report on it (`../../judge/push_exact_laws_pairs_derivation.md`, section 1), which expects the core to be known. I asked before searching our own record.

**Setting.** A finite net of waves. An ensemble of flows with mean U and spread C (second averages about U), **C positive in every direction**. Exactly

    dU/dt = F(U) - div C,     dC/dt = L[U]C + C L[U]^T + Q,     Q linear in the three-way averages T about U.

## What holds
1. Any U, any such C and any symmetric T are met together by some ensemble: T is a sum of a_i v_i v_i v_i; add to a Gaussian independent skew parts along v_i, value s with chance a_i/s^3 and a small shift; their second averages, a_i/s, come out of the Gaussian.
2. So at one instant the attainable Q are exactly the symmetric, divergence-free Q that meet the condition of every quadratic form kept by that net's swirl-on-swirl term.
3. On five periodic nets of 26 to 56 waves, without the uniform flow, these are energy and helicity ([count](logs/invariants.log.txt), `programs/invariants.py`). **Other nets keep more:** the judge finds three on a net of 18 waves; with the uniform flow, 8 on the cube net.
4. The same holds among ensembles uniform along x. One flow averaged over a finite length isn't covered.
5. On those nets, identities that hold for all ensembles don't make Q a function of U and C at one instant. That U and C stand still at that instant doesn't change it, given the mean balance and those of the kept forms; such states needn't stay steady.

## Where it doesn't reach
- **C of low rank,** so not the model with M motions that we ran, nor the split "mean over x and waves". There more is fixed.
- The ensembles the forced, viscous flow really reaches: strength is bounded there, so T isn't arbitrary.
- Infinitely many waves; walls (the full equations keep helicity with no slip, by one judge's hand; a cut net doesn't).
- Laws of fourth degree and at two times. Steady three-way averages add nothing on nets without a cubic invariant (judged earlier; I had said the opposite).

## Withdrawn
- "Version 4 has nothing left to try that isn't a closure of Q", and that the missing claim must come from version 2 or 8. Passed over: following more than U and C, or the copies themselves; the states the flow reaches; exact limits; series that measure their own error; bounds in place of an equation. Whether any of them works isn't judged.
- "A shared varying mean leaves the claim less to carry": our one test of that frame did no better than the plain restricted model.
