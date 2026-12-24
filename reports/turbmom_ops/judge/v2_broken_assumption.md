JUDGE REPORT  mode=DERIVATION + GATE (section 3)  item=b1d/v2_broken_assumption.md  commit=d1032a5b (text above section 6 confirmed identical to e773377)

**VERDICT, derivation: SOUND WITH LIMITS.** The algebra and the drift table are right. Three statements go further than what is shown, and section 4 leaves out committed evidence.

**VERDICT, tests**

| Test | Ruling |
|---|---|
| 1 | **NO GO**, as written and with section 6's "both ways" |
| 2 | **GO WITH CONDITIONS**, as a reading, not a blind test |
| 3 | **NO GO** |
| 4 | **NO GO** as a test: already answered. It may be recorded with the text below |
| 5 | **NO GO** as a test. The signs may be printed without a reading |

I ran `verify_logs` on both scripts: OK. I also wrote my own linear-theory solver (different grid and integrator, optional viscosity) and a made-up rehearsal of Test 1.

## FINDINGS

**1. (decides Test 1) "Both ways" makes the test unable to name the rapid term.**
- With g1\* P b counted as slow, swapping in the measured rapid part leaves SSG's 1.8 P b on top of it.
- In a made-up world where the rapid constants drift as in E2, that swap leaves 0.80 to 0.84 of SSG's error. The line is 0.5.
- Frozen reading (all three sets, both ways, every fast run): rapid named without noise: no. Named with noise: 0 of 6.
- T-ID's set (both trend forms) and LRR have g1\* = 0, so "both ways" changes nothing for them.

**2. (decides Test 1) SSG and LRR do not corroborate; they can name a false culprit.** Neither was fitted to this list, so their swaps show their own errors.
- Made-up fault only in the slow rate of b_12, fast runs: LRR names rapid in all three runs (error ratios 0.43, 0.32, 0.38).
- Made-up fault only in the slow rate, larger in fast runs: SSG with g1\* in the slow part names rapid in all three (0.22, 0.41, 0.31).
- g1 is 3.53, 3.40 and 3.60. With g1\* P b counted as rapid, the three swapped-rapid runs are nearly the same run.
- The three-set rule blocks these false names, but only by returning "not decided".

**3. (decides Test 1) The swaps are not defined.**
- g1 lumps the slow part and uneven dissipation (`v2_tid.md`, section 2). Swapping the slow part alone drops the dissipation part. Swapping the dissipation tensor alone counts it twice.
- With a purely slow made-up fault and T-ID's fitted set, HOM25-like: slow 0.50, dissipation 0.18, both together 0.80.
- The dissipation row can never be earned: it needs both papers, and Brethouwer has no dissipation tensor.
- Also open:
  - which printed T-ID set (1/Re_λ or its square);
  - with or without the fitted trend;
  - which components and times enter the rms, pooled or per run;
  - interpolation between stations;
  - what happens when the baseline error is small.

**4. (decides Test 1) Sampling every 2 shear times costs accuracy.** With the exact rapid term sampled that way, linear theory's b comes back with rms error 0.011 and maximum 0.032 (monotone cubic); linear interpolation gives 0.017 and 0.047. "Halving" means nothing when the baseline rms is about 0.03 or less.

**5. (limits) "Same culprit in both papers" is fair only for a claim about fast shear in general.**
- I confirmed b_11 at S t 12: 0.484 (HOM25) and 0.334 (Brethouwer B). At S t 4 they are 0.276 and 0.251 to 0.254.
- The papers part late, by several times the chosen scatter. A culprit in one paper only must be reported as that paper's. Failure in the other is not evidence against it.

**6. (decides whether Test 2 is blind) Section 4's list is incomplete.** Committed the day before this page:
- `turbmom_v2_requirements_rotation_table.log` (e87a352) tabulates b, slow and rapid for the rotating-shear runs at every station, R = 0 included. That is the Brethouwer half of Test 2.
- The rotation screen's check 3 solved Brethouwer's states one by one for the rapid constants, S t ≥ 4.
- `turbmom_v2_requirements_hom25.log` (a1a2b3e, f64bf41) tabulates HOM25's slow part and removal rates, S t 2 to 16.
- R6 and R7 in `v2_requirements.md` already report that the slow term in HOM25 removes b_12 faster than the normal components and is not aligned with b. That bears directly on A4 and A5, and the page does not mention it.
- I do not say the author looked. "The later ones are not [known]" cannot be claimed for the repository.

**7. (limits) "One assumption is false, exactly" undercounts.** The lumped slow and dissipation term also fails exactly at onset (finding 8). The rapid part is one exactly false assumption, not the only one.

**8. (limits) E1's rows for g3\* and g1 hold only as x → 0.**
- With viscosity and a Gaussian start, the exact b_12 has a t² term, −x/30. I confirmed it numerically at x = 0.06, 0.4 and 1, for two spectra.
- Matching it needs g3\* = √2 x (1 − g1). So g3\* = 0 at every x needs g1 = 1, and "g1: nothing" is wrong at first order in x.

**9. (limits) Section 6's "A6 is not the fault" does not follow.** The check starts at S t 2. With T-ID's own interpolation I get needed over used, from S t 0 to 2:

| Run | Ratio |
|---|---|
| Rogers & Moin u | 1.16 |
| Rogers & Moin w | 1.09 |
| Rogers & Moin x | 1.31 |
| HOM24 | 1.03 |

- Run x passes the page's own 20% line there, in slow runs, where x matters most.
- HOM20 is not in the check, and its ε comes from the energy balance, so it could not test it.

**10. (decides Test 3) The 0.02 line rejects a true "Reynolds trend only" world.**
- With the page's own error sizes, two papers under one law agree within 0.02 in all three components 8% of the time.
- Pairs within 10% in Re_λ: Brethouwer A and B have one each with Rogers & Moin u and x, none with HOM24.
- With HOM24's Re_λ corrected (factor 1.43), its pairs go from 0 to 2 and 4 with Brethouwer, and from 5 to 11 with HOM25.
- Brethouwer's Re_λ is itself an estimate.

**11. (decides Test 5)** No pass line and no chance level. The signs are correlated in time and between b_11 and b_22, so there are at most about three independent signs per paper.

**12. (limits) Rivals missing from A1 to A8:**
- differences between sources that b, x and Re_λ do not carry (start spectrum, box, single realisation). Finding 5 makes this a leading rival;
- ε/k interpolation in S t 0 to 2;
- the wrong HOM24 Re_λ inside A7;
- the chosen error model, which A8 reduces to a sign. You report that without HOM25 the result sits on both limits;
- a joint fit moving a slow-run fault into the rapid constants.

"In fast and slow runs alike" for A1 is assumed: linear theory does not govern the slow runs. The sizes hold for one base set and chosen faults (30%, 0.3 g1, 20%). Leaving out triple transport is right.

## EXACT CLAIMS

| Claim | Result |
|---|---|
| E1, t² in b_11 and b_22 | **Correct, and stronger than argued.** At first order from any isotropic start, slow pressure and uneven dissipation can only be proportional to the strain, so they reach only b_12. No Gaussian start is needed. My viscous runs give 16/315 and −26/315 within 0.0001 for x up to 1. |
| Real starts | HOM25's start is not exactly isotropic (b up to 0.005, 1000 steps already taken) and its next station is S t 2. The anchors constrain the form, not anything visible in these data. |
| E2 | Reproduced to S t 8. At S t 16 my coarser grid gives 1.10, 0.31, 0.15 against 1.17, 0.33, 0.10. The drift holds for **any** constant g1\*: b_33 is zero at S t 0 and again near 3.7, where Y is 3.43 and about 1.4. |
| E3 | Ratio (2−g4)/(2−g5) confirmed symbolically. A different g1\*, g3\* or g1 does not escape. Coefficients g4 and g5 that depend on P/ε or on \|b\| **do** escape: P/ε and b start at zero and end finite. The seven sources give 0.33 to 0.65 one by one, far from −0.71. The page's −0.03 to 1.12 is wider than needed. |
| E4 | Confirmed: 2/3 against 2/5. Known (Fu & Huang). |
| E5 | Confirmed. |

**"Answer":** 1 follows with finding 7. 2 follows for linear theory only. 3 follows for constant g4 and g5 (with g5 < 2). 4 follows as an illustration at P/ε 1.56. 5 keeps "false" apart from "cause" properly, but "Test 1 decides" is not true of this Test 1.

## DATA
- **HOM25** has nine stations (S t 0 to 16), each with six entries of stress, rapid, slow and dissipation. At S t 0, dR/dt = P + rapid + slow − D closes to rounding. Rapid_12 over S k is 0.416 (exact 0.4). S is 10 and S k/ε is 16.8, so the page's normalisation is right. The committed HOM25 log also reports a closed budget.
- **Brethouwer R = 0** has rapid and slow over S k: A to S t 8, B to 12. File axes are 1 stream, 2 span, 3 gradient, so φ_33 of Test 2 is −(rapid11 + rapid33), which carries two reading errors.

## CONDITIONS (exact text)

**Test 2.** Thresholds separate at the usual reading error: at 0.002, a true ratio of 1.0 reads 0.95 to 1.05, one of 1.3 reads 1.23 to 1.38, and linear theory reads 2.9 to 3.8. At 0.01 a true 1.3 passes 1.5 in 21% of cases.
> "Test 2 is a reading, not a blind test. Brethouwer's rapid part at R = 0 was tabulated in this repository on 2026-12-22 (e87a352) and used in the rotation screen; HOM25's Y(2) = 2.17 was known, so there the reading is only whether Y(8) is at most 1.45. The 85% is not scored as a prediction. Y uses −(rapid11 + rapid33) of Brethouwer's file. The ratio is printed for each run with the range from a reading error of 0.004 on every digitised value; a run whose range crosses 1.5 or 1.1 counts as undecided. 'Holds' says that constant rapid coefficients with g1* ≥ 0 do not describe the rapid part of these fast runs from S t 2 to 8. It says nothing about slow runs, about A1 against A2, or about the cause of the MISFIT."

> "Test 2 is run only after Test 1's revised text is committed. If it is run earlier, Test 1 may not be called blind for the rapid part."

**Test 4, record only:**
> "From S t 2 on, the loss used is right within 3% on average in HOM24, Rogers & Moin, HOM25 and Brethouwer B. Brethouwer A and HOM20 take ε from the balance and are no check. Between S t 0 and 2, Rogers & Moin's interpolated loss is too small by 9 to 31%. A6 is not excluded there."

**Test 1, before it comes back to the gate, the page must:**
1. define each swap against the lumped g1, and drop any outcome that cannot be earned;
2. fix every fork in finding 3;
3. give SSG and LRR no vote;
4. state a baseline rms below which the answer is "not decided";
5. read each paper separately;
6. list finding 6's evidence as seen;
7. show a committed rehearsal of the complete reading on made-up data, sampled every 2 shear times with the page's errors: no fault, a rapid fault, a slow fault in fast runs only, a slow fault in all runs, and a difference between papers. It must return the right name, and give the false-name rate.

## ORDER
Correct the page. Revise, rehearse and re-gate Test 1. Then Test 2, then Test 1. Tests 3 and 5 not at all as written.

**MAY CLAIM:** a stress-only rapid term with constant coefficients is inexact, in a known way; no constant g4 and g5 meet both exact onset and measured steady shear; the cause of the misfit is not identified.

**MAY NOT CLAIM:** that this caused the MISFIT; that it is the only false assumption; that ε/k is cleared; that E3 rules out coefficients varying with P/ε or |b|; that Tests 2 or 4 were blind.

## DISCLOSURES
- Brethouwer's README prints the slow part at R = 0, S t 12 as a check on the reading, so I saw those three numbers. I also saw the page's own X and Y at S t 2.
- I searched other files with decimals masked and saw no other pressure or dissipation value beyond S t 0.
- My pair count and the S t 0 to 2 balance read HOM25's dissipation through its trace inside the loader; I did not print it.
- I computed the S t 0 to 2 balance above, so it is now known.
- I did not open `judge/v2_tid_audit.md`.

## NOT CHECKED
- Tests 1, 2, 3 and 5 on real data; no T-ID residual was looked at.
- Whether the author had seen the logs in finding 6.
- Your audit facts on scoring without HOM25 and from S t 4.5, and the origin of the HOM24 velocity factor (I used your 48.8 and 34.1).
- The papers behind the prior-art report; whether HOM25's box limits its late times.
- My rehearsal's fault sizes and 40% dissipation share are my own choices. Its rates are indicative; finding 1 does not depend on them, since it follows from the leftover 1.8 P b.

Nothing was committed. My worktree and directory are removed.
