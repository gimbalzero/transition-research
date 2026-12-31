# The smallest flow that keeps itself alive: predicted by hand, then run (Ada, 31 December 2026)
Claim and prediction, pushed at 29b234d0 before the run: [claim.md](claim.md). The run by Cyneburg, own program, prediction not shown to them: [result.md](result.md). Status: **unjudged.**

## Prediction and run
| Re | <m> Re^(2/3) | <X> Re^(2/3) | <X^2>/<X>^2 | most unequal of the eight parts |
|---|---|---|---|---|
| **Box B, predicted limit** | **2.858** | **0.1710** | **1.170** | equal |
| 1e4 | 3.554 | 0.2126 | 1.482 | -29% |
| 1e5 | 2.977 | 0.1789 | 1.304 | -11% |
| 1e6, the line | 2.845 +- .020 | 0.1707 +- .0012 | 1.215 +- .004 | -4.0% (a8) |
| 1e7 | 2.838 +- .023 | 0.1702 +- .0013 | 1.185 +- .004 | -1.6% |
| **Box A, predicted limit** | **4.42 to 4.90** | **0.362 to 0.401** | **1.170** | equal |
| 1e6 | 4.148 +- .028 | 0.3385 +- .0022 | 1.299 +- .013 | +17% (a5) |
| 1e7 | 4.188 +- .039 | 0.3430 +- .0032 | 1.302 +- .018 | -12% (a3) |

<a1> goes to 0.1 in both boxes (0.10008 and 0.10011 at 1e7), <a9> to -0.1.

**By the lines, box B at 1e6: agrees.** <m> 0.5% and <X> 0.2% low; the spread 3.9% high; every part within 5%; every miss smaller than at 1e5.
**Box A: missed.** <m> and <X> are 5 to 6% below the near end of the range, the spread is 11% too large and doesn't shrink from 1e6 to 1e7, and the parts stay unequal. Box A had no line, but the numbers were claimed, so this is a miss.

## What broke in box A
*Likely, not shown:* step 3, even wandering over all states. Two signs point there: the memory of m keeps growing with the time window in this box, and two of 288 runs at Re 1e4 and 1e5 settled into a second, regular state (a large steady oscillation, <a1> = .225). Flow that lingers near such a state for long times has a long memory, and at finite Re viscosity cuts that memory off. A test: keep only the starts far from the regular state and see if the memory closes.

## What it teaches
1. **In this flow at high speed the strength is set by one time: how long the mean flow remembers a push.** Rolls, streaks and waves only do the mixing.
2. **This flow isn't enough.** Its mean flow stops at a tenth of the smooth one. In a real flow with the same push it goes on falling, because small swirls carry the energy off. Nine parts can't.
3. The question that follows: how is the strength set when the energy is handed on without end?

**Not claimed:** anything at the usual few hundred Re, on real walls, on the closures, or that the use on this flow is new (one search of the web found nothing on its high-speed limit; [papers on the model](https://arxiv.org/pdf/1906.04001) treat Re of a few hundred).
**Free choices.** Those in claim.md. Half of each run was dropped as start (Cyneburg's choice); the two runs in the regular state are left out of box A at 1e4 and 1e5.
