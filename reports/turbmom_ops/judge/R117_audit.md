# Judge AUDIT: R117

JUDGE REPORT  mode=AUDIT  item=R117  commit=a461eddcfbbc8847bcef54ee88e6a7b248146c95
VERDICT: UPHELD WITH LIMITS
The decisive P86b″ PASS, the P86c′ sign PASS and the P86a FAIL follow from the frozen rules and reproduce. Two frozen run items were dropped without saying so, and the bar-consequence and "no other row" sentences claim more than was run.

How I checked: I ran `tools/verify_logs.py --jobs 2` on `turbmom_r117_mix.py`, `turbmom_r117_identity.py` and `turbmom_r117_m18n_diag.py` in a scratch clone at a461edd, and all three came back OK. `tools/constants.py` exits 0. `git diff 9d0b57b a461edd -- src tests` is empty. In R117.md, `git diff d77a195 a461edd` changes only the status header, the index line and the findings bullet, and adds §11 onward. §1-§10 are untouched.

FINDINGS (most serious first)
1. **Undeclared omission: boundary layers at R2y.** R117.md:109 freezes "R2x dx 0.01; R2y bl_n 639" for the 34 boundary-layer rows, and §4's heading says "two levels each". `turbmom_r117_identity.py` IDENT runs zpg and apg at B and R2x only. §11.4 lists "ZPG (B, R2x)" and does not mention the dropped level. A86.3 broke at a refined level (R2x), so the claim of identity at R2y is untested.
2. **Undeclared omission: the full scorecard.** §4 step 3 (R117.md:121-122) freezes `score('principle_lea','full')` fresh and `full_mlconv` with `SC.unconverged`. No R117 script or log runs either. As a result:
   - §11.8 "Every other cell is bit-identical" is not established at the bar's own levels.
   - The bar uses Vf = B + (R2y−B) + (R2x−B) (`turbmom_r113_rescore.py:217`), and reads apg:m18n:2300 through a step sequence at 0.005 and 0.0025 (`turbmom_r113_rescore.log:158`). L was never run at those levels.
   - The same overreach is in the findings bullet: "It changes no other row except one APG state".
3. **The over-speed is an earlier finding, not a new one.**
   - The far-field over-speed claim is supported for the APG states as passed to `sigma.edges`: the diag log replays, with a maximum overshoot of 9.2-23.6% in every APG case.
   - Its cause, the LES inflow over-speed carried to the domain top at y = 4e5, was already named in R115 F8 and the `apg_clip` option (`scorecard.py:263-268`). R117 does not cite it and offers the overshoot as "a separate finding".
   - D86's own A86.3 row (derivations.md:15432) lists "a counter-gradient start profile" as the expected failure. So the break was foreseeable from committed material.
   - The P86a FAIL itself is reported honestly, in the outcome form the reservation froze. Calling it "a defect of today's APG state, not of item 9′" (§12) is an interpretation: the rule's response to that state is a property of the rule.
4. **Two counts are mixed.** The write-up says "29 of 8,904 edge calls depart". That is the diag's count on T's profiles. The L run's recorder logs "anchor calls 8903, differing 28" (`identity.log`).
5. **P86d literal values.** §3 also froze S:round_jet 0.12390. Level B prints 0.12391, so that row also fails literally. Only plane_jet is reported as failing.
6. **Registry gaps.**
   - §2 calls the y-vertex "numerical", but `principle_lea.json` labels it "exact". The clip to [t0, t2] is a choice, not arithmetic.
   - The checked registry has no entries for the three structural choices (anchor, sign object, truncation at the other 1% point). They exist only in the draft.
7. **Minor.**
   - The status line still says "Nothing scored has been run" (R117.md:4).
   - The script's rival-B check uses an R_ext window of 1.6226-1.6274 for both rows. The frozen window at r 0.9 is 1.6254±0.001. This had no effect, because both rows PASS.

**Rows I recomputed:**
- **P86b″:** R_B is 1.62437 and 1.62547. Both lie inside 1.614-1.635. e_X is ≤ 0.344%, far below 2%, so the NO VERDICT zone does not apply and the rival-B rule is not triggered.
- **Two-grid checks:** S agrees within 0.35% between levels. R_conv is 1.62414 and 1.62529.
- **P86c′:** the ratio is 0.99437 and 0.99376, below 1 on both grids. S_L changes 0.41% between grids.
- **Ladder step 3:** median |z| is 0.668 vs 0.628 on 9 rows, recomputed. It does not beat the textbook baseline.
- **Labelling:** the mixing rows are labelled calibration throughout.
- **Rival-A table:** the R_L/R_M inversion is real. The discriminator's own text (R117_design.md:13) gives R_M/R_L = 1.00055 against 1.0006 in its table. The miss is disclosed and not rescued.

WHAT THE RESULT MAY CLAIM:
- P86b″ PASS on FULL, confirmed at MIX_CONV, as calibration-row evidence for A86.2″ only.
- The P86c′ sign.
- Bit identity on 69 of 70 jobs at the levels actually run.
- A86.3 broken at m18n R2x.
- No beat of the textbook baseline.

WHAT IT MAY NOT CLAIM:
- Identity, or "no other cell changes", at BL R2y or at the bar's APG step levels.
- Novelty of the over-speed finding.
- A86.1 over rival M.
- Blindness, held-out, or SU2/R11.

NOT CHECKED:
- `turbmom_r117_ladder_step3.py`, a 13-minute replay. I recomputed its medians from the log instead.
- pytest.
- Where the overshoot sits in cases other than m18n. The diag logs only its maximum.

VERDICT: UPHELD WITH CORRECTIONS
Required corrections:
1. Either run the boundary layers at R2y (bl_n 639) and the frozen `score('principle_lea','full')`/`full_mlconv`, or declare both omissions as deviations in §11.
2. Restrict §11.8 and the findings bullet to the levels that were run. Remove "every other cell is bit-identical" and "no mark change" for the bar's m18n step levels.
3. Cite R115 F8 (`apg_clip`) and D86's A86.3 failure mode for the over-speed. Drop the claim that it is a separate new finding.
4. Give both departure counts: 28 of 8,903 in the L run and 29 of 8,904 on T's profiles.
5. Report that S:round_jet's literal 0.12390 also fails at B.
6. Make the vertex label agree with the registry (exact or numerical, and the clip as chosen), and register the three structural choices in `principle_lea.json`.
7. Fix the stale status line.

Scratch clone: /tmp/claude-0/s/755704392552/scratchpad/r117_judge_clone; verify output: /tmp/claude-0/s/755704392552/scratchpad/r117_verify1.out
