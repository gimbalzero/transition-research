# The rapid pressure law: what it can depend on (points 1 and 2)

**Status: a paper study, not the start of version 2** ([fourth decision](version2_direction.md), judged). 2026-12-23. No split data opened, ours or published. Numbers: `validation/turbmom_v2_rapid_law_state.py`, `turbmom_v2_rapid_law_form1.py`, each with its log (linear theory and algebra only).
- **Ledger 141:** the stress alone doesn't fix the rapid part, so **any form needs a declared closure assumption.**
- **Untested in slow shear,** where T-ID's slow runs fit without trouble. **No broken assumption of a version is named.**
- **Limits:** at most three forms, until 27 December, 12:00 UTC. *Every form tried is counted; so far: one, form 1, passed its test against linear theory.* No form is chosen because rotating data prefer it.

## Answer
1. **The stress isn't enough, and neither is the stress plus one more tensor, nor plus two.** The exact rapid part needs a fourth-rank average over directions. Stress R, dimensionality D and stropholysis Q\* fix all of it *exactly and without any constant,* except **five numbers in plane flow** (nine in general). Those five are the closure.
2. **Theory doesn't supply them.** With R, D and Q\* all given, the rapid part can still lie anywhere in a range 0.7 to 1.4 S k wide per number. Setting the five to zero beats a stress-only model at small strain and is no better at large. **One closure assumption without a constant does far better in linear theory: form 1, section 4.**
3. **Coefficients that follow the state through the stress alone are therefore a fit, not a consequence.** Every published way of doing it brings constants set on linear theory or on shear data.
4. **It isn't a law yet.** It turns R and D into the rapid part, and D is not known in any steady flow without one more balance, with at least one constant (section 4, last part). My odds that this ends in a law fixed by theory plus allowed data, before the stresses at R = 0 are asked: 20% (7% before form 1).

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

## 3. Brethouwer's runs
Withdrawn as a blind test; code check only. For that check: at R = -0.5 the uniform mode's *share* of the energy grows 6 times by S t 4 and 12 times by S t 6 (without viscosity, from an isotropic start). *All waves uniform along the stream together:* their share grows 2.5 times by S t 4, 4 times by S t 6, 6 times by S t 8 (at R = 0: 1.7, 2.1, 2.6; at R = -1: 2.2, 3.1, 4.1). The start share in a box is about half the wave-number step along the stream times the mean of 1/k: a few per cent for eddies ten to twenty times smaller than the box. **That growth is physics:** open space has it too. The box adds two things: the uniform mode itself, which has no counterpart of finite size, and poor sampling, since few such waves fit in.

## 4. Form 1 of 3: the least special set of eddies
**Assumption (a closure, declared):** of all sets of eddies with the given R, D and Q\*, the real one has the largest entropy relative to isotropic eddies. *An eddy* is a direction of the wave vector and a direction of the velocity at right angles to it, weighted by energy. No constant. It gives only possible states.
- *Fork, settled before the run:* entropy of this distribution, not of the spectrum tensor as a random Gaussian field (its logarithm). The other choice would be another form.
- **Name:** for the direction alone this is the published **Bingham closure** (Chaubal & Leal; liquid crystals and fibres). One search found no use of it for eddies with their velocity or for the rapid pressure. So: a *Bingham-type closure,* not a new principle.

**Criterion, committed in 6a563a7a and unchanged:** rms error against linear theory below half that of "five = 0" (R, D, Q\*) in at least three quarters of the twelve states S t 1, 2, 4, 8 at R = 0, -0.5, -1, and nowhere worse than SSG's linear part. If not: stop.
**Added before the run:** the same criterion for plane strain and an axisymmetric contraction, at times 1, 2, 4 (six states; needs five and none). *Both have to pass.*

**The known forms by the same criterion (run first):**

| | Below half of "five = 0": shear, of 12 / strain, of 6 | Worse than SSG: shear / strain | |
|---|---|---|---|
| LRR | 1 / 0 | 8 / 1 | fail |
| SSG's linear part | 0 / 0 | - | fail |
| "five = 0" | - | 2 / 0 (S t 8 at R = 0 and -1) | fail |

So a pass would mean better than all three, at large strain too.

**Result: PASS, both groups.** Committed before the run: 0fd41089; result: 8be6bb97.

| Rms error over S k, S t 1 / 2 / 4 / 8 | SSG's linear part | five = 0 | **Form 1 (R, D, Q\*)** | R and D only *(information)* |
|---|---|---|---|---|
| R = 0 | 0.10 / 0.14 / 0.18 / 0.15 | 0.02 / 0.07 / 0.15 / 0.23 | **0.012 / 0.050 / 0.058 / 0.010** | 0.035 / 0.067 / 0.048 / 0.009 |
| R = -0.5 | 0.10 / 0.14 / 0.21 / 0.39 | 0.02 / 0.07 / 0.13 / 0.17 | **0.007 / 0.026 / 0.054 / 0.005** | 0.014 / 0.031 / 0.024 / 0.032 |
| R = -1 | 0.10 / 0.12 / 0.10 / 0.06 | 0.03 / 0.08 / 0.09 / 0.09 | **0.008 / 0.011 / 0.005 / 0.008** | the same |
| plane strain, time 1 / 2 / 4 | 0.13 / 0.19 / 0.26 | 0.04 / 0.10 / 0.16 | **0.010 / 0.012 / 0.028** | the same |
| contraction, time 1 / 2 / 4 | 0.09 / 0.18 / 0.24 | 0.04 / 0.12 / 0.18 | **0.014 / 0.021 / 0.001** | the same |

- Below half of "five = 0" in 10 of 12 and 6 of 6 states; never worse than SSG. Fewer eddies in the sum change nothing above 0.005.
- *The two misses:* R = 0 at S t 1 and 2 (0.55 and 0.74 of "five = 0"). **Plain shear at moderate strain is its weakest place,** and that is where a slow, balanced state's stresses lie. The error there, 0.05 to 0.06, is ten times the 0.005 our simulation aimed at.
- **Q\* could be left out:** with R and D only the same criterion is met, exactly at the limit in shear (9 of 12). That is one tensor equation less.

**What the pass doesn't say**
- *The comparison isn't even.* Form 1 is given the exact D and Q\*; LRR and SSG get only the stress. It shows that the closure of the five numbers is good, not that a whole model is.
- Linear theory from isotropy makes smooth sets of eddies, which suits an assumption of this kind. Slow, balanced turbulence is untested.
- Nothing about slow pressure, dissipation, walls or any row. Nobody has checked it but me.

**D and Q\* in steady 1-D flow without a transport equation (asked for; no equation derived)**
In steady parallel flow, where transport is small, D obeys a local balance: what the mean flow does to it, plus what the eddies do to each other, is zero. The first part needs only averages over the eddies, and form 1 supplies *all* of them, so it brings no new constant. The second part has no theory. The plainest assumption is a return to isotropy at a rate c_D ε/k: **one constant.** Dropping Q\* saves a second.
**A calibration flow could fix it, and no split is needed:** in plain homogeneous shear the measured stresses and P/ε give the *whole* pressure and dissipation term, three numbers. With form 1 for the rapid part and one g1 for the rest there are two unknowns, c_D and g1, so **one check is left.** The seven sources of the calibration list serve. *Against it:* c_D and g1 may not separate; "transport is small" fails near walls and where the stress changes sign; a rate that is the same for D in every direction is one more declared assumption. **So the answer isn't "none", and the stop rule doesn't fire here.**

**Early check still open:** whether the law differs from LRR and SSG at the known R = 0 stresses by more than the errors. It needs D there, so c_D. That is the next cheap question, and it can end the study: if they agree within about 0.05, form 1's own error, the R = 0 runs can't tell them apart.

## 5. Seen, and not checked
- **Rotating data seen:** of Brethouwer's runs, k, the per-rate errors of an earlier screen of rapid terms, ratios of the slow part, three slow values at R = 0; P1's comparison at R = -1; the first estimates of T-ID's rotation test; the held rotating pipe's stress balances. **They choose no form here.**
- **Other data seen:** rapid and slow parts of HOM25 and of Brethouwer at R = 0 (Tests 1 and 2); per-rate errors and slow-part ratios of his rotating runs; the channel table in the audit; published stationary stresses at R = 0; P1's results.
- **Not read:** Girimaji 2000, Mishra & Girimaji 2017, Kassinos 1995 and 2001, Ristorcelli 1995 in the original. Miller et al.: the sections on data, M and its results. Chaubal & Leal: name only. **A proper prior-art check of form 1 is due before it is called ours.**
