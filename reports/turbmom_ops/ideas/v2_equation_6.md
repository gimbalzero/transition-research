# Version 2, sixth form: swirls forget through pressure (2026-12-24, screen-grade, unjudged)

**This page is pushed before anything is computed from the form.** Results go below the line.

**In words.** *A fluid particle changes its velocity only through pressure and viscosity. So swirls lose the memory of each other at the rate at which the pressure they make together
changes the velocity of the fluid that carries them.* Being carried and being deformed drop out by themselves, without a definition of size.

**What broke (rule 6).** The [fifth form](v2_equation_5.md) took change of size as the only thing that makes a swirl forget. It failed in the box in both numbers.

## The change: only step 4 of the fifth form
The frame (random triads, conserving, never negative, one rate per swirl) stays. The fading rate becomes
 h_k = (1/2) sum over stirring waves p of ∫ds < C[A_s a]^H C[A_s a] >,  **C[a] v = grad Q(2 d_i a_j d_j v_i)**,
where Q solves Laplace's equation with zero normal gradient at the walls, and A_s = exp(-s(h + V)/2)-fading of the stirrer alone.

Where each piece comes from
- **2 d_i a_j d_j v_i:** the exact pressure source of two motions together (Poisson equation). No choice.
- **1/2:** each pair of swirls has one pressure, and its loss is shared between the two. Counted so, the mean square velocity change of a particle is exact at short time for Gaussian motion.
- **Memory of the stirrer alone:** as in Kaneda's theory, where the followed velocity itself doesn't fade inside its own pressure. A choice: his derivation, not an exact fact.
- **One rate instead of a full memory in time:** a choice, needed for the frame.

Without walls this gives h(k) = ∫dp k p J(p/k) E(p)/(h(p) + nu p^2), J as in [the particle-following box](v2_lra_box.md). It is known ground: the one-rate form of Kaneda's theory (his "MLRA") and the
later "LMFA" of Bos & Bertoglio are of this kind. **No novelty is claimed in the box.** What could be new is the same rate as an operator between walls, inside a frame that can't go negative.

## Demands, fixed now
1. Power law: Ko between 1.5 and 1.7.
2. Box, stirred at k = 0.006 (chosen now to land in the range): -S between 0.48 and 0.63 at R_lambda 240 to 300; balance within 1%; two grids within 2%.
3. By hand, between walls: uniform carrying gives no fading; streaks don't fade motion that doesn't vary along the flow; finite when the largest swirls grow; never negative.
4. Turning: whatever comes out is written down. The fifth form was asked for zero fading under turning about the wall-normal axis.

**Not blind.** Known beforehand: Ko 1.72 of the full-memory theory, and -S 0.48 for a mixed variant (full memory for the rates, one rate in the triad). Expected: near both bands, either side.

---
## Result

Judged with the seventh form: numbers right, stated cause not shown ([report](../judge/version2_equation_7_derivation.md)). Script and log: `validation/turbmom_v2_pressure_fading.py`. The pressure source, taken at random directions, gives the formula's fading rate within 0.1%, coefficient included.

| Demand | Result |
|---|---|
| 1. Ko 1.5 to 1.7 | **3.08: FAILS** |
| 2. -S 0.48 to 0.63 at R_lambda 240 to 300 | **0.320 at 476: FAILS**; balance and grids hold |
| 3, 4. Between walls | not worked out: the form is closed |

**The sixth form is refuted for box turbulence, by its author's own test.** Worse than the fifth form in both numbers.

**What failed** (corrected after the ruling): one rate per swirl *set to the late value of the pressure fading*. The first version of this page blamed one rate as such; that isn't shown. With h
multiplied by 0.14 to 0.17 one rate lands inside both bands (judge's diagnosis with a fitted factor, not a repair). The same pressure fading with its full memory in time is Kaneda's theory and gives Ko 1.72 and -S 0.61 ([box](v2_lra_box.md)). Pressure needs time
to act: at first the loss grows with the square of time. One constant rate, set to its late value, makes swirls forget much too early.
The [seventh form](v2_equation_7.md) keeps the whole curve: enough to mend this, not shown to be necessary.
