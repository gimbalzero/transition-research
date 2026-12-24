# Version 2, fifth form: the smallest swirls, where viscosity ends them

Paper test, screen-grade, 2026-12-24. **This page is pushed before the program is written or run.** The result goes below the line, the demands stay as they are.

**Question.** In box turbulence without walls or shear, stirred at the large end, energy runs down through all sizes until viscosity ends it. Does the
[fifth form](v2_equation_5.md) hand energy to the smallest swirls at the right rate? The measured quantity is the lopsidedness of the velocity slope,
S = <(du/dx)^3> / <(du/dx)^2>^(3/2). In a steady state it follows from the energy spectrum alone: -S = (6 sqrt(30)/14) nu int k^4 E / (int k^2 E)^(3/2).

**Like with like.** All sizes are in: stirring, middle range, viscosity. No endless range, no first-order step. Nothing is put in but viscosity, stirring rate and stirring size.

**Demands, fixed now**
1. The program's balance: transfer sums to zero within 1% of the stirring; dissipation equals stirring within 1%; two grids agree within 2% in S.
2. At R_lambda between 240 and 300: **-S between 0.48 and 0.63.** Three fits in Ishihara et al. 2007 (JFM 592, 335; eqs 4.2 to 4.4) give 0.48, 0.55 and 0.59 at R_lambda 268;
   the top is the third with its stated +0.02 on the factor.
3. -S changes by less than 5% when the stirring size is moved by a factor of 2 at the same shape of stirring.

**Said beforehand**
- Not blind: the measured value is known to the author. What the form gives is not known.
- The measured value grows slowly with R_lambda (power 0.11). A form of this kind should level off, because it holds no bursts. If it does, that is a known gap and is reported as such.
- The form's Ko is 2.03 against a measured 1.5 to 1.7. That miss stands whatever comes out here.
- A pass supports the rate at which energy is handed down. It says nothing about momentum, shear, rotation or walls.
- A miss counts against the fifth form in the flow it was built from, after a judge's check.

---
## Result (after the run; not judged yet)

Script and log: `validation/turbmom_v2_smallest_swirls.py`.

| Demand | Result |
|---|---|
| 1. Balance and grids | holds: 0.2% or better; two grids agree within 0.1% in S |
| 2. -S between 0.48 and 0.63 | **0.682 at R_lambda 263: FAILS**, 8% above the top, 15% above the highest of the three fits |
| 3. Stirring size | holds: 0.683, 0.682, 0.682 at R_lambda 438, 263, 154 |

As said beforehand, -S doesn't grow with R_lambda, where the measured value does.

**Mistakes on the way.** The first program had left k^2 out of the fading rate; its answer (0.11) was thrown away. It was found because the spectrum looked wrong, before the
demands were compared, and a power law with a known answer is now a check (0). The stirring size was moved from 0.005 to 0.008 because the first landed at R_lambda 370, outside the
range asked for; by then a rough -S of 0.68 had been seen. Demand 3 shows that this choice doesn't matter.

**What it points to** (trial, not in the committed log, 40 sizes, one grid). With the whole fading law multiplied by a number:

| Factor | -S (asked 0.48 to 0.63) | Ko (measured 1.5 to 1.7) |
|---|---|---|
| 0.5 | 0.75 | 1.61 |
| 1 (the form) | 0.68 | 2.03 |
| 2 | 0.60 | 2.56 |

The two misses pull in opposite directions: in the middle of the range swirls forget each other too fast, at the viscous end too slowly. **No one strength mends both**, among those tried.
The factor is a probe, not a proposal: nothing is tuned.
