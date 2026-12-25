# Cards of Birgit and Dragan through the memory tests (2026-12-25, screen-grade, unjudged)

Cards: Birgit `e5ea2e9`, Dragan `6ee24be`. Tests and program as pushed in `8023430b`, before either card was opened, and unchanged. Script and log: `validation/turbmom_v2_memory_cards_1.py`, written from the equations on the cards.
**The tester has rival routes of their own** ([routes.md](routes.md), pushed in the same commit). So this page gives numbers and no verdict on an idea. Someone without a stake should repeat what will steer work.

Bold = outside the mark. C: memory held under shear, except where "changed" is written.

| Variant | Ko, 1.45 to 1.79 | -S, 0.52 to 0.62 | momentum C1, 0.44 to 0.76 | direction C2, 0.12 to 0.28 |
|---|---|---|---|---|
| Birgit A (drain), rms strain, 9/16 | **1.33** | **0.28** | 0.57 | **0.45** |
| A, rms, 0.503 | **1.43** | **0.25** | 0.65 | **0.52** |
| A, mean strain, 9/16 | **1.44** | **0.25** | 0.66 | **0.53** |
| A, mean strain, 0.503 | 1.55 | **0.22** | 0.76 | **0.61** |
| Birgit B, sigma, 9/16 | **1.10** | 0.63 (R_lambda 240) | **0.43** | **-0.14** |
| B, sigma, 0.503 | **1.02** | 0.65 (224) | 0.45 | **-0.17** |
| B, 2 sigma, 9/16 | 1.74 | **0.48** | 0.45 | **0.09** |
| B, 2 sigma, 0.503 | 1.61 | **0.51** | **0.42** | **0.05** |
| Dragan A1 as written | **1.40** | 0.56 | **0.39**, changed **0.40** | **-0.02**, changed **-0.04** |
| A1, mean modulus | **1.21** | 0.61 (263) | **0.41**, **0.41** | **-0.09**, **-0.10** |
| A1, doubling | **1.79** (1.793) | **0.47** | 0.47, 0.49 | **0.10**, **0.08** |
| A1, cut at k/2 | **1.03** | 0.65 (183) | 0.90, 0.81, not converged | -0.37, -0.32, not converged |
| A1, cut at 2k | **1.91** | **0.50** | **0.44** (0.435), 0.46 | 0.17, 0.15 |
| Dragan A2 | **1.31** | 0.58 | **0.39** | **-0.05** |
| Dragan B1, mean | 1.53 | 0.53 | **0.41** | **0.02** |
| B1, rms | 1.73 | **0.49** | 0.45 | **0.08** |

**No variant is inside all four marks.** Dragan's B1 (mean) holds both box marks and misses both in weak shear, with C2 near zero where the simulation has 0.20. Dragan's A1 cut at 2k is the reverse with its memory change: both shear marks hold, both box marks fail.
Where R_lambda is given, -S has no ruling: the stirring size ran into the edge of my box before 284 was reached. C in those rows was taken at that R_lambda too.

**Exact demands** (B forms of Birgit, all of Dragan's): viscosity alone, carrying, energy: hold. Rates out of step exchange less: holds, but that comes from the exponential memory, not from the cards. Streaks and "never negative" as a matrix: **no answer**, neither card gives one.
Birgit A isn't a triad time, so A1 to A6 weren't run for it. **Walls and free layers:** neither card gives a number. Birgit's says it has no wall law, Dragan's that size isn't defined across a layer.

## Found on the way
1. **Dragan A1: "no change of the rate in weak shear, by symmetry" doesn't follow from its own formula.** The mean flow's own term is second order, but the neighbours' R becomes lopsided at first order, and the rate reads it in one direction: d(mu²) = (u.G.u) ∫ p² E (2A/21 + 2B/105)/r dp.
   It was added ("changed") and moves C1 and C2 by 0.02 or less, except with the cut at k/2 (not converged). For B1 the statement stands: a rate without direction can't change at first order.
2. **Birgit A, weak shear:** the card's c = 0.71 and 0.82 use 4/15, the factor for the stress summed over all sizes. For one size in the k^(-5/3) range it is (7 - 11/3)/15 = 2/9, so 0.59 and 0.68, a sixth lower. My figures in the table also contain the build-up from zero until S t = 2.
3. **Birgit A, small end:** solved in closed form its spectrum stops at a finite size, k = 0.42 for 9/16 (in units of the smallest swirl), and has half the measured skewness or less.
4. **Both cards' B or A forms are the classical closure** with its one number derived instead of fitted. Within that one-number family Ko, -S and C2 can't all be right: 1.45 <= Ko <= 1.79 leaves C2 at 0.10 or below. Only moving the cut raises C2 here, and it takes Ko out.
   This is about these runs, exact motion in the correlation and memory held; it is no proof for other memories.

## A mistake of mine, before the numbers above
The first run gave Ko 0.76 for A1. My integral over sizes had one factor of the step too many. Found because 0.45 must give the bench's own 1.61; that check is now printed first. All values above are from the corrected run. Ko agrees with the cards' own values within 0.03.
