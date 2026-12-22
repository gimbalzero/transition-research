# Screens S-ROUGH-A and S-ROUGH-B: can the rough-wall form be told from its rivals?

Written 2026-12-22 before any number was computed. Screen-grade, not evidence. Page: [rough_wall.md](../ideas/rough_wall.md).
S-ROUGH-A uses models only: no flow data is read, and no case is a benchmark row. Its result decides which measurement
S-ROUGH-B uses; S-ROUGH-B gets its own line, added to this page and committed before it runs.

## S-ROUGH-A: where do the forms differ, at the same roughness function?

The input is ΔU⁺ itself, so no transition law enters. Every algebraic form has its one free size set so that its
constant-stress layer loses exactly ΔU⁺ in the log intercept.

| Form | Length and wall condition |
|---|---|
| F0, this form | d → d + δ in the length and in the damping; U = 0 at y = 0 |
| R1, slip | smooth length; U = −ΔU⁺ u_τ at y = 0 |
| R2, added mixing length | l = Dκd τ̂^p + κδ′ τ̂^p, D the smooth damping |
| R3, damping only (after van Driest) | smooth d in the length; D = 1 − exp(−(d⁺ + a) τ̂^s / A). Reaches only a limited ΔU⁺ |
| R4, k-ω 2006 with Wilcox's rough-wall ω | k_s set so that its centre-line ΔU⁺ equals F0's; its own smooth solve subtracted |

Rotta's form is F0 with another δ⁺(k_s⁺) law, so at equal ΔU⁺ it is F0. It is not a rival here.

**Cases** (channel, both walls rough): (Re_τ, ΔU⁺) = (395, 2.5), (395, 5), (1000, 5), (1000, 8).

**Measures**, each smooth minus rough at the same Re_τ, in wall units: M1 centre line; M2 bulk; M3 mean over
0.2 ≤ y/h ≤ 0.3. And the rough profile itself: M4 U⁺ at y⁺ = 10, 20 and 40.

**Reading, fixed now.** 0.3 is SPEC's floor for ΔU⁺ from simulations.
- A measure *separates* F0 from a rival in a case if they differ by more than 0.3 there.
- A measure is *usable* for S-ROUGH-B if it separates F0 from at least two of R1 to R4 in at least two cases.
- If only M4 is usable, S-ROUGH-B needs profiles measured above the crests, at y⁺ where they separate.
- If none is usable, mean-flow data can't tell the forms apart. That is then the result, and the choice of F0 rests on
  derivation and simplicity alone.
- Numbers count only if two grids agree within 0.02.

**Expected.** M1 and M3 separate nothing but R1 at most; M2 separates little; M4 separates F0 from R1 and R3.

**Count in the register:** 20 (five forms, four cases).
