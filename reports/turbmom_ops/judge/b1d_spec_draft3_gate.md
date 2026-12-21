# Judge GATE: 1-D benchmark SPEC draft 3

JUDGE REPORT  mode=GATE  item=reports/turbmom_ops/b1d/SPEC.md (draft 3)  commit=8360cc8

VERDICT: **NOT FROZEN** (mode wording: NOT TESTABLE as written)

One-sentence reason: six of the seven earlier must-fix items are closed and the corrected centres reproduce from the data. The new band rule w_c, however, is not applied as SPEC states it (four rows), the disclosure of known results is out of date, and the owner's decision on the bands is still open.

Paths are relative to /tmp/claude-0/s/755704392552/scratchpad/b1d_spec3/.

## FINDINGS (most serious first)

**1. w_c leaves out the source's largest disagreement (KKH moving wall, CP2 and CP3).**
- SPEC section 5 says that if a source's own numbers disagree by more than the band, "the band widens to that disagreement". It then gives "up to 0.9%".
- `kkh_closure` (tools/b1d_rows.py:405-415) says it compares "this wall" with the force balance and, for the moving wall, the slope. The code uses the force balance for the fixed wall only. Neither SPEC nor the targets log says the moving-wall balance was dropped.
- I computed that route:

| Case | Printed moving Re_τ | From the force balance and fixed wall | Difference | w in rows.json |
|---|---|---|---|---|
| CP1 | 79 | 78.86 | −0.2% | 0.50% |
| CP2 | 49 | 53.13 | **+8.4%** | 0.92% |
| CP3 | 17.7 | 14.97 | **−15.4%** | 0.68% |

- This route is ill-conditioned. Rounding of the printed P (1.33e-3) is just enough to explain CP3. It does not explain CP2: P = 1.855e-3 still gives 52.5. The data README calls CP2 "the least converged case", with total stress linear only to 2%.
- Consequence for CP2: any model obeys the force balance exactly. A model that hits the fixed-wall centre (152) must give 53.1 on the moving wall and fail. Both rows can pass only if the fixed wall lands between +0.81% and +0.91%.
- Fork: reading A (SPEC text) gives w = 8.4% and 15.4%. Reading B (the code) gives 0.9% and 0.7%. The committed SU2 values on CP2 moving are k-ω +10.3% (falling with grid) and SST +9.6%, so the reading could decide a verdict.

**2. Supersonic channel CH3 disagrees with its own wall stress by more than its 1% band (1 row).**
- The new centre (0.0070014) is the correct integral of the profile in its printed wall units.
- The same profile's total stress, μ⁺dU⁺/dy⁺ + ρ⁺uv⁺, exceeds 1 − y/h by 2-4% over 0.08 < y/h < 0.55. A least-squares fit gives a wall stress of 1.023.
- The first grid point has U⁺/y⁺ = 1.014. It should be just below 1, because viscosity rises away from the wall.
- The README's "within 0.01" does not hold for this file. I find a maximum deviation of 0.036.
- By SPEC's own rule this row needs w_c > 1%. The code gives 0.
- The targets script calls the supersonic channel check "a reproduction, not a second route". It uses wall slopes for other flows but not here.
- CH15A, B and C have fitted wall stresses within 0.7% of 1, inside the band.

**3. Section 9 is no longer accurate on what was known, and one correction moves a known result.**
- "Supersonic SU2 values ... not committed" is false at this commit. a0a6629 (20:24:48, branch `claude/b1d-su2-f1f2f6`) committed all 21, about three minutes before the corrections in efecc12 (20:27:50).
- I scored the committed finest-grid SU2 values against the old and new centres of the changed F2, F6 and open-channel rows. Two cross into the band:
  - open channel 994, k-ω: −0.81% (outside) becomes −0.12% (inside);
  - supersonic channel CH15B, S-A: +29.7% becomes +0.93% (inside).
- The disclosed SU2 counts use the old centres. With the new one, k-ω "inside but not settled" goes from 11 to 12. Neither shift is stated.
- Both corrections stand on the data alone. I see no sign they were chosen for the outcome. The fault is the missing disclosure.

**4. The bands are still open (section 11 item 3).** SPEC section 5 freezes centres and bands only "with the owner's decision ... recorded". It is not recorded.

**5. The number of centres with no second route is understated.**
- SPEC section 11 item 5 says 25. By the script's own text, the four supersonic channel centres are reproductions and the two ΔU⁺ centres are only read against a different definition.
- The 11 channel and Couette rows get only a wall-slope check, which does not test U_b⁺ or C_f.
- The three widened KKH rows cannot be flagged, because w_c comes from the same formula.
- The rotating-pipe check is an identity between columns of one file. I integrated those five profiles and they agree within 0.005%, so the rows are sound.

**6. Minor points, none blocking.**
- Section 3 says all 108 rows "were frozen with limits by the judge". That is not true of the 13 changed rows.
- `rows.json` still names design 93ff30f as its rule, and the script's band rule at line 15 omits w_c.
- Injection: the input V/U_m = 0.0034 is rounded. The row's v0/u_τ = 0.05 gives 0.00344, 1.3% higher. The input line settles which to use.
- ΔU⁺: SPEC does not say whether the model's half-height is H or H − d. I get a shift of 0.05-0.07 against a 0.3 band.
- No status is named for one start turbulent and the other failing to converge.

## Previous must-fix items

| # | Item | Status |
|---|---|---|
| 1 | Supersonic channel C_f | **Closed** on definition and centres; CH3's band remains (finding 2) |
| 2 | Supersonic Re_b | **Closed**; one definition, my integrals match all seven inputs |
| 3 | ΔU⁺ | **Closed**; my interpolation gives 7.97 and 8.89 against 7.99 and 8.90 |
| 4 | Owner decision on bands | **Open** |
| 5 | Sink-flow free stream | **Closed**; what is held, what is reduced, the edge and a stop are all stated |
| 6 | Laminar and two-start rule | **Closed**, apart from the small gap in finding 6 |
| 7 | Kept clauses, Yang labels, klim, F5 entry | **Closed** |

The text corrections were made: Sutherland fit, source of Pr, basis of the SU2 counts, version string.

## The 13 changed rows

| Rows | Ruling |
|---|---|
| Supersonic channel, 4 | Centres correct from the profile; CH3's band not supported |
| Supersonic pipe, 3 (inputs) | Correct |
| Open channel 994 | Correct; the profile agrees with the nominal Re_b = 20000 |
| Rough channel, 2 | Correct |
| KKH bands, 3 | CP2 fixed follows the stated route; CP2 moving and CP3 moving do not follow the stated rule |

## What can be frozen now
- **Definitions, inputs and centres: 104 rows are ready.** These are all rows except KKH CP2 (fixed and moving), KKH CP3 moving, and supersonic CH3.
- **Bands: none.** All 108 wait for the owner's decision, so no row can be scored yet.
- **Same verdicts from two people?** On the 104 rows I found no fork that I expect to change a verdict once the bands are set. On the other four, yes, they could differ.
- F7 and transitional roughness do not block interim "wall-bounded 1-D" scoring.

## MUST FIX BEFORE FREEZE
1. Section 5's w_c rule and `kkh_closure` must say the same thing, including the moving-wall force balance. The CP2 pair must be passable by a model that obeys the force balance and matches a reference wall value.
2. The CH3 band against that same rule.
3. Section 9: the committed supersonic values, and the effect of the corrected centres on known results.
4. The recorded owner decision on the bands.

Text corrections, not blocking alone: findings 5 and 6.

WHAT THE RESULT MAY CLAIM: nothing yet. Once fixed, converged 1-D scores on "wall-bounded 1-D" rows with chosen bands.

WHAT IT MAY NOT CLAIM:
- blindness;
- completeness of 1-D momentum transport;
- that the bands are measurement uncertainty;
- that 83 centres were independently confirmed;
- comparability with SU2 or v7 scores.

WHAT I RAN:
- `tools/verify_logs.py --jobs 2` on `validation/turbmom_b1d_targets.py` and `validation/turbmom_b1d_rows.py`: both OK.
- `tools/b1d_rows.py --check`: reproduced.
- My own read-only recomputation of the supersonic, KKH, ΔU⁺ and rotating-pipe rows.
- A read of the SU2 run files at 2b86a5b and a0a6629.

NOT CHECKED:
- primary papers;
- the 25 single-source rows beyond their transcription in earlier gates;
- any turbulence-model solve, so the sink-flow and two-start procedures are judged on paper only;
- the SU2 runs themselves (read, not re-run);
- the sealed vault.

FINAL: **NOT FROZEN**. Must-fix items 1-4 above.
