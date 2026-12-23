JUDGE REPORT  mode=GATE (direction, and change to a frozen rule)  item=version2_direction.md, sixth decision  commit=6b34f07

**VERDICT: REFUSED. NOT TESTABLE as written; no plan page.**
The proposal is the option already ruled barred (all runs fitted, misfit declared), plus removal of a condition whose test has just failed. The broken assumption it names is contradicted by its own screen.

## 1. The calibration list
- `decides` **The stated reason is wrong.** "Nothing on it fixes how the pressure term answers rotation":
  - All five constants act in plain shear, so the list constrains them.
  - With made-up data from one true law, a gap of 0.35 never occurred in 96 sets (`judge/v2_stress_plan.md`). The gap goes with the misfit, not with a missing flow.
  - My own algebra gives the same ratios: 1.86 and 1.51 (LRR 1.19, SSG linear 1.47).
  - A rotating flow doesn't remove a misfit found without rotation.
- `decides` **It breaks a promise to the reader.**
  - SPEC section 12 records the exception as made "before the test it depends on".
  - T-ID then said: "The exception in SPEC section 9 may not be used." Its audit says it "stays shut".
  - The options gate warned that deciding this after T-ID's result "would look like a rescue".
- **Choosing on the test?** Not on a scored target. It is choosing by a known outcome: T-ID and the rotating-shear errors of published sets (S-ROT, check 3) have been seen.
- `limits` **T-ROT's safeguards disappear unmentioned:** χ²/dof at most 1.3, plain shear not made worse by more than 11.07, and an error limit at each rate. Its author gave 80% odds that no single set fits.
- **Authority:** within the coordinator's, if judged, written down and reported. It isn't a goal change, so it isn't reserved for the owner. Authority doesn't supply the missing reason.
- **What is lost:**
  - For that version, conditions 2 and 3 as tests, and any claim to predict rotation from flows without it.
  - Nothing physical is lost for good. A later version can leave the flow out, but the data are already seen, and the sealed set has no rotation.

## 2. "One pressure set everywhere"
- `decides` **The screen contradicts it as the cause.**
  - P-LRR *is* one set everywhere. It moved the error by 0.0 points (-34.0 to -34.0). Only putting SSG's values at the wall moved it.
  - The audit printed the blend function: at least 0.998 at Ro 0.45 and 0.9. It forbids saying that blending is the cause.
- `decides` **The list doesn't supply the values that helped.** g1\* alone (0 to 1.80) moved the error by about 22 points. T-ID's whole-list fit gives g1\* = 0, with an upper end of 0.16. The improvement can't be expected to carry over.
- `limits` **Not one assumption.** Pressure set, two wall constants and σ outer change together, and the blend stays for the other constants. It is also an assumption of the published model, not of version 1, which is what SPEC's Entry is about.
- `limits` **Plain channel.** SSG values at the wall raised the unrotated error from +2.0 to +5.2%. κ and σ must then be refitted. Friction can be recovered that way, but only as calibration.
- `limits` **Pipe.** The same swap left N = 1 at -42.6 against -40.3.
- One set everywhere is lawful as a *design choice*. It isn't a named broken assumption.
- The proposal's quoted figure (-34 to -6) is correct, but it leaves out P-LRR, the pipe and the plain channel.

## 3. A common model error
- **Sound in principle.** An estimated discrepancy term is ordinary practice.
- `decides` **Not sound as described:**
  - The misfit isn't common. It sits in the fast runs, HOM25 and the first shear times. A common error spreads it over the runs that fit.
  - It can hide the misfit. All errors × 1.09 passes χ², while the slow-run penalty needs 1.6 to 1.8.
  - An error in stress ratios at Re_λ 10 to 85 has no stated route to wall friction.
  - A model error doesn't cure a constant ending on its bound.
- **To be fixed beforehand in any such treatment:**
  - its form, and whether it depends on shear number, time or rotation;
  - its estimator and an upper limit on its size;
  - the misfit printed run by run with the original errors;
  - constants on bounds counted as "no fit";
  - a check on made-up data that two laws are still detected;
  - the route to friction, and a maximum useful width.
- `decides` **The interval may never replace SPEC's limits** (0.5% rotating channel, 1 to 1.46% pipe, 1% curved). Published sets differ by 28 points at one off-row case. An interval of that order would exclude almost nothing. Rule 8 also keeps the two apart.

## 4. Lifting S1 and S3
**An excuse, not a new reason.**
- `decides` S1 (misfit: stop) didn't only protect a claim that one law is exact. The fit plan says: "A judged derivation names the broken assumption." That is research rule 6, and it is unmet.
- `decides` S3 (a fitted number on a bound) protects against a fit that isn't determined. Giving up exactness doesn't touch it.
- The claim was given up after it failed. The two reopening conditions, a judged derivation or a new source, are both unmet. Brethouwer's rotating runs were already held, read and used.

## 5. A real prediction?
- **Failable: yes, in principle,** as signed friction values frozen before scoring. **Blind: no.** The constants would not be fitted to the 27 rows, but "have seen nothing" is too strong: the form was suggested by a rotating-channel screen, and the counts are known.
- `decides` **No prediction, success line, comparison with the published constants, or date is stated.** The fifth decision had the last three.
- **Pass:** a transfer consistent with this set. It would not credit the single set, or show new physics. SSG's rapid terms were already partly fitted to rotating shear, and the published model passes 1 of the 27 (curved).
- **Fail:** close to expected. It couldn't tell pressure set, wall treatment, diffusion, scale equation and compromise fit apart.

## 6. Going in a circle?
**Yes.** The ruling on the fifth decision's plan called this option B: honest as a choice of data, still barred, "lifting a stop after it fired needs a new reason, and none is given". The fifth decision's outcome then said the cause must be found first. Six minutes later the sixth drops that test and returns to B. The new parts are the opened exception and the error term. Neither names what broke.

Declining the costly test is reasonable (its designer gives 0.15 odds of reopening a refit). Not running it doesn't answer its question.

## 7. Ruling
| Part | Ruling |
|---|---|
| Dropping the condition on rotating shear | Refused. SPEC stays as it is; no wording offered |
| One pressure set | Allowed as a design choice; refused as the broken assumption |
| Fitting all runs | Honest as a choice of data; barred while S1 and S3 stand |
| Common model error | Refused as described |
| Lifting S1 and S3 | Refused |

No smaller form passes: each part that would permit a fit fails by itself.

**MAY CLAIM:** no refit of this linear form on this list is admissible now; the cause of the misfit is open.

**MAY NOT CLAIM:** that stress transport is refuted; that the 27 rows are out of reach; that the list can't fix the response to rotation; that no version 2 of *any* kind is possible. "No admissible version 2 is in sight" is the coordinator's assessment. This report supports it for this refit only.

The proposal's own "Against it" paragraph is candid, but omits P-LRR and T-ROT's dropped limits.

## NOT CHECKED
- The source papers and the digitised rotating data. I fitted nothing and compared no model with those data.
- T-ID, S-ROT and the made-up-data runs were not rerun; I rely on their committed outputs and audits.
- How wide a friction interval would really be. No flow was solved.
- Whether another kind of version 2 is admissible.
- `judge/v2_tid_gate.md` and `v2_tid_gate_final.md`, except as quoted elsewhere; `what_a_rule_needs.md` only in part.

**Disclosures:** I saw the family table, the limits in `bands.md` and the known results quoted in SPEC section 9. No scores, sealed, injection, stationary-shear or pilot files were opened. Nothing was committed. My algebra: /tmp/claude-0/s/755704392552/scratchpad/tmp.Ietaw2aAYw/a.py
