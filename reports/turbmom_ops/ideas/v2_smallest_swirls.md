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
## Result

**Judged SOUND WITH LIMITS** ([report](../judge/version2_smallest_swirls_audit.md)). Script and log: `validation/turbmom_v2_smallest_swirls.py`; probe: `validation/turbmom_v2_smallest_swirls_probe.py`.

| Demand | Result |
|---|---|
| 1. Balance and grids | holds: 0.2% or better; two grids agree within 0.1% in S. The judge's own program gives the same number |
| 2. -S between 0.48 and 0.63 | **0.682 at R_lambda 263: FAILS** |
| 3. Stirring size | holds, but nearly empty: S can't depend on it once the sizes are far apart |

**What may be said (the judge's words):** "In steady box turbulence at R_lambda 263 the fifth form gives -S = 0.68. Simulations give 0.52 to 0.57 there. It fails its own pass mark,
by 20% or more against the source's table. With Ko = 2.03 against about 1.5 to 1.7 this is its second miss in the flow it was built from."
**The fifth form as written is refuted as a quantitatively right equation for box turbulence.**
Its main idea is **weakened, not refuted**: "In the one version tested, with viscosity shortening the memory in which size change is gathered, it fades the smallest swirls too slowly and
the middle range too fast." Walls: untouched by measurement; "a form that misses in box turbulence can't be the final equation; how it does between walls is unknown."

**Corrected after the ruling.** The first version compared with three fits and called the miss 8%. The source's own table 2 has 0.519 at R_lambda 257 and 0.569 at 268, better resolved.
The miss is **20 to 31%**. It shrinks to about 6% at 675, because the measured value grows and the form stays flat.

**What it points to**
- Multiplying h by one number between 0.25 and 4 never brings -S and Ko into their bands together (probe log). Stronger fading mends S and spoils Ko, weaker the reverse.
- The judge traced much of the miss in S to one ingredient: viscosity inside h's own memory. It makes h die as 1/k^2 among the smallest swirls. Without it -S is 0.596. That is a
  diagnosis made after the answer was known, not a repair, and Ko stays 2.03.
- Missing bursts can't be blamed: the classical closure of this type, with one fitted number, gives 0.51 and Ko 1.62 (judge's run).

**Mistakes on the way.** The first program had left k^2 out of the fading rate; its answer (0.11) was thrown away before the demands were compared, and a power law with a known answer
is now a check (0). The stirring size went from 0.005 to 0.008 because the first landed at R_lambda 370; a rough -S of 0.68 had been seen by then. The judge counts both as repairs.
