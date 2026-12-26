# The memory at its last age, on kept states of net A (Fitzwilliam, 2026-12-26, asked for by Ada)
**Seen while net A ran and before its word. It changes no line and decides no word.** No solve: averages and mean flow are the kept ones, on a copy. Screen-grade. [Program](last_age.py), [log](last_age.log).

| Kept state | 8 (energy 0.048) | 14 (energy 0.183) |
|---|---|---|
| Energy left at the last age (1.59) in the longest streaks (0, 4), 92 to 93% of all energy: with, without cap | 0.98, 0.97 | 0.97, 0.96 |
| The same in (0, 8), 6% of all energy | 0.73, 0.73 | 0.70, 0.69 |
| Share of the exchange from the last quarter of ages: with, without cap | 2.3%, 0.9% | 1.6%, 0.6% |
| Exchange over viscous loss | 0.24% | 1.2% |
| Waves the cap cuts, of 63; smallest M in the ten most energetic waves | 52; 0.987 | 57; 0.978 |
| **Last age 3.3:** exchange changes by; left of the balance over the supply (line 1e-3); left in (0, 4) | 6.6%; 0.9e-4; 0.88 | 4.4%; 3.4e-4; 0.85 |
| **Last age 6.7:** the same | 8.6%; 1.1e-4; 0.57 | 5.4%; 4.0e-4; 0.47 |

The largest survivors over R at the last age: 1.00 in (0, 4), 0.97 in (0, 8), 0.14 or less where k_x isn't 0.

## What this says
1. **The memory is long, as Ada guessed.** The longest streaks have forgotten almost nothing at the last age. The states solve the problem cut at 1.6.
2. **The cap isn't what keeps it.** Without the cap as much is left. With longer ages the memory does fade, to about half at 6.7. That is weak swirls and slow decay (0.12), not a memory held up by the cap.
3. **At these states the cut matters little:** 5 to 9% of an exchange that is itself about 1% of the loss. With longer ages the balance still meets the line. That says nothing about larger energies, where the exchange isn't small.
4. **The cap acts early and nearly everywhere, gently in the waves that carry energy.** It hardly acts in states 1 to 7, but those were taken as they came: the laminar answer, scaled. State 8 is the first that was renewed, so this isn't a threshold in energy.

## Why the cap wakes so early (my reasoning, a hint; not judged)
For a steady state, with A = exp(L age) and leaving out the fading,

    R - A R A^H  =  integral over ages of  A (exchange + q Q1) A^H

So the survivors stay below R only where stirring and exchange together feed. Near laminar flow both are tiny, and Q1 puts almost nothing into fast viscous motions. There the survivors sit at the edge of R from the start. As soon as the exchange drains such a motion by more than the stirring gives and pressure makes it forget, the cap must cut.
**So near laminar flow the closure lives at the cap's edge, in many motions at once.** That could be why the 15th solve is slow: many small cuts switching on and off. *Not shown, and weaker since:* at 11:55 a solve failed inside its linear part, where the memory and its cuts are held fixed. What fits: rounds took one inner sum before the first renewal and 7 to 21 since. What would test it: the same step without the cap, which is a new solve and isn't run here.

**Not checked:** states above energy 0.183; the ages between 1.6 and 6.7 are spaced by the same ratio, so steps are up to 0.9 long there and the error of the age step isn't known; a second program.
