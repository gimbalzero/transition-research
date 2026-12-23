# The rapid pressure law: what it can depend on (points 1 and 2)

**Status:** paper, 2026-12-23, for the coordinator before any form is derived. Not judged. No split data opened, ours or published. Numbers: `validation/turbmom_v2_rapid_law_state.py` / `.log` (linear theory and algebra only). Whether the coefficients change between rotation rates in a slow, balanced state is **untested** ([pilots](v2_hst_plan.md) ended before a reading).

## Answer
1. **The stress isn't enough, and neither is the stress plus one more tensor, nor plus two.** The exact rapid part needs a fourth-rank average over directions. Stress R, dimensionality D and stropholysis Q\* fix all of it *exactly and without any constant,* except **five numbers in plane flow** (nine in general). Those five are the closure.
2. **Theory doesn't supply them.** With R, D and Q\* all given, the rapid part can still lie anywhere in a range 0.7 to 1.4 S k wide per number. Setting the five to zero, the only choice free of constants I have found, beats a stress-only model at small strain and is no better at large.
3. **Coefficients that follow the state through the stress alone are therefore a fit, not a consequence.** Every published way of doing it brings constants set on linear theory or on shear data.
4. **My advice: go on for one more step only (section 4), else use the stop rule.** My odds that it ends in a law fixed by theory plus allowed data: 7%.

## 1. What theory and symmetry say
n is the direction of an eddy's wave vector, M_ijkl = < u_i u_j n_k n_l >. The rapid part is 2 B_mn (M_nimj + M_njmi), with B the mean gradient plus the Coriolis part. **Exact, for shear and rotation alike.**

| Known | What is left open in M (plane flow) | Source |
|---|---|---|
| R = M_ijkk | 11 of 15 | |
| + D = M_kkij: along which directions the eddies vary | 8 | Kassinos & Reynolds |
| + Q\*: their handedness | **5,** fully symmetric and without trace | decomposition known (Kassinos 1995; Miller et al. 2026); checked here to 2e-15 |

**How large the open part is.** Rms error of the three numbers, over S k; the isotropic value of the 12 part is 0.4:

| State from linear theory | LRR | SSG's linear part | R, D, five = 0 | R, D, Q\*, five = 0 |
|---|---|---|---|---|
| R = 0: S t 1 / 2 / 4 / 8 | 0.16 / 0.19 / 0.16 / 0.11 | 0.10 / 0.14 / 0.18 / 0.15 | 0.05 / 0.15 / 0.25 / 0.28 | **0.02 / 0.07 / 0.15 / 0.23** |
| R = -0.5: the same | 0.12 / 0.19 / 0.30 / 0.43 | 0.10 / 0.14 / 0.21 / 0.39 | 0.03 / 0.11 / 0.24 / 0.38 | **0.02 / 0.07 / 0.13 / 0.17** |
| R = -1: the same | 0.07 / 0.11 / 0.13 / 0.15 | 0.10 / 0.12 / 0.10 / 0.06 | 0.03 / 0.08 / 0.09 / 0.09 | the same as without Q\* |

- *Bound on leaving things out:* over all sets of eddies with the same tensors, the 12 part at R = 0 can lie from -0.33 to 0.79 with R given, -0.14 to 0.72 with D too, -0.14 to 0.62 with Q\* too (true value 0.23, a steady stand-in with b_12 = -0.11). Extreme sets of eddies, so this is what theory *allows,* not what is likely.
- **R = -1 is special after all:** starting from isotropy, D equals R there (within 1% up to S t 4 in the sums, noisier later). So no second tensor is needed, and yet the error stays near 0.09. At R = 0 the ratio of D to R changes sign and size with component and time, so D can't be written as a constant times R.
- *Not covered:* linear theory from isotropy only. A real slow state may lie closer to one form or another.

**What the extra quantities would obey.** D's linear equation is exact: the shear turns and stretches the wave vectors, energy production adds to it, frame rotation doesn't act. It asks for a further fourth-rank average with its own open part. **Its nonlinear part has no theory:** how fast D returns to isotropy, and to what, is one or two constants. The same goes for Q\*, which is also turned by frame rotation. In a slow, balanced state D is set by exactly that nonlinear part.

## 2. What is published

| Form | State it uses | Constants | Known result |
|---|---|---|---|
| LRR; SSG | R; SSG also P/ε and \|b\| | 1 or 2; 5 | table above; ledger 140 |
| Ristorcelli, Lumley & Abid 1995; Fu, Launder & Tselepidakis 1987 | R, higher powers | several | *second-hand;* any law in R alone gives one path for all plane flows, linear theory gives several (Fu & Huang 2009) |
| Girimaji 2000 | R, coefficients between a linear-theory limit and equilibrium | not seen | **abstract only;** it returns to the constant-coefficient model near equilibrium in strain-dominated flow |
| Mishra & Girimaji 2017 | R and the kind of mean flow (strain against rotation) | piecewise curves | abstract, and a review's quotation of one curve |
| Kassinos & Reynolds, structure-based | R, D, Q\* or a particle form | at least 4 | the particle form was our **P1: stopped,** fails at R = -1 and two more lines |
| **[Miller et al. 2026](https://arxiv.org/abs/2511.09769)** | R, D, Q\*, fitted by networks to linear theory | tens of thousands | the five numbers *are* a function of R, D, Q\* to below 0.5% **in linear theory from isotropy;** the linear form is about ten times better than LRR on their set, and ten to a hundred times worse than the networks. No nonlinear part, no real flow |

**What this means for "coefficients as functions of the state":**
- With the stress as the state, it is Girimaji's or Ristorcelli's idea with other constants, and would have to be called so.
- With R, D and Q\*, it is the structure-based model. Our own judged pages already say that writing it again is renaming.
- Miller et al. show that the information is there. They don't show a formula, and their function is known only on states that linear theory makes.

## 3. The proposed test on Brethouwer's runs: what I see wrong
Useful as a **code check.** As a blind test of a law, four problems:
1. **It isn't blind for me, and hardly needs our runs.** His rapid and slow parts are already published and digitised here. I have seen them at R = 0, and at the rotating rates only errors and ratios of the slow part. Our runs would add statistical errors and the dissipation tensor.
2. **It mostly tests linear theory.** S k/ε is 12 to 18 there, so the rapid part is close to what linear theory gives from isotropy, and anyone can compute that beforehand. A law built on linear theory passes by construction; a stress-only one fails by ledger 141. **It says little about slow states.**
3. **The runaway mode grows more than you allowed:** 40 times in velocity is about 1500 in energy by S t 8. The energy of all eddies grows 74 times, so the mode's *share* grows 20 times (12 at S t 6, 6 at S t 4). From a share well below 1% that is tolerable up to S t 6. It must be printed.
4. **A state law must hold there too: agreed,** so a failure would count. A pass would not.

## 4. The one step left, if you want it
**Is there a rule that fixes the five numbers without a constant?** The only candidate I can name: of all sets of eddies with the given R and D (and Q\*), take the least special one, that is, the one of largest entropy against isotropic eddies. It is a closure *assumption,* but it has no constant, can't give an impossible state, and can be refuted in an hour against linear theory. I haven't tried it, nor searched whether it is published.
- *Test, written first:* rms error against linear theory at the three rates, S t 1 to 8, below half that of the last column above in at least three quarters of the twelve states, and nowhere worse than SSG's linear part. If not: **stop.**
- *Even if it passes,* D needs an equation with a nonlinear part. Allowed data for it: only flows where D is measured without opening a pressure split. I know of none held here. **So the stop rule probably fires one step later.**

## 5. Seen, and not checked
- **Seen:** rapid and slow parts of HOM25 and of Brethouwer at R = 0 (Tests 1 and 2); per-rate errors and slow-part ratios of his rotating runs; the channel table in the audit; published stationary stresses at R = 0; P1's results.
- **Not read:** Girimaji 2000, Mishra & Girimaji 2017, Kassinos 1995 and 2001, Ristorcelli 1995 in the original. Miller et al.: the sections on data, M and its results.
