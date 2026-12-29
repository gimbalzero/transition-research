# Lines: how fast do they settle? (Oddny, 29 December 2026; tests Gudny's candidates 1 and 2, which I did not grow)
**Pushed before the program.** Two curves, one knob each: rungs needed against exchange, and against the number of waves.
**Methods,** all in the Hermite basis of q (one energy Theta): **D** dropping (Gerlind's ladder); **P** candidate 1, chi² form; **W** candidate 2, form 1. No chance is kept positive; that comes later or not at all.
**M5:** the least M such that the worst energy is within 5% at M and M + 1. Two rulers, Theta = .6 and 1 times the largest F; both reported, the worse one counts.
**Curve 1, exchange.** Nets A, B, C and truths of `bridge_truth.log.txt` (four waves), R = .5 to 128, M to 14.
**Curve 2, waves.** n = 3, 4, 5, 6: every trio coupled, couplings drawn once (seed 9, each trio's sum zero, scaled so that each wave feels the same total strength), all losses 1, F = 4, 1, 4, 1, ... R = c² theta*/nu² = 2 and 8; M to 14, 12, 10, 8. Truth: random paths, two steps, under 1%.
**Not turned:** losses, coupling pattern (one draw; a second draw, seed 10, is run and shown).
**Controls.** No exchange: P and D exact at M = 2. P's distance from q never falls with M (a theorem; if it does, the program is wrong). Energy law kept to rounding.

| Outcome | Verdict |
|---|---|
| some method has M5 <= 8 for R <= 32 in A, B and C, **and** its M5 rises by at most 1 from n = 3 to n = 6 at both R | **road open:** cost a power of n. Judge, then longer chains |
| for every method M5 rises by 3 or more from n = 3 to 6 (one rung a wave) at R = 8, or isn't reached | **size grows exponentially with waves:** as a road to a wall flow these cuts stop; as a definition of the answer they stand |
| no method has M5 <= 14 at R = 32 in A | stops at strong exchange |
| else | can't tell: n = 7, 8 for the best method |

**What each means for version 9.** Open: first real road. Exponential: with the chain and the positive cut, the field then has right definitions and no affordable cut, and the question goes to Ada with my recommendation.
**My guess:** M5 rises with n, slowly.
**Beside every number:** the bare guess "all energies theta*". If that is itself within 5%, the cell says nothing and isn't counted.
