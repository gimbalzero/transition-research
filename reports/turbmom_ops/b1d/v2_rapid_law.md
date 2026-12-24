# The rapid pressure law: what it can depend on

> **The lesson with the widest reach.** With the exact tensors put in, the closure is good to about 0.05. Left to find them itself, in a steady shear whose exact answer is known (eddies renewed at a single rate), it makes **15 to 35% too much shear stress,** depending on the rate. At one rate the wrong value, -0.153, lies close to the measured one, -0.156. **A fit to plain shear would have looked like a success.**

**Status: a paper study, not the start of version 2** ([fourth decision](version2_direction.md), judged). 2026-12-23. No split data opened, ours or published. Numbers: `validation/turbmom_v2_rapid_law_state.py`, `turbmom_v2_rapid_law_form1.py`, each with its log (linear theory and algebra only). [Judge](../judge/v2_rapid_law_form1.md) on form 1: sound with limits; on the end of the study: upheld with limits ([1](../judge/v2_rapid_law_stop.md), [2](../judge/v2_rapid_law_stop2.md)), corrections in. [Prior art](../prior_art_reports/rapid_entropy_closure_after.md): N2, medium confidence.
- **Ledger 141:** the stress alone doesn't fix the rapid part, so **any form needs a declared closure assumption.**
- **Untested in slow shear,** where T-ID's slow runs fit without trouble. **No broken assumption of a version is named.**
- **Limits:** at most three forms, until 27 December, 12:00 UTC. *Every form tried is counted; one of three: form 1. It passed against linear theory and gives no testable prediction as a law.* No form is chosen because rotating data prefer it.

## Answer
1. **The study has ended. In the judge's words:**
> "Plain-shear stresses leave the rate c_D undetermined: within the closure's own error it can take values from about 5 upward, with g1 between 2 and 7, and the rapid part predicted at R = 0 then covers SSG, LRR and T-ID's set. The study ends because this form gives no testable prediction; neither the closure nor the law is refuted."
2. **What stands of the closure, also in the judge's words:**
> "Given the exact R, D and Q\*, one declared maximum-entropy choice, without a fitted number, reproduces the rapid pressure term of linear theory from isotropy better than setting the open numbers to zero, and passed a criterion written beforehand. Other constant-free entropy choices fail that criterion, and nothing is shown for slow or steady turbulence, for other starting states, or for any benchmark row."
3. The exact rapid part needs a fourth-rank average over directions. R, D and stropholysis Q\* give all of it exactly except five numbers in plane flow, nine in general. *Only three of the five reach the pressure in a given plane shear or strain;* the others matter for carrying D and Q\* forward. **Theory doesn't supply them.**
4. Coefficients that follow the state through the stress alone are a fit. Every published way of doing it brings constants set on linear theory or on shear data.
5. One form of three was tried, on the first day. I end the study without proposing another; the fourth decision's own stop (date, or three forms) was not reached.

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

- *Range when things are left out (an inner estimate, on a finite set of directions):* over all sets of eddies with the same tensors, the 12 part at R = 0 can lie from -0.33 to 0.79 with R given, -0.14 to 0.72 with D too, -0.14 to 0.62 with Q\* too (true value 0.23, a steady stand-in with b_12 = -0.11). Extreme sets of eddies, so this is what theory *allows,* not what is likely.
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
- **A discrete choice, not a consequence.** The entropy is that of a distribution over real velocity directions. Named before the run: not that of a random Gaussian field. *Not seen by me, found by the judge:* two more are as free of constants.

  | Entropy | Shear, of 12 (needs 9) | Strain, of 6 (needs 5) | |
  |---|---|---|---|
  | form 1 | 10 | 6 | pass |
  | matrix (von Neumann) | 10 | 6 | pass |
  | complex amplitude | 8 | 6 | fail |
  | Gaussian field, log determinant | 5 to 6 | 4 | fail |

  Physics doesn't pick among them, and their spread belongs to the closure's uncertainty. No switch: that would be another form, chosen after the result.
- *Why entropy and not the exact distribution:* wave directions *without* weights are exactly angular central Gaussian from isotropy, but the pressure needs them weighted by energy and with the velocity, and for that no closed form is known. Linear theory doesn't produce the entropy form.
- **Name:** for the direction alone this is the published **Bingham closure** (Chaubal & Leal; liquid crystals and fibres). The prior-art check found no use of it for the rapid pressure. So: a *Bingham-type closure,* not a new principle. The nine open numbers and "five = 0" (Kassinos & Reynolds) are published; Kommalapati et al. 2026 learn the same remainder from linear theory (about 4% median error against 26 to 35% for zero). *Not compared with form 1:* the study has stopped.

**Criterion, committed in 6a563a7a and unchanged:** rms error against linear theory below half that of "five = 0" (R, D, Q\*) in at least three quarters of the twelve states S t 1, 2, 4, 8 at R = 0, -0.5, -1, and nowhere worse than SSG's linear part. If not: stop.
**Added before the run:** the same criterion for plane strain and an axisymmetric contraction, at times 1, 2, 4 (six states; needs five and none). *Both have to pass.*

**The known forms by the same criterion (run first):**

| | Below half of "five = 0": shear, of 12 / strain, of 6 | Worse than SSG: shear / strain | |
|---|---|---|---|
| LRR | 1 / 0 | 8 / 1 | fail |
| SSG's linear part | 0 / 0 | - | fail |
| "five = 0" | - | 3 / 0 (S t 8 at R = 0 and -1; S t 4 at R = -1. *First printed as 2, on the coarse grid*) | fail |

So a pass would mean better than all three, at large strain too.

**Result: PASS, both groups.** Committed before the run: 0fd41089; result: 8be6bb97.

| Rms error over S k, S t 1 / 2 / 4 / 8 | SSG's linear part | five = 0 | **Form 1 (R, D, Q\*)** | R and D only *(information)* |
|---|---|---|---|---|
| R = 0 | 0.10 / 0.14 / 0.18 / 0.15 | 0.02 / 0.07 / 0.15 / 0.23 | **0.012 / 0.050 / 0.056 / 0.023** | 0.035 / 0.067 / 0.042 / 0.013 |
| R = -0.5 | 0.10 / 0.14 / 0.21 / 0.39 | 0.02 / 0.07 / 0.14 / 0.17 | **0.007 / 0.026 / 0.056 / 0.010** | 0.014 / 0.031 / 0.021 / 0.030 |
| R = -1 | 0.10 / 0.12 / 0.10 / 0.06 | 0.03 / 0.08 / 0.10 / 0.09 | **0.008 / 0.011 / 0.004 / 0.004** | the same |
| plane strain, time 1 / 2 / 4 | 0.13 / 0.19 / 0.24 | 0.04 / 0.10 / 0.15 | **0.010 / 0.012 / 0.007** | the same |
| contraction, time 1 / 2 / 4 | 0.09 / 0.18 / 0.24 | 0.04 / 0.12 / 0.18 | **0.014 / 0.021 / 0.002** | the same |

*Repaired after the ruling:* linear theory now on 96 × 192 and 160 × 320 directions. The first run used 48 × 96 and wasn't converged late (0.010 at R = 0, S t 8). **Up to S t 4 both grids agree within 1%; at S t 8 and in plane strain at time 4 they still differ by 0.002 to 0.007,** so those entries are good to that only. The verdict is the same on all three grids.

- Below half of "five = 0" in 10 of 12 and 6 of 6 states; never worse than SSG. Fewer eddies in the sum change nothing above 0.005.
- *The two misses:* R = 0 at S t 1 and 2 (0.55 and 0.74 of "five = 0"). **Plain shear at moderate strain is its weakest place,** and that is where a slow, balanced state's stresses lie. The error there, 0.05 to 0.06, is ten times the 0.005 our simulation aimed at.
- *R and D only* also meets the criterion with exact inputs, at the limit in shear (9 of 12). **That doesn't make Q\* unnecessary:** carrying its own state, the law without Q\* fails at R = -0.5, S t 8 (judge: 0.29, SSG 0.20).

**What the pass doesn't say**
- *The comparison isn't even.* Form 1 is given the exact D and Q\*; LRR and SSG get only the stress. It shows that the closure of the five numbers is good, not that a whole model is.
- Twelve states are four points on three paths, all from isotropy. From an axisymmetric expansion followed by shear the error is 0.10 to 0.12 (judge; SSG 0.14 to 0.18).
- **The most serious published warning:** in simulated *slow* plane strain and axisymmetric expansion, the anisotropies of R and D separate far from linear theory, and Kassinos & Reynolds' own extended model fails there (1995 brief, by the prior-art report). *My answer:* I have none. A closure tested in linear theory only may not carry over, and the steady balance below showed its own version of the trouble.
- Nothing about slow pressure, dissipation, walls or any row. The judge's own code gives the same counts.

## 5. The law with its own D and Q\*
**What counts from here on is form 1 with D and Q\* that it finds itself.** Script: `validation/turbmom_v2_rapid_law_steady.py` / `.log`.

**The balance.** In a state that keeps its shape, each of R, D, Q\* obeys

    0 = [what the mean flow does to it] - (P/k) f - (c/2 - 1)(ε/k)(f - its isotropic value),      c = g1 for R, c_D for D and Q*

The first term is an average, over the eddies, of what the mean flow does to one eddy, so form 1 closes it for all three, frame rotation included. **No constant enters there.**

| Assumption | Why | What would break it |
|---|---|---|
| A1 form 1 | section 4 | linear theory at moderate shear: see the warning below |
| A2 the eddies' own part drives D to isotropy at a rate c_D ε/k, the same for every component | the plainest form; nothing known favours another | measured D in decaying anisotropic flow |
| A3 Q\* has the same rate as D | both say how the eddies lie, not how strong they are. **A convenience, not an argument.** Handedness could be lost faster. So the other limit, Q\* = 0, is run beside it | - |
| A4 slow pressure and dissipation: -g1 (ε/k) b, one g1 | ledger 142, open | the check below |
| A5 no transport, no wall | homogeneous flow | any wall layer |

- **D's return at one rate is published** in another variable: Kassinos & Reynolds 1995 relax their eddy-axis tensor, tied to D, to isotropy with one coefficient. A2 is that idea, written for D itself and for Q\*, without their rotation and production terms and with nothing of their constants.
- **If g1 = c_D, this isn't new:** it is linear theory from isotropy with eddies renewed at one rate, our S-V2-1, which failed (too little shear stress).
- **Does Q\* survive in a steady state? Yes, if A3 holds.** The shear makes it all the time; with one rate its components are 0.02 to 0.03 at R = 0, a tenth to a fifth of the stresses' anisotropy. Its sign follows the shear. At R = -1 it vanishes, since D = R there.

**Warning, found while testing the solver.** With one rate for all three the exact answer is known without form 1. At P/ε = 1.66 and c = 6:

| | b_11, b_22, b_12 | rapid 11-22, 33, 12 |
|---|---|---|
| exact | 0.207, -0.191, **-0.113** | -0.06, 0.14, 0.17 |
| form 1 with its own D and Q\* | 0.223, -0.151, **-0.153** | -0.11, 0.11, 0.16 |

**The law's shear stress is 35% too large there, by its own closure error;** 24% at c = 8 and 15% at c = 12 (judge). "Exact" means exact for eddies renewed at one rate, not for real turbulence. The error at c = 6, 0.04, is four times the spread between the measured sources, and the measured b_12, -0.156, is near the *wrong* value. **So a good fit to plain shear would be no evidence for the law:** g1 and c_D can absorb the error.

**Fixed before g1 and c_D are set** (this commit):
1. *Setting numbers:* the mean over the seven plain-shear sources of the calibration list, b_11 - b_22 = 0.369 and b_12 = -0.156 at P/ε = 1.617. Stresses only.
2. *The check:* b_33, measured -0.055; standard deviation between sources 0.020; **limit: off by at most 0.040.**
3. *The known laws on the same check:* SSG's linear part, own constants, +0.001; whole SSG -0.019; LRR, own constants, +0.023; LRR's form with its two constants set the same way **+0.047, fail.** So the check is weak: three known laws pass it.
4. *The question at R = 0, P/ε = 1:* with the stresses put in, (0.18, -0.13, -0.15) as a stand-in for the measured ones, the law finds D and Q\* from their balance and gives the three rapid numbers. Beside it at the same stresses: SSG's linear part, LRR, and the best constant set from allowed data (T-ID's slow runs: g1\* 0, g3\* 0, g4 1.42, g5 1.03).
5. *The law's uncertainty,* per number, in quadrature: form 1's error (the larger at S t 2 and 4, R = 0); half the change between A3 and Q\* = 0; the spread when g1 and c_D are set source by source; the measured error, 0.007. 
6. **"Differs" from a set:** at least one number is off by more than twice that uncertainty. **If it doesn't differ from all three sets, the study stops.** No other value, weighting or rate is tried.

### Main reason for the end: plain shear leaves c_D open
`validation/turbmom_v2_rapid_law_separate.py` / `.log`, asked for by the judge and reproduced with other code. Round stresses (0.20, -0.15, -0.15), P/ε = 1.6, no data file. For each c_D: D and Q\* from their balance, then the best g1 for the three stress balances. Below: what the law then predicts at R = 0, P/ε = 1.

| c_D | 4 | 5 | 6 | 8 | 11 | 20 | 50 | 1000 |
|---|---|---|---|---|---|---|---|---|
| best g1 | 6.1 | 6.7 | 6.3 | 5.1 | 4.1 | 3.0 | 2.4 | 2.1 |
| misfit left, over S k | 0.095 | 0.052 | 0.020 | 0.008 | 0.019 | 0.030 | 0.036 | 0.041 |
| **rapid 11-22 at R = 0** | -0.06 | -0.10 | -0.16 | -0.24 | -0.30 | -0.35 | -0.38 | -0.40 |

- **One shallow valley.** With the closure's own error at such stresses (0.05 to 0.06) as tolerance, c_D runs from about 5 upward, g1 from 2 to 7, and the prediction from about -0.10 to -0.40. That covers SSG (-0.29), T-ID's set (-0.31) and LRR (-0.39). **A law that can give any of these predicts nothing testable.**
- *The tolerance was not fixed beforehand.* The missing upper end hangs on it: at 0.02 the interval is 6 to about 11. The conclusion doesn't: the prediction then still runs from -0.16 to -0.30, SSG included.
- The development of the Rogers & Moin runs in time doesn't settle it either (judge: too flat along the valley, lowest near 20).
- **I know of no source held here that measures D without a pressure split.** The Rogers & Moin directory mentions spectra files that were not downloaded; whether they give D is not known.

### Second reason: the question at R = 0, by the rule fixed beforehand
Rules in 86114593; numbers `validation/turbmom_v2_rapid_law_set.py` / `.log`. *The R = 0 stresses are round stand-ins; the stationary-shear data were not opened.*

**Two points of the valley meet both setting numbers exactly and pass the check on the mean.** Both are possible states and both are stable (judge), so theory removes neither.

| | g1 | c_D | b_33 off by (limit 0.040) | rapid part at R = 0: 11-22, 33, 12 |
|---|---|---|---|---|
| larger g1 | 6.4 | 5.5 | -0.025 | -0.13, 0.14, 0.20 |
| smaller g1 | 3.5 | 11.3 | +0.031 | -0.30, 0.20, 0.24 |
| with Q\* = 0 | 4.4 | 17.0 | +0.089, fail | -0.29, 0.22, 0.21 |
| *SSG's linear part; LRR; T-ID's slow runs* | | | | *-0.29, 0.15, 0.25; -0.39, 0.17, 0.24; -0.31, 0.14, 0.28* |

*The check is thin:* source by source the larger g1 misses it in 3 of 5, the smaller in 1 of 5, and two of the seven sources have no solution.

**Largest difference over the uncertainty ("differs" above 2, from all three sets):**

| | SSG | LRR | T-ID | |
|---|---|---|---|---|
| **the rule, first solution found for each source** | 1.0 | 1.7 | 1.2 | does not differ |
| larger g1, own spread | 1.8 | 2.9 | 2.0 | does not differ from all |
| smaller g1, own spread | 0.7 | 2.9 | 0.9 | does not differ from all |

- *The frozen rule is silent on two solutions.* Taking the first one found, which mixes them between sources, was decided after the freeze. It doesn't matter for the outcome.
- **Corrected after the audit; first version in be148050 to 54056eea.** It said that Q\* = 0 has no solution. That was a failure of my shortcut (a rate of 10 000 for Q\*), and the script then counted the missing uncertainty as zero, against point 5 of the rules. The numbers printed then were 1.2, 2.0 and 1.4, and "4 to 7 times" for the larger g1 alone. **Those are withdrawn.** The script now imposes Q\* = 0 exactly and stops if the term is missing.

**The judge's sentence on this part:**
> "With one rate for D and Q\* and one g1, the mean plain-shear stresses allow two stable solutions, and by the rule fixed beforehand neither gives a rapid part at R = 0 that can be told from SSG's. The study therefore stops without a testable prediction; this refutes neither the maximum-entropy closure nor the law, and says nothing about stress models as a class or about any benchmark row."

**What failed, named:** *fixing* c_D from these stresses. Not the assumption that D returns at one rate, which stays untested. Beside it: form 1 is good at given D and Q\* and less good at finding them. That is shown for equal rates, plausible for the larger g1 (close to c = 6), not shown for the smaller.
**To go on,** the law would need D, or its nonlinear part, from a source that isn't a pressure split.
**Saved:** the R = 0 production runs, about 3 machine-days, have no frozen law to test.

## 6. Seen, and not checked
- **Rotating data seen:** of Brethouwer's runs, k, the per-rate errors of an earlier screen of rapid terms, ratios of the slow part, three slow values at R = 0; P1's comparison at R = -1; the first estimates of T-ID's rotation test; the held rotating pipe's stress balances. **They choose no form here.**
- **Other data seen:** rapid and slow parts of HOM25 and of Brethouwer at R = 0 (Tests 1 and 2); per-rate errors and slow-part ratios of his rotating runs; the channel table in the audit; published stationary stresses at R = 0; P1's results.
- **Not read:** Girimaji 2000, Mishra & Girimaji 2017, Kassinos 1995 and 2001, Ristorcelli 1995 in the original. Miller et al.: the sections on data, M and its results. Chaubal & Leal: name only. The 1995 brief: through the prior-art report.
