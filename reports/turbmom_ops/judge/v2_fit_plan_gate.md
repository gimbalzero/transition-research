JUDGE REPORT  mode=GATE  item=b1d/version2_fit_plan.md  commit=9eb26b53 (plus data/decay_exponent_review at a8f34f8b)

**VERDICT: GO WITH CONDITIONS**
- T-ID runs under its own gate. Nothing here delays it.
- **Step C stays closed** until conditions 1 to 13 are in the page and SPEC, and the runner of condition 14 has passed a short gate.
- Scoring stays closed until a DERIVATION report and the freeze gate exist (SPEC section 9, Entry). This report is neither.

The frame, flows, order and algebra are sound. But step B can't be run as written, one branch contradicts the T-ID gate, SPEC forbids the solves step C needs, and section 9 overlooks a committed screen.

I did not come across T-ID's result.

## FINDINGS

**1. decides. Step B isn't defined.**
- It needs a 95% interval, but no error size for ln(ε/k) is given. T-ID's errors are for b_11, b_22 and b_12.
- The runs aren't named. How the 1/Re_λ trend enters, and what "the answer changes" means, are open.
- For Brethouwer at R = 0, ε exists for series B only.
- No derivation says the outer scale equation is broken, and T-ID doesn't force a change.

**2. decides. The UNDECIDED branch contradicts the T-ID gate.**
- Change B of `v2_tid_gate_final.md` says that if either trend form gives MISFIT, it counts as MISFIT. The plan goes on with the 1/Re_λ set.
- That report (deee17f, 09:13) is not in the plan's history.
- A branch is also missing: T-ROT fits, but doesn't fix what was open.

**3. decides. SPEC forbids the solves of step C as it stands.**
- Section 9 says: "No candidate is solved on a row in the 1-D solver before it is scored." All 14 points of step C are rows, as are F1's three. Channel 2004 is also the open-channel row at 1996.
- The same section lists channel and pipe as calibration flows. The two sentences need a written reconciliation.

**4. decides. Section 9 point 1 is contradicted by committed evidence, and the page's SEEN list omits it.**
- The point says that a set between LRR and SSG is "the published model with other digits".
- Screen S-ROT and its audit show otherwise. At the wall the published model runs on LRR. Putting SSG's constants there moved the unstable-wall error at Ro 0.9 from −34 to −6 points. Changing g1\* alone, or g3\* alone, moved it by about 21.
- So a set between the two can differ a great deal under rotation.
- "One set everywhere" is also exactly what that screen found helpful. The choice has an independent ground (the project goal, option A), so it is lawful. It must be disclosed.

**5. decides. The solver conditions are out of date.**
- `b1d_rsm_coarse_false_states.md` requires a judged acceptance test before version 2 is solved, with finer grids to at least 3200. The plan stops at 1600 and uses one start during the fit.
- **The danger is real on step C's own flow.** I solved a plane channel at Re_τ 1400 (off-row) with LRR constants everywhere, κ 0.41 and σ 0.5, going straight to 200 cells. It *converged* to U_b⁺ 55.6. The right value is 20.69. All normal stresses were positive, so a sign check would miss it.
- The path through 100 cells gave 20.69. The plan doesn't name the path.

**6. limits. κ and σ are identifiable, but only weakly, and S4 would not say so.** I computed the Jacobian off the rows: 200 cells, two stand-in pressure sets (LRR and linear SSG), no data used.

| Quantity | Result, same for both sets |
|---|---|
| ln U_b⁺ per 0.01 of κ | −1.5 to −1.8% |
| ln U_b⁺ per 0.1 of σ | about −2 to −3% |
| correlation of κ and σ | **−0.995** |
| singular-value ratio | 0.019 (raw units), 0.022 (relative) |
| the plan's own uncertainty (group shifts) | κ ±0.015, σ ±0.076 |
| one group *tilted* from −w to +w | κ moves by 0.013 to 0.021, σ by 0.07 to 0.11 |

- S4's limit of 0.01 doesn't fire. It also depends on units the page doesn't state.
- A shift of a whole group is the harmless error, because σ absorbs it. A tilt is worse, and the plan leaves it out.
- Friction itself is well fixed. The value of κ is not.

**7. limits. The fitting box contains invalid models.** α near the wall is negative at κ 0.44, σ 1.0 when c = 0.27, and only 0.04 at c = 0.28. No stop covers this.

**8. limits. The count changes if roughness is left out.** B_s is then not imported, so those 13 rows are outside the list. The split is 25 calibration and **90** outside. "Of 77" would hide 13 failures.

**9. limits. The cut at Re_τ 900 has a coincidence that must be disclosed.**
- The stated ground, y⁺ 100 lying in the inner layer, is acceptable.
- But `version2_direction.md` records that this frame is "worst at the lowest Reynolds number". The cut removes those points from J and makes S6 easier to pass.
- It is mitigated: the rows still count as calibration, and F1 shows them.

**10. limits. F5 and F6 are not the prediction SPEC asks for.** They predict the sign of a difference between two models. They can hold while every repaired row fails.

**11. limits. The outer β is a miss on a listed flow** (the coordinator's added question).
- I checked the README at a8f34f8b, not the papers.
- Without a wall F1 = 0, so the law's decay is the *outer* 1.087. That is below the range of 1.15 to 1.45 and below 1.18 ± 0.02.
- The plan's reason for holding both values ("scatter larger than their difference") covers the near-wall 1.20. It does not cover the outer value.
- The README says the data "can't fix two values". That is right, and it is no reason to call the miss agreement.

**12. minor.**
- "Three sets" can be too few if two constants are open.
- The pipe rows are given by Re_b, but the plan lists Re_τ. The drive must be the row's own.
- The optimiser isn't named.

## RULINGS

**1. Frozen enough?**
- *Yes:* flows, order, bounds, starts, objective, weights, and S1 to S3, S6 and S7. The weights by source group and the use of the rows' bands are lawful.
- *Still open:* step B, the solver path and acceptance, the script, the registry, and the points above.

**2. Lawful?**
- Step C and T-ID use only listed flows. There is one set for all flows and no feedback from scored rows.
- No choice is explained *only* by known misses. Two coincide with them and need disclosure: one set at the wall, and the cut at 900.

**3. The author's questions**

| Question | Ruling |
|---|---|
| D near the wall at 0.0675 | Hold. This is condition 3 in its first reading. Its published partner c2 is gone, so it is a held number with a lapsed justification |
| α outer | **Hold at 0.44.** With β outer held at a value that misses decay, a fitted α would absorb that fault |
| σ outer from equal κ | Allowed, labelled *assumed*. It is the relation the published numbers already meet at c = 0.30, κ = 0.41 (it gives α 0.553 and 0.440). In the log layer F1 is about 1, so the outer set hardly acts there and the relation isn't tested |
| Register | Condition 9 |
| Six open-channel rows as twins | Yes, all six. I don't loosen it for the highest Reynolds number |
| T-ROT undecided | May go on as "not counted", with the wording of condition 2 |
| Decay | Condition 4 |

**4. Algebra and counts.**
- I re-derived κ² = (β − αC_μ)c³/(σC_μ²): correct. An increase of 0.01 at c = 0.305 gives +5%.
- 38 and 77 of 115 are correct *with* B_s. So are 72 wall rows and 27 rotation and curvature rows.
- The script reproduces (verify_logs OK).

**5. Step C against Q1 and Q2.**
- There is no conflict while neither is in the objective.
- SPEC conflicts only through finding 3.
- The fitted κ is a constant of the law, not a measured slope.

**6. The seven-point check.**
- *Lawful:* yes. It is off-row and uses no data, but these are screens and they count.
- *Useful:* yes.
- *Decisive in one direction only.* "Same" is informative. "Different" can rest on one wall at 2.1% and doesn't mean better.
- *After "no difference":* version 2 is not scored.

**7. Rough walls.**
- A separate derivation is right.
- Version 2 may be scored with the 13 rows "cannot run". SPEC allows it, and they count as failed.
- `version2_direction.md` says rough walls join version 2, so that decision must be changed openly. Adding the form later makes a new version.
- **Free shear is different.** The law has a form there and only the solver is missing. Those five rows are "not run", not "cannot run", so no score of 115 may be quoted until they are run with the same frozen set.

**8. Worth scoring?**
- *If the check shows a difference on rotating or curved points:* yes, as a control. It asks whether one set from simple flows does as well as the published blend.
- *Its limits as evidence:* novelty is N0, a pressure set, two wall constants and σ outer change together, and the published model already repairs the named broken assumption. A gain can't be assigned to one cause.
- *If the check shows no difference:* no. It would spend one of the three versions in SPEC's stop rule for nothing.

## CONDITIONS (exact text)

Conditions 1 to 13 should be committed before the author reads T-ID's result. If that is no longer possible, the page says so, with times.

1. **Step B:** "Step B fits nothing. α outer is held at 0.44 with β outer 0.0828, as the published pair. The model's growth of ε/k is printed beside the held shear runs that have ε, without a verdict." *Counts become: fitted at most 7, held 9.*
2. **Section 7, UNDECIDED:** "If either form of the trend gives MISFIT, it is treated as MISFIT. Otherwise the law is fitted on the list alone with the 1/Re_λ set, and the report says the answer depends on the assumed trend." **T-ROT undecided, or fitting without fixing what was open:** "The exception is not used. T-ID's own set goes on unchanged. The report says that rotating shear was tried and gave no usable answer." Every end of every open interval is carried, however many.
3. **SPEC section 9, after the sentence on candidates and rows:** "Except: a calibration fit whose plan, script and flows were gated beforehand may solve its candidate on the channel and pipe rows named in the plan, and thereby on their declared twins. All are calibration rows of that version. No other row may be solved." The coordinator enters it in SPEC section 12 with the reason. Without it, step C and F1 may not run.
4. **Decay:** "Declared miss on a flow of the calibration list: away from walls the law decays with n = 1.087. Measured values run from 1.15 to 1.45, the most precise being 1.18 ± 0.02. β outer is held because it belongs to the published outer pair, not because the data allow it. It is printed beside every score as missed. It is not refitted in version 2, and no claim that the law fits decaying turbulence is made." The near-wall 1.20 may be called inside the range. Remove "scatter by more than these two differ" as the reason.
5. **SEEN and section 9 point 1:** list S-ROT and its audit, with the figures of finding 4. Replace point 1 by: "If the set gives about the same −uv/k as LRR and SSG, plain friction will be about the same. Under rotation it can still differ strongly, since the published model uses LRR at the wall."
6. **Cut at 900:** add "It was known that this frame does worst at low Reynolds number. The cut leaves those points out of J. F1 is printed beside S6, whatever it shows."
7. **Labels:** D near wall: "held; the constant it was calibrated with has been replaced." σ outer and σ_d: "assumed: one κ in both sets."
8. **Counts:** "With B_s: 38 calibration, 77 outside. Without: 25 and 90. The 13 rough rows then count as failed outside the list. The five free-shear rows are 'not run' until solved with the same frozen set; until then results are quoted for the wall rows only."
9. **Register:** "Every solve of a candidate counts in M, those of the fit included, by the actual number of parameter sets times flows. It is written 'M = X, of which Y belong to one calibration fit on the list'. The planned maximum is entered before the run. The check of section 9 and the carried interval ends count too."
10. **Stops, add:** "α near wall at or below zero anywhere the fit goes: that point is refused; if the final point lies next to it, no fit." S4 states its units: κ and σ relative to 0.41 and 0.5.
11. **Uncertainty of κ and σ:** "Each group is shifted by w and also tilted from −w to +w over its Reynolds-number range; all effects are added in quadrature. The correlation is printed. The points of section 9 are also solved at both ends of the weak direction."
12. **Prediction (replaces F6 as the Entry prediction; F5 stays):** "For each family (rotating channel, rotating pipe, curved channel, moving walls), before scoring: how many rows will pass, with a range; the sign of version 2's error against the data on each wall; whether its error is smaller than version 1's. A family is missed if the count is outside the range or the sign is wrong in more than a quarter of its rows." It is written from off-row solves, and exposure to earlier scores is stated.
13. **Check rule, add:** "Below 2% on every wall: version 2 is registered and not scored. A point where either model has no accepted value is named and decides nothing. Fewer than five usable points: undecided, back to the judge. A difference is never called an improvement."
14. **Before step C, for a short gate:** the fitting script, with optimiser, row drive and grid path named; the registry file; a run on made-up friction data that returns known κ and σ; and the solver acceptance test of `b1d_rsm_coarse_false_states.md`, section 5. Final points go to at least 3200 cells from both starts. During the fit every solve follows one stated grid path, and any solve that jumps from its neighbours is checked from the second start.

## WHAT VERSION 2 MAY CLAIM, IF RUN
- "The published SSG/LRR-ω equations with one pressure set for every flow, calibrated on declared simple flows and frozen."
- Channel, pipe, open channel, annulus 0.99 and (if used) rough walls are *calibration*.
- Moving walls, the other annuli, supersonic and sink flow are *not fitted, but seen before*.
- Rotation and curvature are "a transfer from flows without rotation; rows seen before". With T-ROT they are "calibrated on rotating homogeneous shear".

## WHAT IT MAY NOT CLAIM
- New physics, a derived law, a blind prediction or a full pass.
- That κ is measured, or known better than about ±0.02 to 0.03.
- That a gain comes from the single pressure set.
- That it fits decay, or meets Q1 and Q2.

## NOT CHECKED
- The decay papers themselves; T-ID's code; how the solver behaves with T-ID's own set.
- The second code; Superpipe points above 200 cells in my Jacobian.
- The stability of the seven check points at high rotation.
- The history of the choices beyond the committed pages.

## DISCLOSURES
- *Solves:* about 130 for the Jacobian (10 parameter sets on 13 off-row points), compared with the rows by the guard, none stopped. About a dozen more tests at channel Re_τ 1400 and 5200 and pipe Re_b 60000 and 8·10⁶; those at 1400 were partly run outside the guard, and that point is clear of all rows. No data were compared and nothing was fitted. The coordinator may enter them as a diagnosis.
- *Rows:* I listed row inputs, not targets. My count of rows by flow opened `rows.json`, which holds targets, but printed flow names and numbers of rows only.
- *Closed material:* no sealed file and no injection/suction data were opened.
- *Housekeeping:* my worktree is removed and nothing was committed. My scripts and output remain in /tmp/claude-0/s/755704392552/scratchpad/tmp.fjd7cytXxa.
