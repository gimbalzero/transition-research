JUDGE REPORT  mode=GATE  item=B1D F7+F5t rev2  commit=6a8f03a

## VERDICT

| Group | Verdict |
|---|---|
| F7 centres, 7 rows | **FROZEN WITH LIMITS** |
| F7 bands: plane jet, round jet, plane wake, mixing r = 0.6 | **FROZEN WITH LIMITS** |
| F7 band: mixing r = 0 | **NOT FROZEN at 33.9%.** Ruled 20.0% (finding 1) |
| F7 solution procedure | **NOT TESTABLE as written** (finding 2) |
| F5 transitional, 6 rows | **FROZEN WITH LIMITS** once the SPEC section 4 text is in (finding 4) |

One-sentence reason: the data work reproduces and the earlier findings are mostly answered, but the r = 0 band rests on unlabelled files, the procedure has a reversed instruction and open forks, and the SPEC text is incomplete. If MUST FIX 1-6 are adopted as worded here, a mechanical comparison is enough and no new gate is needed.

Paths are relative to `/tmp/claude-0/s/755704392552/scratchpad/b1d_f7g/`.

## FINDINGS (most serious first)

**1. Mixing layer r = 0: c02 is as unlabelled as c61, and the document does not say so.**
- `rows_f7_f5t.md` section 5 says only that c61 "carries no label" and offers 22.2% (from c02) as the fallback.
- `reports/turbmom_results/R72.md:26` says of the whole Wygnanski-Fiedler set: "files c01..c128 have no headers and no index ... identifying curves by shape would be guessing". `R83.md:39` also calls them unlabelled. The README of `data/free_shear_r85` lists c62-c73 but neither c02 nor c61.
- The c61 value is also biased high. It multiplies the slope by w/θ = 4.70 from c02, whose far tail is cut off at U* = 0.043. With the error-function ratio of 4.54 it gives 0.1085, not 0.1123.
- The same directory holds shear-stress files c71-c73 (unit inferred, per its README). By the momentum equation they imply S = 0.063-0.065, which is 22-25% below the centre. That route was not printed.

**2. Section 3 procedure: forks.**
- **Item 3 is reversed.** "Lower n until S changes by less than ..." but n = 0, 1, 2, ... rises to lower the ambient. In SPEC, n is also the number of grid points.
- **Starts and levels.** Reading A: each start runs the whole sequence. Reading B: the second start is used at level 0 only. "Not unique" can differ.
- **Grid.** The text does not say on which grid the level and domain tests are made, or when the 2n check comes.
- **Domain.** No status is given if the third doubling still changes S.
- **Status.** Eight levels used up gives "cannot run". SPEC defines that as "no defined form", and only the sink-flow text extends it.
- **Conflict with SPEC section 4 step 4.** That step prescribes starts based on wall distance and a laminar test ν_t/ν < 1 for "every case". Neither exists here, and no exception is written.

**3. The F7 family score has a weighting fork.**
- The JSON makes `mixing_r0` and `mixing_r06` separate flows, giving five flows. SPEC section 3 and design section 3 list one flow, "mixing layer", with r as its parameter, giving four.
- With known in-house values, k-ω would score 80% or 75%, and S-A 20% or 12.5%.

**4. SPEC section 4 would contradict the F5 transitional rows.** Its ΔU⁺ paragraph fixes the mean over 0.2 ≤ y/H ≤ 0.3 for ΔU⁺ in general. The proposal adds other definitions to section 3 only.

**5. Known results are not disclosed.** SPEC section 9 lists what was known for the wall rows. The proposal says only "seen". R113 (`validation/turbmom_r113_rescore.log`) and the scorecard hold in-house values in the same definition of S:

| Row (band) | k-ω 2006 | S-A | principle-c1 |
|---|---|---|---|
| plane jet (22.1%) | +1.9% | +36.6% | +73% |
| round jet (12.9%) | +0.5% | +175% | +36% |
| plane wake (30.3%) | +35.8% | +43.7% | −14.5% |
| mixing r = 0 (20.0%) | −2.0% | −1.2% | not converged: −8% to −31%, one setting far higher |
| mixing r = 0.6 (20.1%) | −18.4% | −22.0% | −30.8% |

- No converged k-ω or S-A verdict changes between the revision 1 bands, the revision 2 bands and my r = 0 ruling.
- The r = 0 choice matters only for unconverged principle values. 33.9% would admit all but the outlier.
- I settled "unlabelled is not a route" for c61 before opening these values. I found that c02 is also unlabelled after opening them.

**6. The normal-stress statement in section 8 is one-sided.** It gives "about 10%" for the round jet only. From the routes, the dropped term lowers S by 11.5% in the round jet and 17% in the plane jet.

**7. Calibration labels hide their grade.**
- `sa.json` marks every S-A entry `verified: false`, from a secondary source. The row label just says "cal".
- For k-ω, the plane wake is clause (b), with the data set named. The jets and mixing layers are clause (c): the flow is named, the data set is not.
- SST has no declaration. "Source not read" must not be read as unseen.
- `rows.json` uses another standard: its S-A label is "source not read" on all 108 rows, and it has no principle-c1 label. Calibration counts are therefore not comparable across families.

**8. Rule c depends on which routes the author printed.** Oster and Wygnanski's stress envelope (c164, c165) implies S = 0.066-0.092 at r = 0.6. The low end is 21.6% from the centre, against a band of 20.1%. No known k-ω or S-A verdict changes. This is a limit, not a block.

**9. The Moser route is not a real inconsistency.** Its peak stress, 0.029, is read by eye to ±0.002. The route is therefore 0.053-0.061, which contains the stated 0.060. The step from 26.2% to 30.3% is reading error passed through the rule. No known value lies in between.

## RULINGS

**1. F7 rows**

| Row | Ruling |
|---|---|
| plane jet, 0.105 ± 22.1% | score |
| round jet, 0.091 ± 12.95% | score |
| plane wake, 0.0813 ± 30.3% | score with a flag |
| mixing r = 0, 0.0839 ± 20.0% | score, no flag |
| mixing r = 0.6, 0.0839 ± 20.1% | score |
| round wake | report only (departure from design 4.1 recorded) |
| mixing r = 0.9 | report only, no band |

The admission rule is now even-handed. Two text gaps remain. "One value per data set" contradicts the three Maydew-Reed and two Batt values. The Re_x of most admitted r = 0 entries is not in `sources.csv`, so the 4×10⁵ cut cannot be checked from committed data.

**2. Open questions**
- **Question 1, round jet.** It is the same band. My 13.0% was the rounded 0.1028. Use the unrounded 12.95%.
- **Question 2, c61.** Not a route. A route needs its quantity and unit identified by the source, its database or a committed README. By the same test c02 is not a route. The band is w_ii = 20.0%, and Birch and Eggers' σ = 9 gives the same number. Disclose 22.2% and 33.9% beside it.
- **Question 3, wide bands.** They are worth scoring, but as coarse tests.
  - On known values the plane jet, round jet and plane wake each reject at least one reference by a clear margin.
  - Mixing r = 0 rejects neither k-ω nor S-A. Mixing r = 0.6 splits them by under 2 points each way, which is not distinguishable.
  - A pass means "inside the scatter of the measurements", not accuracy.

**3. Reichardt, Tollmien and the window**
- **Reichardt.** The centre goes from 0.0860 to 0.0839 and w_ii from 17.1% to 20.0%. Only the lower edge moves, from 0.071 to 0.067.
- **Tollmien.** 0.0768 is interior and has no effect.
- **Window.**
  - 0.04-0.12 first appears in 12e3334 (20:42:29), in the check script, before 6a8f03a (21:04:04) built bands from it. "As first committed, before any band was built from them" is true.
  - It was not blind. The same commit printed the route values, and my last gate had published the sensitivity. No reason for the window is given anywhere.
  - Over nine windows I get 13.9-27.2% (plane jet) and 10.3-15.6% (round jet). No known k-ω, S-A or principle verdict changes over that range.

**4. Calibration and the headline**
- The labels match the declarations: S:plane_jet, round_jet, plane_wake, mix0, mix0.6 and mix0.9 are in all three lists.
- F7 may enter the headline, because the benchmark asks whether a rule is complete. The headline must be printed twice, with and without F7. The F7 score must carry "calibration flows for S-A (unverified), k-ω 2006 and principle-c1; SST not known".

**5. F5 transitional**
- Must-fix 4 is met in the JSON: labels, two definitions, limits. The selection and values reproduce.
- "Cal (named in source read)" is loose for 2017-2018 data. It follows design N2 (k_s tied to Nikuradse's asymptote), and the row should cite that.
- One limit to add: the Barros half-height of 12.5 mm, which sets Re_τ and k_s/δ, comes from the facility's description, not from the paper (data README).

**6. Section 8 text.** Correct in direction, incomplete, and partly a pointer to another page. Replacements:

- **Section 2, second bullet, add:** "Free shear layers are solved as exact solutions of the thin-shear-layer equations at infinite Reynolds number, wakes also in the small-deficit limit. S is measured in flows that keep the dropped terms. In the sources' own stresses the normal-stress term changes S by about 12% in the round jet and 17% in the plane jet."
- **Section 3, F7:** "plane jet 1, round jet 1, plane wake 1, mixing layer 2 (r = 0 and 0.6): 5 rows in 4 flows. Reported, never scored: round wake (a departure from design 4.1) and mixing layer r = 0.9." **F5:** "transitionally rough channel, 6 rows, a flow of its own."
- **Section 4 step 4, add:** "Free shear layers use the starts and the laminar test given under 'Free shear' instead."
- **Section 4, new item "Free shear":** the equations and definitions of S (sections 2 and 4 of `rows_f7_f5t.md`), items 1, 2, 4, 5 and 6 of its section 3 with the level index renamed j, and in place of item 3:
  "Each of the two starts is taken through the whole sequence. The domain is set at level 0 to 3 times the largest distance from η = 0 at which |U − U_edge| is 1% of U_s. Raise j until S changes by less than the step-2 limit between successive levels, on one grid. If that has not happened by j = 8, the row is 'cannot run'. Then double the domain at the last level. If S changes by more than the limit, keep the doubled domain and repeat, at most three times. If it still changes, the row is 'unconverged'. Steps 2 and 3 are then applied at the last level and domain. These ambient values replace those of design section 6. The sensitivity to ambient values that design section 6 requires is still printed."
- **Section 4, ΔU⁺ paragraph, begin:** "For the two fully rough rows: ..." **and add at the end:** "For the six transitional rows ΔU⁺ is smooth minus rough at the same Re_τ, both solved by the model: the bulk velocity U_b⁺ for the two Barros rows, the centre-line velocity for the four grit and graphite rows. Both solves must meet steps 2 to 4. If either does not, the row takes that status."
- **Section 5, add:** "For spreading rates the centre is the mid-range of all admitted realisations, several from one group included, and w_ii is half their range. Routes are those printed by `validation/turbmom_b1d_targets_f7f5t.py`. A file whose quantity or unit is not identified by its source, its database or a committed README is not a route. Jet routes are averaged over 0.04 ≤ η ≤ 0.12, a chosen window."
- **Section 6, replace the F5 sentence and add:** "F5 has two flows, fully rough and transitional. F7 has four flows and enters on its five scored rows. The headline is printed with and without F7, because F7 holds calibration flows of S-A, k-ω 2006 and principle-c1."
- **Section 9, add:** the table of finding 5, with its source, and "every F7 and transitional row was seen".
- **Section 10, add:** "Reported rows need a value but do not count for checking off."
- **Sections 3, 11 and the status line:** row counts (108 + 5 + 6 = 119 scored), and items 1 and 2 of section 11 closed.

The section 7 and Nikuradse sentences are correct.

## MUST FIX (blocking)
1. Mixing r = 0 band to the unrounded w_ii (20.0%), flag off, and c02 and c61 no longer counted as routes, in the script, JSON, log and text.
2. Procedure forks of finding 2, in SPEC itself.
3. Mixing layer as one flow with two rows, in the JSON and SPEC.
4. The ΔU⁺ text in SPEC section 4. This alone blocks F5 transitional.
5. Known F7 results in SPEC section 9.
6. Headline with and without F7, and the labels graded: S-A "unverified", SST "not known".

## TEXT ONLY
- "One value per data set" should say per realisation.
- JSON notes say "band = half-range" on rows whose band is w_c. The JSON `design` field still says "draft 3".
- Section 2.4 omits the k-production limiter that SPEC section 7 prescribes.
- The two calibration standards of finding 7 must be reconciled before any count is compared across families.
- The edge and start rules cover transported models only. principle-c1 needs its own statement before it is scored.

## WHAT A RESULT MAY CLAIM
- F7: converged similarity solutions of the thin-layer equations fall inside or outside the scatter of measured spreading rates.
- F5 transitional: whether a model has the shape of the transition right for a given k_s.

## WHAT IT MAY NOT CLAIM
- Prediction or an unseen test of free shear for S-A, k-ω 2006 or principle-c1, or an unseen advantage for SST.
- That bands or window were set blind, or that they are measurement uncertainties.
- Discrimination at mixing r = 0, or an ordering of models from r = 0.6.
- Drag prediction from roughness geometry, or any result for the round wake or r = 0.9.

## WHAT I RAN
- In a scratch copy: `tools/b1d_rows_f7_f5t.py --check` (matches) and the validation script (byte-identical to the log). I did not use `verify_logs.py`: its 0.1 tolerance cannot see these numbers.
- My own scripts, built on the repository's data readers and conversions: F7 centres and half ranges, jet routes over nine windows, the c61 bias, and stress routes for Wygnanski-Fiedler and Oster-Wygnanski. Also the Moser reading error, the F5 selection, and the bands against R113 and scorecard values.
- By hand: the jet momentum balances with u² − v², the wake ω relation and χ_ω.
- Git history of the F7 files, and the calibration declarations against the labels.

## NOT CHECKED
- Any primary paper, including Birch and Eggers, Stanley table 2, Barros, and the quoted wording.
- Whether the edge sequence settles. No solve has tested it. R113 shows the k-ω round jet moving 1.8% when the free-stream ω is lowered, so "cannot run" is a real possibility.
- The R113 runs themselves (read, not re-run), the Barros digitisation, and earlier S-A, k-ω or SST results on the transitional rows (not searched for).
- `tools/b1d_rows.py --check` on the 108 frozen rows, which are outside this gate.

FINAL: F7 centres and four bands **FROZEN WITH LIMITS**; F7 may not be scored until MUST FIX 1, 2, 3, 5 and 6 are committed. F5 transitional **FROZEN WITH LIMITS** once MUST FIX 4 is committed.
