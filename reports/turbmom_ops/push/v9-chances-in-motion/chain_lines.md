# Lines: how long must the chain for the mean be? (Oddny, 29 December 2026)
**Pushed before the program.** Background: [next_rank.md](next_rank.md), B. Not learning from runs: every number in the chain is an average over the fluid at rest.

**What is computed.** y(t) = average of one observable, from rest. y(end) = y(0) - w.G0^-1 phi, with phi the observable, w the first change of the rest state, G0 the backward law without the constant. The chain of K links keeps G0 only on span(phi, G phi, .. G^(K-1) phi) against span(w, wG, .. wG^(K-1)); this uses the first 2K time derivatives at the start and nothing else (Pade). Rungs up to 2K + 4, so nothing is cut in them.
**Net.** The trio of [lines.md](lines.md) (losses 5, 1, 1; c = 1), rest theta = 1, wave 2 stirred to F = 2, 4, 8, 16, 32 when alone. Observables: energy of wave 2 and of wave 3. F stands for E/theta. No limit is put on the wave (plain ladder, chances not kept positive: known, and accepted for this question).
**Reference.** Plain ladder about a larger Gaussian, two widths, two rungs, agreeing within .2%; else the row isn't counted.
**K1:** the least K from which the answer stays within 1% for K, K+1, K+2 and K+3. Same K1 (within 1) with 50 digits as with 30, else not counted.

| What | Line |
|---|---|
| control: c = 0 | exact at K = 1 for wave 2 |
| **closed** (about rest) | K1 grows at least as F^(1/4) from F = 4 to 32 (ratio 1.68 or more) for either observable, or no K1 up to K = 25 at F = 32 |
| **open** | ratio 1.25 or less for both: then the number of waves is the next test |
| between | can't tell; F up to 128 decides by the same lines |

**Why 1/4.** Water stands about 1e16 above rest. F^(1/4) means 1e4 meetings in a row, summed over all ways; a hundred is already far beyond what has been summed. The 1/4 is my line, nothing forces it.
**What closed would mean:** a chain reckoned from *rest* is no road for a real fluid. It wouldn't touch a chain reckoned from another start; but then something has to force that start.
**My guess, said beforehand:** closed.
**Free choices.** The trio, c = 1, the 1%, K up to 25, the two observables, the 1/4. Not changed after a number.
