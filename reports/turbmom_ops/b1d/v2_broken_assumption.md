# Which assumption broke in T-ID? What is proven, what is not, and how to tell

**Status:** paper, 2026-12-23, for the judge. No fit, no data file read by the script, no test below run. Algebra and linear theory: `validation/turbmom_v2_broken_assumption.py` / `.log`. T-ID's MISFIT ([page](v2_tid.md), section 10) is not audited yet.
Axes 1 stream, 2 gradient, 3 span; x = ε/(S k); time in S t.

## Answer
1. **One assumption is false, exactly:** that the rapid pressure follows from the stress alone. Two states with the same stress have different rapid pressure (section 2, E4).
2. **Its "constants" can't be constant.** For sheared isotropic turbulence, exact linear theory asks for g4 falling from 3.43 to 0.33 and g5 rising from 0 to 0.32 and falling again.
3. **No linear set has both the exact early growth and the measured steady shear.** Early growth needs g4 = 24/7; steady shear needs g4 below about 2.
4. **This does not show that it caused the MISFIT.** One *fixed* set can follow linear theory within 0.11 in every b and come within 1.3 spreads of steady shear. The false assumption may do little harm there.
5. **So I name a suspect, not a culprit.** Test 1 below decides whether it carries the misfit. *Two explanations this week failed because an identity was read as a cause; points 1 to 3 are such identities.*

## 1. The exact equation and what the form assumes
    k-normalised:  2 db/dt = P_ij + (rapid + slow pressure) - (dissipation tensor) - 2 (b + δ/3)(P - x)

Sizes: change of b when the fault is switched on, S k/ε 16 (fast) and 5 (slow), S t 2 to 8 (script, section 7).

| | Assumption | If false, the signature | Size: fast; slow |
|---|---|---|---|
| **A1** | rapid part linear in b, constants fixed | from late constants: b_33 too negative and b_11 too high at S t 2 to 4, gone by 8. **In fast and slow runs alike** | **0.08; 0.07** |
| **A2** | rapid part needs no eddy direction | as A1 along one history. Differs only between two histories that pass the same b | as A1 |
| **A3** | constants independent of S k/ε | a step between fast and slow runs; **no drift within a run** whose S k/ε is steady | not fixed by theory |
| **A4** | slow part linear in b, same rate everywhere | grows with x: mainly in slow runs, late, b_11 and b_22. Early: the exact slow part of a Gaussian start is zero, so the form damps too soon | 30% error: 0.03; 0.06 |
| **A5** | dissipation isotropic, or its anisotropy a fixed multiple of b | the same as A4 if it is such a multiple: then no fault at all. Otherwise unequal among components, grows with x | 0.3 g1 on b_12 alone: 0.01; 0.02 |
| **A6** | ε/k from the files is right | all components in proportion, as a wrong growth rate | 20% error: 0.01; 0.02 |
| **A7** | Reynolds trend: one shape, 1/Re_λ or its square | equal residuals at equal Re_λ, fast or slow | not fixed by theory |
| **A8** | errors as chosen, papers independent | residuals without a common sign between papers | - |

- **By size alone,** a fast run is hardly touched by A5 and A6, and by A4 only if the slow part is wrong by far more than 30%. That points to A1 to A3 *if* the misfit sits in the fast runs. Where it sits I have not looked.
- A slow run can carry any of A1 to A7.

## 2. Exact anchors
**E1. Early growth from isotropy** (linear theory, power series):

    b_12 = -(2/15) t + (4/225) t³      b_11 = (16/315) t²      b_22 = -(26/315) t²      b_33 = (2/63) t²

| Order | Fixes | Value | SSG; LRR |
|---|---|---|---|
| t | g3 | 0.8 | met |
| t², b_12 | g3\* | **0:** the exact b_12 is odd in t, and \|b\| puts a t² term in | 1.30; 0 |
| t², b_11 and b_22 | g4, g5 | **24/7 and 0** (on the exact-symmetry line) | 1.25, 0.40; 1.94, 1.16 |
| t³, b_12 | g1\* | -207/98 = -2.11 | 1.80; 0 |
| - | g1 | nothing: it multiplies x | |

- The t² terms of b_11 and b_22 hold at any S k/ε if the start is Gaussian: slow pressure and viscosity enter one order later. *Argued by order counting, not computed.* The g1\* value holds in the rapid limit only.
- **Where it holds is short:** at S t 1 linear theory already asks for g4 2.92 and g5 0.17.

**E2. The drift.** What the exact pressure asks for, with g1\* = 0:

| S t | 0 | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|---|
| g3\* | 0 | 0.57 | 0.78 | 1.11 | 1.23 | 1.17 |
| g4 | 3.43 | 2.92 | 2.15 | 1.26 | 0.65 | 0.33 |
| g5 | 0 | 0.17 | 0.31 | 0.29 | 0.18 | 0.10 |

Another g1\* doesn't stop it: with 1.8, g4 runs from 3.4 to -0.7 and g5 from 0 to -1.4. *Remarkable:* SSG's linear part (1.30, 1.25, 0.40) is close to the S t 4 column. That may be how it was tuned; I don't know.

**E3. Early growth and steady shear together: impossible.** In the steady state (2 - g4)/(2 - g5) = 3 (b_11 + b_22)/(b_11 - b_22), whatever g1, g1\*, g3\* and P/ε.
- E1 gives -0.71. The measured mean gives 0.45, and the spread of the sources allows -0.03 to 1.12.
- *With later constants it is nearly possible:* those of S t 6 (g3\* 1.21, g4 0.86, g5 0.23) with g1 = 5.2 come within 1.3 spreads of steady shear, and follow linear theory within 0.11 up to S t 12. (g1 was chosen on the mean steady state quoted on the map; an illustration, not a proposal.)

**E4. Same stress, different pressure.** Eddies that don't vary along the span, with isotropic stress: φ_12/(S k) = 2/3. Isotropic eddies: 2/5. So no function of b, linear or not, is right in general.

**E5. Realizability in plane shear.**
- v = 0 needs g1 ≥ 2; w = 0 also needs g1\* + g4 ≥ 0 in fast shear.
- Near v = 0, with stress of the usual sign, g4/3 - g5 - 2 g1\*/3 ≤ 0. SSG -1.18 and LRR -0.51 meet it. **The early anchors don't (+2.55):** a set that starts exactly right breaks down later.

## 3. Tests. Written with predictions, not run
Data: HOM25 prints rapid and slow pressure and the dissipation tensor at each S t. Brethouwer's R = 0 runs give rapid and slow pressure. Both are on the list; no rotating run is used.

**Test 1, the cause: swap one term at a time.** Integrate HOM25 with the constants T-ID printed for the whole list (a baseline only, since a misfit gives them no meaning), then with one modelled term replaced by the measured one: rapid (A1 to A3), slow (A4), dissipation tensor (A5). Repeat with SSG's linear part and with LRR. Brethouwer: rapid and slow only.

| Reading | When |
|---|---|
| **that term carries the misfit of the fast runs** | its swap at least halves the rms error of b, no other swap does, **for all three sets** and in both papers |
| not decided | anything else. Compensating errors between terms would show up here |

*Prediction:* rapid carries it, 50%; not decided, 45%; slow or dissipation, 5%.

**Test 2, A1 and A2 against A3: does it drift within one run?** No integration. At each time

    X = (φ_11 - φ_22)/(2 b_12) = g5 + g1* (b_11 - b_22),      Y = -1.5 φ_33/b_12 = g4 - 3 g1* b_33      (φ: rapid part over S k)

| Rival | Y from S t 2 to 8, S k/ε nearly steady (14 to 18) |
|---|---|
| constants, any g1\* ≥ 0; also A3 to A7 | does not fall while b_33 falls |
| A1, A2 as in linear theory | falls from about 2.2 to 0.7 |

*Holds for drift* if Y(2)/Y(8) ≥ 1.5 in HOM25 and both Brethouwer runs; *against* if ≤ 1.1 in all; otherwise undecided. *Prediction:* drift, 85%. **It shows that the constants drift, not that this caused the misfit.** That is Test 1's job.

**Test 3, A7:** T-ID's residuals of slow and fast runs at S t ≥ 6 and equal Re_λ (within 10%). If the trend is the fault they are equal within 0.02 in each component. *Prediction:* not equal, 80%.

**Test 4, A6:** d ln k/dt + 2 b_12 + x = 0 is exact. Integrate it over each history and compare with the printed k. The fault matters only if x is off by more than 20%. *Prediction:* within 20%, 90%.

**Test 5, A8:** the sign of the residuals of b_11, b_22, b_12 at S t ≥ 4 in HOM25 and Brethouwer. Chosen errors alone: signs agree by chance only. *Weak:* agreement supports any real fault.

**What the list can't separate: A1 from A2.** Both papers shear isotropic turbulence, so they pass each b once. E4 settles it in principle; how much it matters needs two histories that meet at the same b.

**Order:** 4 and 2 (minutes, no model), then 1, then 3 and 5. If Test 1 is not decided, the report is "the form is inexact in a known way; the cause of the misfit is not identified".

## 4. Seen before writing
- **T-ID's printed output,** with the fits beside it: adding the fast runs moves g3\* from 0 to 0.36, g4 from 1.42 to 0.97, g5 from 1.03 to 0.69. *That is the direction of E2. I noticed it before writing;* it is not evidence here, and no residual by run was looked at.
- HOM24 and HOM20 in full; Rogers & Moin u; b of HOM25 at S t 0, 2 and 4, close to linear theory.
- **HOM25 at S t 2 with its pressure terms.** From that printed block, by hand: X = 0.28 and Y = 2.17, against 0.31 and 2.15 in linear theory. *So Test 2's first point is known;* the later ones are not.
- The rotation screen's check 3: SSG's rapid term without g1\* is within 0.02 in the shear component of Brethouwer's R = 0. It speaks against a large error of A1 *in that component*.

## 5. Not claimed
- That A1 or A2 caused the MISFIT; that linear stress models are dead; that a nonlinear or direction-carrying term would mend it.
- Any repair, constant or version. No rotating data, score or benchmark row is used.
- *Novelty:* rapid-distortion results and the failure of stress-only rapid models are published (from memory: Reynolds & Kassinos; Cambon and co-workers). No search was made. E1's comparison order by order is textbook-like.

## 6. Added 2026-12-23, after the first version (e7733779). Text above unchanged
**The shear number is S k/ε in every history,** not S q²/ε. The exact energy balance, summed from S t 2 on, needs 0.97 to 1.03 times the loss used (`validation/turbmom_v2_shear_number_check.log`); a mix-up would give 2 or 0.5.
- HOM25's file prints 33.5 for a shear number at the start. That is S q²/ε. T-ID computed S k/ε from the stresses and dissipation (16.8) and is not affected.
- Brethouwer's A series has ε from this same balance, so there it is no independent check.
- **This answers most of Test 4 before it was allowed.** I ran it because the coordinator asked for the definition. Averaged over a run, x is right within about 3%. So A6 is not the fault, as a steady error; an error that averages out isn't excluded. Its prediction ("within 20%, 90%") no longer counts as blind.

**Prior art** (the prior-art agent's report, `pressure_strain_high_shear_before.md`; I haven't read the papers):
- *Known:* linear forms are justified only near equilibrium (Speziale & Gatski 1994). LRR and SSG give too little |b_12| at shear numbers 15 and 27 (Panda & Warrior 2017). **A pressure term built on b alone, of any degree, gives one path for all plane flows, while linear theory gives several** (Fu & Huang 2009). That is E4's point, so E4 isn't new.
- *Corrects E2's remark:* SSG's g4 and g5 came from a numerical optimisation in which rotating linear theory was used, so their closeness to the S t 4 column may be no accident.
- *Not found:* a proof that a linear form can't fit shear alone (E1 with E3), nor a test that attributes the miss at high shear to one term, which is Test 1.
- *A warning for Tests 1 and 2:* Speziale & Gatski call it ambiguous and misleading to split a model such as SSG into rapid and slow and test the parts. Here it bites in g1\* P b, which could belong to either. Test 2 allows for any g1\*. **Test 1 must be run both ways,** with that term in the rapid and in the slow part, and names a cause only if both agree.
- Linear theory from that report, read by eye at S t 2: b_22 -0.16, b_12 near -0.17. Here: -0.171, -0.165.
