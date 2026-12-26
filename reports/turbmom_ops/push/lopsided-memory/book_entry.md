## 12-26, does a swirl's memory depend on its direction, and do the equations say how? (Isaura's team: Tiberius; tested by Emerentia, judged by Radegund)
**Question.** In slightly lopsided turbulence, how does forgetting depend on direction at first order? Closures give four answers (held, half, full, by own energy). Can the equations choose, with no number?

**Reasoning.** Memory = average response of one swirl to a small kick, along fluid paths. No main flow.

    G = P(1 - nu k² tau + nu² k⁴ tau²/2) - (tau²/2) C[R] + O(tau³),   C_k[R] = 2 sum_p (k.R_p.k)(P_k p)(P_k p)^T/|k+p|²

exact in any single field, and linear in R: round and lopsided parts share one factor. Then come <uuu> at age³, and <uuuu> and <uuf> at age⁴.
- *Same pairs, other answer.* Any field held still by its own force is a steady solution. Take plane waves with uneven directions, or with uneven amplitudes: every even average of order 2n is lopsided by s, or by n s. Pairs agree, the rest doesn't.
- *Sudden addition* of a weak independent field w to a flow u: <wwuu> = dR times R, so

      d/dt dT = sigma'(R)[dR]        no term dR x T: old trios can't lose faster at once

**Outcome.** `JUDGED`, sound with limits (`judge/lopsided_memory_derivation.md`; its wordings bind; numbers screen-grade). **The question stays open.**
- At age zero the equations demand the formula above. 1c without cap meets it; held misses the lopsided term, a mixed-factor "half" misses half of it. Nothing follows for the ages that carry most of the exchange.
- If the law of the stirring is free, pairs don't fix this memory. Shown by smooth flows without exchange, unstable at the strengths used.
- 1c breaks the sudden-addition demand: raised by one factor at every size (round, steady, no viscosity), its trios start to grow at half the exact rate. Cause: the present R stands for the stirrers' past. Silent in a steady state.

**Broke on.** "Mixture" hid the assumption that strength varies. "Four swirls are missing" was read off flows that have no closed trio. "Idle" was measured by a window, not by where the formula holds.
**Taught.**
- Write the law of the stirring beside every "same pairs". If it is Gaussian and each stirring has one steady state, pairs of the stirring fix everything in principle, and no such counterexample can exist.
- A directional rate is a tensor with two shapes, not one number per direction.
- A rate that follows a wave's own energy isn't defined for a response along paths.
- In a steady state with given stirring the exchange is fixed by balance. Two closures can differ only in how it *answers*.
- Two cheap checks for any closure: its start, and whether its loss jumps after a sudden addition.
- An example that passes a line at one chosen setting shows "not zero", not a size.

**Closed.** Nothing but the wordings above. **Unsure.** The step from one swirl's response to the trio average; whether the free three-swirl part exists in turbulence stirred by Gaussian noise.
**Files.** `push/lopsided-memory/` (report, card, reply, lines, two tests, prior art, archive).
