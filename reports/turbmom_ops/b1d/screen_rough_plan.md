# Screens S-ROUGH-A and S-ROUGH-B: can the rough-wall form be told from its rivals?

Written 2026-12-22 before any number was computed. Screen-grade, not evidence. Page: [rough_wall.md](../ideas/rough_wall.md).
S-ROUGH-A uses models only: no flow data is read, and no case is a benchmark row. Its result decides which measurement
S-ROUGH-B uses; S-ROUGH-B has its own line below, added and committed before it ran.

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

---

## S-ROUGH-B: the transition law on cubes (added after S-ROUGH-A, before any result of the source was opened)

S-ROUGH-A showed that the form can't be tested by friction, so this tests the **law** ΔU⁺(k_s⁺) (assumption A137: every surface follows sand).

**Flow.** Channel with cube posts on both walls, collocated layout, Re_τ about 180 (Abderrahaman-Elena, Fairhall & García-Mayoral 2019,
arXiv:1808.10825). Not benchmark rows. I know only the set-up, sent to me without results: k_s⁺ and Re_τ per case, k_s/k = 1.60 in all, zero plane at the
virtual origin of the mean profile, ΔU⁺ smooth minus rough at equal height from there, in the log part.

**k_s's source is not stated.** One ratio for all cases means a fit or one case set it. So C36, the largest, is dropped, and this tests the
**shape** of the law, not its level: each law gets one free factor f on k_s, fitted to the six cases by least squares. f is thrown away afterwards.

**Compared quantity.** Smooth minus rough from our solver at the case's Re_τ, mean over 0.2 ≤ y/h ≤ 0.3, against the source's ΔU⁺.

**Predictions as given, f = 1** ([script](../../../validation/turbmom_rough_laws.py), committed with this page):

| Case | k_s⁺ | **sand (ours)** | Rotta | Afzal, 11 | Afzal, 22 | Colebrook |
|---|---|---|---|---|---|---|
| C06 | 9.6 | **0.86** | 0.95 | 1.30 | 0.50 | 2.81 |
| C09 | 14.1 | **1.71** | 1.98 | 2.20 | 1.26 | 3.47 |
| C12 | 18.7 | **2.48** | 2.87 | 2.94 | 2.04 | 4.00 |
| C15 | 23.1 | **3.12** | 3.53 | 3.50 | 2.68 | 4.41 |
| C18 | 27.8 | **3.70** | 4.07 | 4.00 | 3.27 | 4.78 |
| C24 | 36.0 | **4.52** | 4.75 | 4.67 | 4.07 | 5.30 |

**Lines, the same for every law**
- A law **fails** if, at its best f, any of the six residuals exceeds 0.3, or if f lies outside 0.8 to 1.25.
- The screen **supports** the sand law only if sand passes and Colebrook fails.
- Sand fails: the law is not carried to the judge as it stands. No other law is taken up because it fits better.
- Anything else: undecided.

**Known beforehand, against reading too much into a pass**
- Cubes are steep roughness, and reviews say steep roughness behaves like sand. This is the favourable side; low-slope surfaces are not tested.
- Rotta and Afzal's forms are also fits to sand. This screen isn't expected to separate them from ours.
- Six points with one free factor: a smooth curve of about the right slope passes.

**Count:** 55, all without data so far: five laws on seven cube cases and two random-surface cases (45), and five variations of the sand law's inputs
on the latter two (10). The comparison itself adds no formula.
