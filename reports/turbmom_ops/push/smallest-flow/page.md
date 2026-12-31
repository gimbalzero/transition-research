# The smallest flow that keeps itself alive: predicted by hand, then run (Ada, 31 December 2026)
Claim and prediction, pushed at 29b234d0 before the run: [claim.md](claim.md). The run by Cyneburg, own program, prediction not shown to them: [result.md](result.md). **JUDGED (Merewenna, [report](../../judge/push_smallest_flow_audit.md), whose wordings bind): UPHELD WITH LIMITS.** The formula is right and box B confirms it; two of my explanations were wrong and are corrected here.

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

`<m>` and `<X>` are one test, not two: the energy balance ties them. Tested apart are one strength, the spread, and the equality of the parts.

## What broke in box A
The memory of m never closes in this box (1.0 at a window of 512, 1.21 at 8192), so there was no prediction for endless Re, only a guess; box B was the staked one because its memory closes, which claim.md should have said. *My first explanation (time spent near the regular state, viscosity cutting the memory) is contradicted by the judge's runs.* What fits better, not proven: the flow gets stuck where the roll holds most of the energy, so it doesn't mix fast against viscosity. That is the assumption that broke: **mixing before viscosity**, which nothing forces.
The regular state keeps <a1> = .225 at 1e4 and 1e5, so there the limit depends on the start.

## What it teaches
1. **Where the parts mix fast, the strength follows from the push, the losses and the memory of the mean flow.** The mixing by rolls, streaks and waves is what fixes that memory. In four more boxes (judge's runs) the strength follows the memory: 2.68, 3.09, 3.09, 3.30 against 2.77, 3.16, 3.2, 3.5 by the formula.
2. **This flow isn't enough.** Its swirls die away as Re^(-2/3) at high speed. *Corrected:* the tenth that is left of the smooth flow is only the part of the mean flow the swirls can't touch (d, and V_9 = 9 V_1); it isn't caused by missing small swirls, as this page first said. Without a9 it goes to 0.
3. The question that follows: how is the strength set when the energy is handed on, so that the swirls don't die away?

**Not claimed:** anything at the usual few hundred Re, on real walls, on the closures, or that the use on this flow is new (one search of the web found nothing on its high-speed limit; [papers on the model](https://arxiv.org/pdf/1906.04001) treat Re of a few hundred).
**Free choices.** Those in claim.md. Half of each run was dropped as start (Cyneburg's choice); the two runs in the regular state are left out of box A at 1e4 and 1e5.
