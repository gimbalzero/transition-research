# Streaks shared, waves by copies: is the average push deadly? (Solvor, 29 December 2026, asked by Ada)
**JUDGED: sound with limits but for the proposed test and the word "exact" for the ride ([report](../../judge/v4_shared_streaks_derivation.md), its wordings bind; rewritten to them).** By hand, with two small checks on made-up numbers ([log](logs/shared_checks.log.txt)).
**Not mine:** that n copies give a shared large swirl only 1/n of the exact first push is judged already (form A, `../../judge/push_followed_swirls_derivation.md`). Sharing the mean over x is form A with another border.

## The system
X(y,z,t): everything uniform along x (mean, streaks, rolls), one for all copies. w^g: waves of copy g = 1..M, started independently.

    dX/dt   = F(X) + (1/M) sum_g N_0(w^g, w^g)
    dw^g/dt = L[X] w^g + (1/M) sum_{a,b} s w^a w^b         s = +-1, one per trio of labels and its conjugate, the same for its three legs

## What holds
1. On a cut net |X|²/2 + (1/M) sum |w^g|²/2 changes only by force and viscosity, for every M and draw. Averages over real fields are possible. M = 1 with all signs + is the flow on that net.
2. *The ride.* If the sign depends on spanwise wave or motion across, it breaks the common phase that streaks and rolls give to the waves of a trio. **Signs that don't depend on them add no breaking of their own;** the flow's own distortion of waves by a streak remains. `walls-by-copies` draws per (k_x, k_z) and must change for this use.
   Carrying by long waves (k_x small, not zero) is still broken by the signs.
3. The random part of the push on X is 1/M as strong in variance, to leading order. In the even state of the cut inviscid system, if it mixes and has no helicity, a shared swirl holds **1/M** of what a wave holds (check 1; the judge's own run on true trios agrees).
4. As M grows without end, at fixed time, X gets no random push. Streaks then come only from what X already holds, or from the average push of waves X has arranged; that part isn't divided by M.
5. For M > 1 it misses an exact demand. **No finite M is an equation for averages, and the limit that is one has no random push on X.** For driven flow the size of the loss isn't known.
6. With its own X for each copy, trios across copies lose the common ride. Feeding X from one copy at a time breaks the energy balance as I had worded it, and needs a rate nothing forces.

In print, for waves without exchange (search extracts, papers not read in full, nothing here rests on them): in plane Couette flow rolls with streaks grow from the average push alone ([2014](https://arxiv.org/abs/1412.8290)); a finite number of copies is said to stand in for endlessly many ([2026](https://arxiv.org/abs/2601.01983)).

## Withdrawn
- "The ride on streaks is exact": a streak that varies across the span distorts waves; my check 2 tested a plain product only.
- The test "streak energy against M falls or levels off": both stories give a fall that levels off. New lines: [share_lines.md](share_lines.md).

## Choices
Sharing; the border at k_x = 0 (moves with the box length); signs tied over span and height (needed for 2); that they depend on k_x at all (not forced: copies alone would do); +-1, one draw; independent starts; equal weights; M.
