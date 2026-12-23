# Which assumption broke in T-ID? What is proven, what is not, and how to tell

**Status:** paper, 2026-12-23. **[Judged](../judge/v2_broken_assumption.md) at d1032a5b: SOUND WITH LIMITS;** the corrections are in the text. **Tests 1 and 2: [GO WITH CONDITIONS](../judge/v2_swap_test_gate.md) at 6887852b;** conditions C1 to C6 are in, in the judge's words; **both run once: Test 1 not decided, Test 2 holds (section 7); [audit](../judge/v2_swap_test_audit.md): UPHELD WITH LIMITS, corrections in;** Test 4 is a record; Tests 3 and 5 are dropped. Algebra and linear theory: `validation/turbmom_v2_broken_assumption.py` / `.log`. T-ID's MISFIT ([page](v2_tid.md), section 10) is upheld with limits.
Axes 1 stream, 2 gradient, 3 span; x = ε/(S k); time in S t.

## Answer
1. **Two assumptions are false, exactly.** That the rapid pressure follows from the stress alone: two states with the same stress have different rapid pressure (E4). And that slow pressure and uneven dissipation together are -g1 x b with one constant g1: at the onset of shear from a Gaussian start linear theory asks for g1 = 1 (E1), far below any set in use.
2. **Its "constants" can't be constant.** For sheared isotropic turbulence, exact linear theory asks for g4 falling from 3.43 to 0.33 and g5 rising from 0 to 0.32 and falling again.
3. **No linear set has both the exact early growth and the measured steady shear.** Early growth needs g4 = 24/7; steady shear needs g4 below about 2. *This holds for constant g4 and g5 (with g5 < 2). It does not rule out coefficients that vary with P/ε or |b|:* both start at zero and end finite.
4. **This does not show that it caused the MISFIT.** One *fixed* set can follow linear theory within 0.11 in every b and come within 1.3 spreads of steady shear. The false assumption may do little harm there.
5. **So I name a suspect, not a culprit.** Test 1 below is meant to say whether it carries the misfit of a fast paper, if its rehearsal shows that it can. *Two explanations this week failed because an identity was read as a cause; points 1 to 3 are such identities.*

## 1. The exact equation and what the form assumes
    k-normalised:  2 db/dt = P_ij + (rapid + slow pressure) - (dissipation tensor) - 2 (b + δ/3)(P - x)

Sizes: change of b when the fault is switched on, S k/ε 16 (fast) and 5 (slow), S t 2 to 8 (script, section 7).

| | Assumption | If false, the signature | Size: fast; slow |
|---|---|---|---|
| **A1** | rapid part linear in b, constants fixed | from late constants: b_33 too negative and b_11 too high at S t 2 to 4, gone by 8. In slow runs only if linear theory's drift applies there, which is assumed | **0.08; 0.07** |
| **A2** | rapid part needs no eddy direction | as A1 along one history. Differs only between two histories that pass the same b | as A1 |
| **A3** | constants independent of S k/ε | a step between fast and slow runs; **no drift within a run** whose S k/ε is steady | not fixed by theory |
| **A4** | slow part linear in b, same rate everywhere | grows with x: mainly in slow runs, late, b_11 and b_22. Early: the exact slow part of a Gaussian start is zero, so the form damps too soon | 30% error: 0.03; 0.06 |
| **A5** | dissipation isotropic, or its anisotropy a fixed multiple of b | the same as A4 if it is such a multiple: then no fault at all. Otherwise unequal among components, grows with x | 0.3 g1 on b_12 alone: 0.01; 0.02 |
| **A6** | ε/k from the files is right | all components in proportion, as a wrong growth rate | 20% error: 0.01; 0.02 |
| **A7** | Reynolds trend: one shape, 1/Re_λ or its square | equal residuals at equal Re_λ, fast or slow | not fixed by theory |
| **A8** | errors as chosen, papers independent | no common sign between papers; without HOM25 the result sits on both limits (audit) | - |
| **A9** | b, x and Re_λ are all that differs between sources | papers part although these agree (start spectrum, box, single realisation). **A leading rival:** the two fast papers part late in b_11 | several times the chosen scatter |
| **A10** | the inputs: ε/k between S t 0 and 2, HOM24's Re_λ | early error in Rogers & Moin; HOM24's Re_λ is too small by 1.43, which bears on A7 | not computed |
| **A11** | a joint fit keeps each fault in its own constant | a slow-run fault shows up in the rapid constants | not computed |

- *These sizes hold for one base set and the faults written there.*
- **By size alone,** a fast run is hardly touched by A5 and A6, and by A4 only if the slow part is wrong by far more than 30%. That points to A1 to A3 *if* the misfit sits in the fast runs. Where it sits I have not looked.
- A slow run can carry any of A1 to A7.

## 2. Exact anchors
**E1. Early growth from isotropy** (linear theory, power series):

    b_12 = -(2/15) t + (4/225) t³      b_11 = (16/315) t²      b_22 = -(26/315) t²      b_33 = (2/63) t²

| Order | Fixes | Value | SSG; LRR |
|---|---|---|---|
| t | g3 | 0.8 | met |
| t², b_12 | g3\* | **0, only as x → 0:** there the exact b_12 is odd in t, and \|b\| puts a t² term in. At finite x the exact term is -x t²/30 for a Gaussian start, and matching it takes g3\* = √2 x (1 - g1) | 1.30; 0 |
| t², b_11 and b_22 | g4, g5 | **24/7 and 0** (on the exact-symmetry line) | 1.25, 0.40; 1.94, 1.16 |
| t³, b_12 | g1\* | -207/98 = -2.11 | 1.80; 0 |
| - | g1 | nothing as x → 0; at first order in x it is tied to g3\* by the line above, so g3\* = 0 at every x would need g1 = 1 | |

- **The t² terms of b_11 and b_22 hold at any S k/ε and from any isotropic start.** At first order slow pressure and uneven dissipation can only be proportional to the strain, so they reach b_12 alone (the judge; computed with viscosity for x up to 1). The g1\* value holds in the rapid limit only.
- *Real starts:* HOM25's is not exactly isotropic (b up to 0.005) and its next station is S t 2. The anchors bind the form; these data don't show them.
- **Where it holds is short:** at S t 1 linear theory already asks for g4 2.92 and g5 0.17.

**E2. The drift.** What the exact pressure asks for, with g1\* = 0:

| S t | 0 | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|---|
| g3\* | 0 | 0.57 | 0.78 | 1.11 | 1.23 | 1.17 |
| g4 | 3.43 | 2.92 | 2.15 | 1.26 | 0.65 | 0.33 |
| g5 | 0 | 0.17 | 0.31 | 0.29 | 0.18 | 0.10 |

The drift holds for any constant g1\*: b_33 is zero at S t 0 and again near 3.7, where g4 is 3.43 and about 1.4 whatever g1\* is. For example with g1\* = 1.8, g4 runs from 3.4 to -0.7 and g5 from 0 to -1.4. SSG's linear part (1.30, 1.25, 0.40) is close to the S t 4 column; its g4 and g5 came from an optimisation that used rotating linear theory (prior-art report).

**E3. Early growth and steady shear together: impossible.** In the steady state (2 - g4)/(2 - g5) = 3 (b_11 + b_22)/(b_11 - b_22), whatever g1, g1\*, g3\* and P/ε.
- E1 gives -0.71. The measured mean gives 0.45, and the seven sources one by one give 0.33 to 0.65.
- *With later constants it is nearly possible:* those of S t 6 (g3\* 1.21, g4 0.86, g5 0.23) with g1 = 5.2 come within 1.3 spreads of steady shear, and follow linear theory within 0.11 up to S t 12. (g1 was chosen on the mean steady state quoted on the map; an illustration, not a proposal.)

**E4. Same stress, different pressure.** Eddies that don't vary along the span, with isotropic stress: φ_12/(S k) = 2/3. Isotropic eddies: 2/5. So no function of b, linear or not, is right in general. *Known* (Fu & Huang 2009).

**E5. Realizability in plane shear.**
- v = 0 needs g1 ≥ 2; w = 0 also needs g1\* + g4 ≥ 0 in fast shear.
- Near v = 0, with stress of the usual sign, g4/3 - g5 - 2 g1\*/3 ≤ 0. SSG -1.18 and LRR -0.51 meet it. **The early anchors don't (+2.55):** a set that starts exactly right breaks down later.

## 3. Tests
### Test 1: which lump carries the error of a fast paper? (second version; run once, section 7)
**Two lumps, because only these can be measured in both papers.**

    rapid R  = the printed rapid part                         model: (0.8 - g3* |b|) S + g4 (..) + g5 (..) - g1* P b
    lump L   = everything else that isn't exact:              model: -g1 x b
               slow pressure and uneven dissipation together

L is measured the same way in both papers, from the exact b equation: L = 2 db/dt - production and dilution - R. **No outcome names "slow" or "dissipation" alone.**

| Fork | Fixed |
|---|---|
| Baseline | T-ID's whole-list set with the 1/Re_λ trend, as printed: g1 3.53, g1\* 0, g3\* 0.36, g4 0.97, g5 0.69. A baseline only |
| Votes | that set alone. SSG's linear part and LRR are printed, **no vote** |
| g1\* P b | in the rapid part. The set has g1\* = 0, so it doesn't matter |
| Trend | the fitted Reynolds trend is neither added nor taken out |
| Swap R | model R replaced by the printed R(t); L as modelled, on the run's own b |
| Swap L | model L replaced by the measured L(t); R as modelled, on the run's own b |
| Between stations | monotone cubic in time for b, R and L, and in ln x for x; db/dt from the same cubic |
| Error | rms over b_11, b_22, b_12 at every printed station after the start, equal weights |
| Papers | HOM25 alone; Brethouwer R = 0, series A and B pooled. **Each is read by itself** |

**Reading, for each paper.** e0, eR, eL: rms error of the baseline and of the two swaps.

| Answer | When |
|---|---|
| **rapid carries this paper's error** | e0 ≥ 0.040, eR ≤ 0.5 e0 and eL > 0.5 e0 |
| **the lump carries it** | e0 ≥ 0.040, eL ≤ 0.5 e0 and eR > 0.5 e0 |
| not decided | anything else |

- The floor 0.040 is a choice: about four times the 0.011 that sampling every 2 shear times costs (judge).
- The same name in both papers may be said of these two fast papers, not of fast shear in general.
- **Changed once, after the first rehearsal and before the second: a name counts only if both papers give the same one.** A name in one paper alone is printed and reads "not decided".
- **How it is run:** One runner for Tests 1 and 2 is committed before it is run. It uses `read()` unchanged, applies the both-papers rule, and takes b and x from T-ID's own loader. HOM25: R = (RPS11, RPS22, RPS12)/(10 k), k from Rij at the same station. Brethouwer R = 0: R = (rapid11, rapid33, rapid13) of the file as 11, 22, 12. Before anything else it checks R at S t 0 against (0, 0, 0.4) within 0.02 and stops if that fails. It prints e0, eR, eL and the name for each paper, the common name, and whether the ±0.7 clip was ever active. It is run once and its output is committed unedited.
- *The runner:* [swap_run.py](screens/swap_run.py), checked on made-up files in the real files' formats (`turbmom_v2_swap_runner_check.log`). Runner, check and this text were committed at 2026-12-23 10:39 UTC, before either run. b is clipped at ±0.7 in every integration.

**What the outcome says, fixed before the run.** If both papers give "rapid":
> In both fast papers the error of T-ID's whole-list set sits mainly in its rapid part: putting in the measured rapid part at least halves the error of b, and putting in the measured rest does not. In made-up data this answer came in about 80% of sets with linear theory's full drift, in 2% where the papers differ independently and in 5% where they share a cause that acts partly in the rapid part. It concerns this constant set in these two papers. It does not show that every constant set fails, why the rapid part is wrong (constants, eddy direction, shear number or a cause shared by the simulations), or that this caused T-ID's MISFIT, which also involves the slow runs.

Any other outcome, "lump" in both papers included:
> Not decided. The cause of the misfit is not identified. The test names a rapid fault of linear theory's full size in about 80% of made-up sets, one of half that size in about 17%, and never named a true lump fault. So this outcome clears nothing: not the rapid part, not the slow part, not the dissipation.
>
> If both papers read 'lump', the numbers are printed, and the reading is 'not decided': in made-up data that name appeared only where no lump fault had been put in.

- *It can't separate* A1, A2 and A3 from each other, nor A4 from A5.

**Rehearsal on made-up data, fixed before it was run** (`validation/turbmom_v2_swap_rehearsal.py`).
- Each made-up set holds every source of T-ID with its times and the errors of [v2_tid.md](v2_tid.md), section 3. The five constants are fitted to it as in T-ID, then Test 1 is read. R carries a reading error of 0.004.
- A paper's own drift is a real force there: a share between 0 and 1, drawn for each paper, goes into R and the rest into L.
- True law LRR in half the sets, the "between" set of the T-ID check in the other half.

| World | Fault | Right name |
|---|---|---|
| none | - | none |
| rapid | in the fast runs g3\*, g4, g5 drift with S t as linear theory asks (E2) | rapid |
| lump, fast runs only | loss of b_12 three times faster there | lump |
| lump, all runs | loss of b_12 twice as fast everywhere | lump |
| papers differ | the fast papers' own drift three times larger, shared between R and L | none |

- **Acceptance** (coordinator's line, read strictly): 100 sets per world. In every world and for each paper a wrong name in at most 5%. In the rapid world the right name in at least 60%, for each paper.
- **If it isn't met, this test can't decide,** and that is the report. The rule may be changed once after the rehearsal, not more.
- **First rehearsal: NOT ACCEPTED** ([output](screens/swap_rehearsal_first.txt)). Rapid fault named in 93% (HOM25-like) and 83% (Brethouwer-like); wrong names at most 2% in the other worlds, **but 25% and 28% where the papers differ.** One paper's own drift can look like a fault of either lump.
- **The one change:** agreement of both papers, above. The second rehearsal uses new random numbers and 140 sets per world; the acceptance line is the same, now for the common name.
- **Second rehearsal: ACCEPTED** (`turbmom_v2_swap_rehearsal.log`). Both papers give the name:

| World | rapid | lump | not decided (of 140) | Wrong name |
|---|---|---|---|---|
| none | 0 | 0 | 140 | 0 |
| **rapid** | **112 (80%)** | 0 | 28 | 0 |
| lump, fast runs only | 0 | 0 | 140 | 0 |
| lump, all runs | 0 | 0 | 140 | 0 |
| papers differ | 1 | 3 | 136 | 2.9% |

The acceptance line was set for each paper and is met only for the common name. With the judge's 330 further sets, wrong names where the papers differ are 16 of 470 (3.4%, 95% range 2.0 to 5.5%). With a cause shared by both papers and split between the lumps they are 19 of 220 (8.6%). The rule is not changed again.

- **What a pass doesn't cover:**
  1. *The test can name the rapid part or nothing.* It named a lump fault in 0 of 280 sets: faults of that size stay under the floor in fast runs. So "not decided" doesn't clear the rapid part's rivals, and says little.
  2. *2.9% is 4 of 140 sets;* the true rate could be about 7%.
  3. *It rests on the two papers' own drifts being independent.* For one paper alone the wrong-name rate is still 21 and 31%. If both papers share a cause that no source carries (both start from isotropic, low-Re_λ fields in a box), agreement protects less. Not rehearsed.
  4. *"Rapid" would mean this set's rapid part in these two fast papers.* T-ID's constants are a compromise between slow and fast runs, so it can also mean that the compromise is bad there, not that every constant set is.
  5. The rapid fault rehearsed is E2's full drift, in the fast runs only. Smaller ones are not covered.
- *SSG's part and LRR name "rapid" far more often than they should in the worlds without a rapid fault,* which is why they have no vote.

### Test 2: does the rapid part drift within a run? A reading, after Test 1's text is committed
    X = (φ_11 - φ_22)/(2 b_12) = g5 + g1* (b_11 - b_22),      Y = -1.5 φ_33/b_12 = g4 - 3 g1* b_33      (φ: rapid part over S k)

With constants and any g1\* ≥ 0, Y does not fall while b_33 falls. In linear theory it falls from about 2.2 at S t 2 to 0.7 at 8. *Holds* if Y(2)/Y(8) ≥ 1.5 in HOM25 and both Brethouwer runs; *against* if ≤ 1.1 in all; otherwise undecided.

"Test 2 is a reading, not a blind test. Brethouwer's rapid part at R = 0 was tabulated in this repository on 2026-12-22 (e87a352) and used in the rotation screen; HOM25's Y(2) = 2.17 was known, so there the reading is only whether Y(8) is at most 1.45. The 85% is not scored as a prediction. Y uses −(rapid11 + rapid33) of Brethouwer's file. The ratio is printed for each run with the range from a reading error of 0.004 on every digitised value; a run whose range crosses 1.5 or 1.1 counts as undecided. 'Holds' says that constant rapid coefficients with g1* ≥ 0 do not describe the rapid part of these fast runs from S t 2 to 8. It says nothing about slow runs, about A1 against A2, or about the cause of the MISFIT."

Test 2 is run after Test 1's output is committed. Its outcome does not change how Test 1 is read.

*Superseded by the line above:* "Test 2 is run only after Test 1's revised text is committed. If it is run earlier, Test 1 may not be called blind for the rapid part."

### Test 4: record only
"From S t 2 on, the loss used is right within 3% on average in HOM24, Rogers & Moin, HOM25 and Brethouwer B. Brethouwer A and HOM20 take ε from the balance and are no check. Between S t 0 and 2, Rogers & Moin's interpolated loss is too small by 9 to 31%. A6 is not excluded there."

### Tests 3 and 5: dropped
Test 3's 0.02 line rejects a true "trend only" world 92% of the time. Test 5 had no pass line and no chance level (judge, findings 10 and 11).

## 4. Seen before writing
**By me, in this session** (its transcript was searched for it):
- *T-ID's printed output:* adding the fast runs moves g3\* from 0 to 0.36, g4 from 1.42 to 0.97, g5 from 1.03 to 0.69, the direction of E2.
- *Stresses:* HOM24, HOM20, Rogers & Moin u; b of HOM25 at S t 0, 2 and 4.
- *HOM25, pressure and dissipation:* the whole block at S t 2, and **the dissipation anisotropy at S t 4, which the first version of this page left out.** By hand from the block at S t 2: X = 0.28, Y = 2.17 (linear theory: 0.31, 2.15).
- *Brethouwer, R = 0:* its README prints the slow part at S t 12 (-0.142, 0.107, 0.116) and the first rapid value. **Also left out before.**
- *The rotation screen's check 3:* only the errors by rotation rate. SSG's rapid term without g1\* is within 0.02 on average in the shear component at R = 0, LRR's within 0.10; and the spread of its constant C5 solved state by state.
- `ideas/v2_triads.md`: ratios of the slow term's size between rotation rates.
- *From the judge and the coordinator, since:* b_11 at S t 12 in the two fast papers; T-ID passes from S t 4.5 on with one trend; HOM25's share of the misfit; HOM25's rapid 12 part at S t 0 (0.416).

**In the repository, not opened by me:** `turbmom_v2_requirements_rotation_table.log` (e87a352: b, slow and rapid parts of Brethouwer's runs at every station, R = 0 included), `turbmom_v2_requirements_hom25.log` (HOM25's slow part and removal rates), and R6 and R7 of `v2_requirements.md`. **What the last two report I now know from the ruling:** HOM25's slow term removes b_12 faster than the normal components and isn't aligned with b. That bears on A4 and A5, and the "loss of b_12" faults of the rehearsal have that form.
- *So Test 1 is not blind to the direction of the lump's fault,* only to its size and to the outcome of the reading.
- `judge/v2_tid_audit.md` is closed to me: it prints HOM25's columns at S t 8.

## 5. Not claimed
- That A1 or A2 caused the MISFIT, or is the only false assumption; that ε/k is cleared; that E3 rules out coefficients varying with P/ε or |b|; that linear stress models are dead; that a nonlinear or direction-carrying term would mend it.
- Any repair, constant or version. No rotating data, score or benchmark row is used.
- *Novelty:* **N1** by the prior-art report (`pressure_strain_high_shear_before.md`). Nearest: Speziale & Gatski 1994 (linear forms are justified only near equilibrium) and Fu & Huang 2009 (a term in b alone gives one path for all plane flows). E1 with E3, as a limit on constant sets in shear alone, was not found.

## 6. Added 2026-12-23, after the first version (e7733779). Corrected with the ruling
**The shear number is S k/ε in every history,** not S q²/ε. The exact energy balance, summed from S t 2 on, needs 0.97 to 1.03 times the loss used (`validation/turbmom_v2_shear_number_check.log`); a mix-up would give 2 or 0.5.
- HOM25's file prints 33.5 for a shear number at the start. That is S q²/ε. T-ID computed S k/ε from the stresses and dissipation (16.8) and is not affected.
- Brethouwer's A series has ε from this same balance, so there it is no independent check.
- **This answered most of Test 4 before it was allowed,** at the coordinator's request for the definition. *Corrected:* "A6 is not the fault" was too strong. The check starts at S t 2; see the record of Test 4.

**Prior art** (the prior-art agent's report, `pressure_strain_high_shear_before.md`; I haven't read the papers):
- *Known:* linear forms are justified only near equilibrium (Speziale & Gatski 1994). LRR and SSG give too little |b_12| at shear numbers 15 and 27 (Panda & Warrior 2017). **A pressure term built on b alone, of any degree, gives one path for all plane flows, while linear theory gives several** (Fu & Huang 2009). That is E4's point, so E4 isn't new.
- *Not found:* a proof that a linear form can't fit shear alone (E1 with E3), nor a test that attributes the miss at high shear to one term, which is Test 1.
- *A warning for Tests 1 and 2:* Speziale & Gatski call it ambiguous and misleading to split a model such as SSG into rapid and slow and test the parts. Here it bites in g1\* P b, which could belong to either. *Withdrawn:* running Test 1 both ways, which would have kept it from ever naming the rapid part. Its baseline now has g1\* = 0.
- Linear theory from that report, read by eye at S t 2: b_22 -0.16, b_12 near -0.17. Here: -0.171, -0.165.

## 7. Outcome of Tests 1 and 2 (2026-12-23; [audited](../judge/v2_swap_test_audit.md), upheld with limits)
Runner committed at 674f8c97 (10:40:24 UTC), Test 1's output at 862924aa (10:40:53), Test 2's at be8b7b64 (10:41:15). Each run once, output unedited: [Test 1](screens/swap_test1.txt), [Test 2](screens/swap_test2.txt). The start check passed; the clip never acted.

### Test 1: NOT DECIDED
| Paper | e0 | eR/e0 | eL/e0 | Name for the paper |
|---|---|---|---|---|
| HOM25 | 0.080 | 0.18 | 1.16 | rapid |
| Brethouwer, R = 0 | 0.039 | 0.65 | 1.97 | not decided |

"Not decided. The cause of the misfit is not identified. The test names a rapid fault of linear theory's full size in about 80% of made-up sets, one of half that size in about 17%, and never named a true lump fault. So this outcome clears nothing: not the rapid part, not the slow part, not the dissipation."

- *HOM25's own name may not be used as a finding.* In the rehearsals one paper alone was named wrongly in 21 to 31% of the sets where the papers differ, and these two papers do differ.
- *Brethouwer misses the floor by 0.001 (0.039 against 0.040).* That isn't what decides it: its eR/e0 of 0.65 misses the 0.5 line as well.
- **What decides it is series B at S t 10 and 12** (audit). There the run with the measured rapid part drifts off: b_22 by -0.066 and b_11 by +0.037 at S t 12. Series A stops at S t 8 and alone would read "rapid" (0.47), as would both series cut at S t 8 (0.48). *These variants were computed after the outcome; they show how close it was and don't change the reading.*
- SSG's linear part and LRR read "rapid" in both papers. **They have no vote:** they do so too often in made-up worlds without a rapid fault.
- My odds in the first version were 50% rapid, 45% not decided. The rule is not changed again and the test is not repeated.

### Test 2: HOLDS (a reading, not a blind test)
| Run | Y(2) | Y(8) | Ratio | Range |
|---|---|---|---|---|
| HOM25 | 2.19 | 0.68 | 3.24 | not digitised |
| Brethouwer A | 2.20 | 0.92 | 2.38 | 1.97 to 2.90 |
| Brethouwer B | 2.21 | 0.96 | 2.31 | 1.92 to 2.79 |

"'Holds' says that constant rapid coefficients with g1* ≥ 0 do not describe the rapid part of these fast runs from S t 2 to 8. It says nothing about slow runs, about A1 against A2, or about the cause of the MISFIT."

- Linear theory's ratio is 3.3 (section 2).
- It does not change how Test 1 is read (C6).
- *Seen in the runner check, before the run:* with constant coefficients Brethouwer's range crosses 1.1, so there "against" could hardly have been earned.

- *Where it stops* (audit): the drift belongs to the approach from isotropy. From S t 8 on Y is nearly flat, and one constant set fits each run's rapid part within about 0.006, though the two papers' sets differ. A coefficient that depends on b, on the history or on the eddies' direction would look the same here.
- *Inexact isn't the same as harmful* (audit): more than half of the miss of T-ID's set in the rapid part is its choice of constants, not constancy itself.

### The runner check
In it only 1 of 3 *noisy* made-up sets with a rapid fault read "rapid". I then added the clean known-fault files, before the runner was committed. **That check shows that the files are read correctly. It does not confirm the 80% of the rehearsal.** (The audit's own 80 noisy sets with the runner's constants gave 69.)

### What stands
- A rapid part **linear in b with constant coefficients and g1\* ≥ 0** does not describe these three fast runs from S t 2 to 8. In linear theory it is inexact too (section 2). For stress-only forms in general the support is theory alone (E4), not these runs.
- **That this caused T-ID's MISFIT is not shown, and no cause is identified.** The slow runs hold a large share of it.
- Nothing follows for slow runs, steady shear or wall flows.

*T-ID's Re_λ and early ε/k inputs:* two faults, verdict unchanged ([T-ID audit](../judge/v2_tid_audit.md), finding 4).
