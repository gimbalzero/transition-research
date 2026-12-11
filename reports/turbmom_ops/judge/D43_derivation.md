# Judge reports: D43 (DERIVATION mode)

Stored verbatim. The first report is on commit 10f7760 of `research/turbmom-d43-recovery-layer`.

## Report 1 (2026-12-11, commit 10f7760)

JUDGE REPORT  mode=DERIVATION  item=D43  commit=10f7760
VERDICT: UNSOUND

The declared tests were scored as declared and the log reproduces, but the headline negative on #45 is worded wider than both the declared outcome and the evidence, one b1 sub-test is contradicted by the entry's own control, and the alpha=6 expectation cannot fail under one of its two readings.

What I ran: `tools/verify_logs.py --jobs 2 validation/turbmom_d43_recovery_layer.py` returned OK at 10f7760. I diffed dd76a88 against 10f7760 and recomputed x/H -1, 20 and 32 from `profiles_alpha0.csv` with my own central, one-sided and log-slope estimators.

FINDINGS (most serious first)

1. **"#45 broken at x/H 20-36" exceeds the declared outcome.** (§5.2, §10, ledger #45 and #43 status.)
   - By the dd76a88 rule only x/H 32 is CONTRARY; x/H 20 scores "unresolved" (log line 143; R(0.6) = 1.04 is in band).
   - x/H 36 had no declared outcome rule and has no stress data, so it cannot be scored.
   - The entry's own title line says "x/H 32" and "no edge resolved at x/H 6.5-20", which contradicts §5.2, §10 and the ledger.

2. **The Pitot check does not "confirm" the break; near the wall it is consistent with #45.** (Log lines 180-183.)
   - Phi_m at x/H 36 rises toward the wall: 0.80 (y/H 0.29), 0.83 (0.17), 0.88 (0.09), 0.94 (0.05) on the centre line; 0.96 at 0.06 on z+2; 0.97 and 0.91 under convention B.
   - The declared Phi band at dCf/Cf 0.08 is [0.86, 1.14], so the points at y/H 0.05-0.09 are in band.
   - Quoting the pooled "0.80-0.94" hides this trend. The data are equally consistent with a wall-like layer thinner than the lowest LDV height (0.15 H).

3. **The CONTRARY clause is gated by a yardstick the entry then rejects.**
   - The clause needs delta_ref >= 0.3 H (the calibrated 0.37 flat-plate correlation).
   - #47 and §5.3(iii) then find that yardstick 2-4 times too thick.
   - Without it, R above band at d >= 0.15 H shows only that any R61 inner layer at x/H 20-32 is thinner than 0.15 H (y+ below about 175).
   - "The excess is in the layer whose stress is the wall's" treats carried stress as sufficient for being below delta_i. #45 makes it necessary only. Sigma at x/H 32 rises monotonically through 1 (0.92, 0.95, 1.10, 1.23, 1.42) with no plateau.

4. **The C_f reference velocity is unverified and is comparable to the Pitot effect.**
   - `raw/bakstp2.dat` Table 3 gives no normalisation. The CSV comment "referenced near x/H = -4" has no source, and the README says the paper was not read.
   - If C_f is on local U_e (U_e/U_ref 0.944 LDV, 0.915 Pitot), the LDV Phi_m 0.74-0.80 becomes 0.78-0.85 and the Pitot median 0.84 becomes 0.92 (range 0.87-1.03), mostly inside the declared band.
   - The upstream control cannot detect this, because U_e/U_ref is 1.00 there.
   - "Both U_e/U_ref conventions printed" covers the Pitot U_e ratio only, not this.

5. **C_f, kappa and log-law constants alone cannot produce the LDV 0.72-0.80.**
   - My recomputation at x/H 32, d 0.15-0.3: Phi_m 0.71-0.76 across central and log-slope estimators; 0.68-0.74 for kappa 0.384-0.41.
   - Stated C_f uncertainty of 7-8% moves Phi_m by about 4%. U is tabulated to three decimals and the sampling error is about 0.0007, which adds about 5% on the slope.
   - Bringing Phi_m to 1 needs C_f lower by 36-48% (LDV values) or 24-29% (Pitot medians 0.84-0.87). The entry's "30-45%" matches neither set exactly.
   - R uses no C_f: E1 gives 1.27-1.38 and E2 gives 1.20-1.30 at x/H 32, against 0.68-0.85 upstream by the same route.
   - What survives is "R is about 1.2-1.4 at 0.15-0.6 H at x/H 32, one experiment, LDV systematic error unpublished". With finding 4, the Pitot corroboration does not survive.

6. **The alpha=6 expectation cannot fail under one reading of its estimator.** (§6.)
   - "The lower of the two one-sided slope estimates" can mean the lower slope (higher R) or the lower R.
   - Under the lower-slope reading, an exact log layer with l = kappa*y on the declared heights (neighbours 0.2, 0.3, 0.4, 0.5) gives R = 1.16, 1.23, 1.16, 1.12. That is "consistent" at 3 of 4.
   - Under the lower-R reading, a log layer gives about 0.82 at d 0.15, and alpha=0 itself passes only barely (my one-sided values: x/H 32 1.13, 1.17, 1.18, 1.32; x/H 20 0.99, 1.27, 1.35, 1.40).
   - A "consistent" outcome also cannot separate recovery from the adverse pressure gradient; the entry concedes the gradient effect is untested but still concludes "not alpha=0-specific".
   - Blindness: `profiles_alpha6.csv` has a single commit (d51d0b6) and no committed script or log reads it, apart from the declared targets log. I confirmed by coordinates only that the points exist. I found no breach.

7. **The b1 lip-foot (clip reading) test is contradicted by the entry's own control.**
   - It uses th = clip(1 + d*dP/dx / tau_w), which sets C = 0. That is a closure proxy not listed as an assumption.
   - At the control x/H -1 the same expression vanishes at d = 0.149 H (tau_F <= 0, log lines 25-29), yet measured R is 0.75-0.85 and Sigma 0.65-0.76 at d 0.15-0.3, a station S-a scores as "resolved" wall-like.
   - So either this is not R61's th, or it fails on an attached layer. Either way "lip foot fails (clip)" does not test ownership.
   - The code carries both forms as a stress ratio: `src/turbmom/sigma.py:258` uses |tau|/tw and `src/turbmom/unify.py:41` uses max(tau_hat, 0). Calling the clip form "R61's code reading" is not verified in the entry.
   - The lip (absolute) and roof results stand only as "a factor that vanishes beyond c_eff*delta99 gives zero length beyond it".

8. **The b1 floor FAIL at x/H 2.5 and 3 is within C_p spread.** The C_p steps there are 0.002 and 0.0097 against a stated ±0.009, so the sign of dP/dx is not established. x/H 4, 5 and 5.5 (dP/dx about +0.035) hold.

9. **E3 is stated as exact, is wrong as written, and is not checked by the script.** C = O(y² d_x(u_tau²) ln² y) is dimensionally inconsistent. With U = u_tau*f(y+), the integral gives O(y d_x(u_tau²) ln² y). C/tau_w -> 0 still holds. In E2, "near the wall (D -> 1)" is also wrong at the wall itself. Part E of the script checks only E1 and a trivial case of E2.

10. **The title-line statement (c) is wider than §5.3.** The title says "no edge law without a constant keeps R61"; §5.3 says "no edge law examined", and three were examined on paper. Option (i), continuity, is called "contradicted", but the data exclude it only for delta_i >= 0.15 H. The hump R falls toward the wall at its lowest points (4.81 to 3.27 at x/c 1.2; 3.74 to 2.42 at 1.3).

11. **Hump holdback is partly not blind and partly not as declared.**
   - H-b is not fully blind: `validation/turbmom_step_profile_targets.log` section C (commit d51d0b6, a SEEN file through D42 §7) already prints, per station x/c 0.65-1.3, the peak -uv, its height, dU and delta_omega. The length at the peak is roughly derivable from these. §4 and §7 do not list this.
   - H-a near-wall R was not previously printed. I found no committed breach.
   - The declared exclusion "within 2 PIV spacings of the lowest point" was not applied to the scored rule: the script scores d = 0.0057 and 0.0082. The compliant version is labelled "not the declared rule". The outcome is step-like either way.
   - x/c 1.2-1.3 is 0.7-1.5 h past reattachment. It is the analogue of D&S x/H 7-8 (imported stress), not of the far-recovery claim.
   - The script and log were committed 4 minutes after the declaration. The repository cannot show whether the script had been run before. The x/c 0.65 disclosure is unverifiable but harmless, since that row is unscored.

12. **Small mismatches with the log.**
   - "Sigma_F 1.06-1.30" (§4 results): the log gives 1.00-1.22 at d 0.15-0.2 and 1.31 at d 0.3.
   - The title's "1.23-1.38 at x/H 32": E1 at x/H 32 is 1.27-1.38.
   - The S-a outcome rules leave x/H 20 unclassified (delta_Sigma resolved, delta_R not); the script labels it "unresolved".
   - The R band [0.70, 1.15] and the CONTRARY clause were fixed after R at these stations had been seen. This is declared in SEEN, so it is a limitation: the R part of S-a is not blind.

Compliance otherwise: §1-4 are unchanged between dd76a88 and 10f7760 apart from the status line. b2 "mixed" is robust to using the median or the maximum E1/E2 spread. Constants are R61's; 0.37 is labelled calibrated and unfitted; no new constant is introduced.

REQUIRED FIXES
1. Restate #45 everywhere (title, §5.2, §10, ledger #45 and #43) as: CONTRARY by the declared rule at x/H 32 only, conditional on the yardstick; x/H 20 unresolved; x/H 36 unscored. State that an R61 layer thinner than 0.15 H is not excluded.
2. Report the Pitot profile by height, state which points fall in the declared band, and drop "confirms".
3. State the C_f reference velocity as unverified and give both normalisations, or cite the source.
4. Fix the alpha=6 estimator unambiguously, show what an exact log layer scores under it, and name the pressure-gradient confound in the "consistent" conclusion.
5. Withdraw or re-scope the lip-foot (clip) result against the x/H -1 control. List th = 1 + y*dP/dx / tau_w (C = 0) as a closure assumption.
6. Mark floor FAIL at x/H 2.5-3 as within C_p spread.
7. Correct E3, and E2's wall limit.
8. Scope (c) to "of the three examined" and (i) to delta_i >= 0.15 H.
9. Add the targets-log hump table to SEEN, mark H-b as not blind, and apply or amend the declared exclusion in H-a.
10. Correct the numbers in finding 12.

WHAT THE RESULT MAY CLAIM
- On D&S alpha=0 at x/H 32, R = 1.2-1.4 at 0.15-0.6 H, against 0.68-0.85 upstream by the same route. This is one experiment with LDV systematic error unpublished.
- No wall-like R is resolved at y >= 0.15 H anywhere from x/H 6.5 to 32.
- Near reattachment the excess coincides with stress well above tau_w, on the step and (blind, H-a) on the hump.
- Roof-owned and lip-owned (omega cut-off) forms give zero length in the shear layer. The floor clip form gives zero at x/H 4-5.5 and hump x/c 0.9-1.0.
- Width scaling is mixed.

WHAT IT MAY NOT CLAIM
- That #45 is broken at x/H 20 or 36, or that no thin inner layer exists.
- That the Pitot independently confirms the deficit.
- That the lip foot fails under the clip reading.
- That no parameter-free edge law exists.
- That the hump supports the far-recovery finding.
- That the alpha=6 expectation, as written, is a falsifiable check.

NOT CHECKED
- Which th form the scored R61 path actually uses.
- D42 C3 (Bobke), relied on in §5.3(ii).
- The Mehta reference values and the hump wall-distance construction, beyond reading the code.
- The literature citations.
- The ledger amendments beyond their text.
- Whether the hump files were opened before dd76a88 (not determinable from the repository).

## Report 2 (2026-12-11, commit 2195184)

JUDGE REPORT  mode=DERIVATION (second review)  item=D43  commit=2195184
VERDICT: SOUND WITH LIMITS

The headline now matches the declared outcomes and my "may claim" list, and the declared rules of dd76a88 are untouched. What remains is one overstated status in the new ledger row #48, and several places where the revised text disagrees with its own log or leaves a change unrecorded. None of these alters a declared outcome.

What I ran:
- `tools/verify_logs.py --jobs 2 validation/turbmom_d43_recovery_layer.py` at 2195184: OK.
- Diff of the declared part of §1-4 (dd76a88 against 2195184), of the script and log (10f7760 against 2195184), and of the ledger.
- Every number in the §4 results and in ledger rows #40, #43, #45 against the log.
- My own re-derivation of E3 and of R_log by hand.
- A scratch recomputation of the C_p slope at x/H -1 and its spread from `cp_table2.csv`.
- A read of `src/turbmom/bl.py:91`, `sigma.py:258` and `unify.py:41`.

DID ANY DECLARED RULE FROM dd76a88 CHANGE?
No. The only differences in §1-4 up to the SEEN line are the E2 and E3 corrections. Bands, edges, outcome clauses, yardstick and the H rules are byte-identical. The S-a and S-b numbers in the log are unchanged; only columns and flags were added.

THE TEN FIXES
1. **#45 scope: done.** Title, §5.2, §10 and ledger #45 and #43 all say CONTRARY at x/H 32 only and yardstick-gated, x/H 20 not covered, x/H 36 unscored, and a layer thinner than 0.15 H not excluded. No stale "20-36" remains in RESTART, findings or plan.
2. **Pitot by height: partly.** The table matches the log and "confirms" is gone. The z/H -2 profile is left out of the text and contradicts two of its sentences (finding 4).
3. **C_f normalisation: partly.** It is stated as unverified, and Σ and Φ_m are given on both. Σ_F and the δ_Σ edges are given on U_ref only (finding 5).
4. **α=6 estimator: done, with limits.** It is unambiguous, and my hand values reproduce R_log (0.82, 0.87, 0.82, 0.87). The log-layer score is shown and the confound named. See findings 2 and 3.
5. **Lip-foot clip: done.** It is withdrawn and #48 is listed. The #48 status is overstated (finding 1).
6. **Floor x/H 2.5-3: done.** Flagged "FAIL(Cp?)" and not counted. I recomputed the C_p change over ±0.5 H as -0.002 and +0.0087 against the 0.0127 threshold.
7. **E2 and E3: done.** My own integration gives C_conv → u_τ u_τ′ y ln²y/κ², which is (1/(2κ²)) ∂_x(u_τ²); the sympy limit in Part E prints the same. The E2 wall limit is corrected.
8. **Scope of (c) and (i): done.** One number is off (finding 8).
9. **Hump: partly.** SEEN is updated, H-b is marked not blind, and the analogue note is added. The exclusion as coded does not match the text (finding 6).
10. **Numbers: done.** Every value I checked against the log agrees, except those in findings 6 and 8.

FINDINGS (most serious first)

1. **Ledger #48 "fails at the attached control" is not established beyond the C_p spread, by the entry's own criterion.**
   - The script's floor flag (C_p change over ±0.5 H against 0.009·√2 = 0.0127), applied at x/H -1, gives 0.01205. That is within spread.
   - "th vanishes beyond d = 0.148 H" uses the `np.gradient` slope (dP/dx -0.0103). The secant between the bracketing points (-2.5, -0.5) gives d₀ = 0.25 H. With ±0.009 per point, d₀ ranges over 0.17-0.54 H.
   - At the weak end, th(0.15) = 0.72 against measured Σ = 0.74, and th^p ≈ 0.81 against measured R = 0.85. That is no failure at the lowest point.
   - The sign of the gradient is established by the multi-point trend (C_p -0.005 to -0.061 over x/H -4.5 to 0). The magnitude is not.
   - The description of #48 is honest: `bl.py:91` is `clip(1 - y*tau_forcing/tw, 0, 1)`, and it overlaps D39's N3, which is cited.
   - Withdrawing the lip-foot result is conservative and stands. The status word "fails", the three-figure 0.148 and "zeroes a wall-like attached layer" (§4, §5.5(d), §10, ledger #48 and #40) exceed the evidence.

2. **The α=6 expectation is falsifiable for a log layer but weakened under an adverse gradient by its own normaliser.**
   - R_log is exact only for U = A ln y.
   - For a half-power profile with l = κy exactly (the strong adverse-gradient limit of an R61 layer, where th clips to 1), I get R_rel = 1.10, 1.07, 1.10, 1.07 at d 0.15-0.4.
   - That scores "mixed", not "contrary", and sits 5% from "consistent", which equals the stated slope spread.
   - So a wall-owned layer at α=6 may be unable to score contrary. The entry names the physical confound but not this estimator bias.

3. **§6 changed more than the estimator, and the changes are not recorded.** Compared with 10f7760:
   - The contrary threshold moved from R ≤ 1.0 (raw) to R_rel ≤ 1.05.
   - "Consistent" at R_rel ≥ 1.15 now corresponds to raw R_lo ≥ 0.94-1.00.
   - The exclusion "slopes differ by more than a factor 3" was dropped.
   - "Consistent at both stations" became "a consistent outcome", which forks: one station or both.
   - The text says the estimator was "fixed after judge report 1" and prints the α=0 scores (1.20-1.64, all passing). It does not say that the thresholds and normalisation were chosen with those α=0 values in hand.
   - Under the earlier lower-R reading, α=0 passed only barely (0.99 at x/H 20, d 0.15).
   - The target stays blind as far as the repository shows: `profiles_alpha6.csv` has one commit (d51d0b6) and no script reads it. So this is a limitation to record, not a breach.
   - The prediction uncertainty is still not a number ("widened for the untested APG effect").
   - `cp_table2.csv` interleaves α=6 rows with α=0 and is on the SEEN list. §6 says nothing about the α=6 C_p rows. They do not enter R_rel.

4. **The Pitot text omits z/H -2 at x/H 36.**
   - Log, convention A: 1.28, 0.72, 0.77, 0.83. Convention C: 1.39, 0.78, 0.84, 0.90*.
   - "In band at y/H 0.05-0.09 under every convention" is false for this span.
   - "On convention C consistent with the log law throughout" is also false for it.
   - Upstream, z/H -2 gives 0.81 at y/H 0.07, which shows the single-point scatter of this route.

5. **Σ_F and δ_Σ are given on U_ref only.**
   - On local U_e, my recomputation gives Σ_F ≈ 1.22 at x/H 20, d 0.15 (out of band). At x/H 32 it gives 1.13 and 1.22.
   - So δ_Σ becomes unresolved at x/H 20 and 0.15 H at x/H 32.
   - This affects #47's "0.15-0.20 H", §5.3(ii), and the "not covered" label at x/H 20.
   - The CONTRARY outcome at x/H 32 does not depend on C_f.

6. **The H-a text does not match the log.**
   - The text says d 0.0057 and 0.0082 are dropped and the scored points are R = 4.81, 4.44 and 3.74, 3.77.
   - The log tags only d 0.0057 as excluded. The scored pairs are therefore 4.33, 4.81 and 3.11, 3.74.
   - d 0.0082 lies exactly two spacings from the lowest point at printed precision, so the result is a floating-point tie on a `<=` test.
   - The outcome is step-like either way.

7. **The lip (ω cut-off) FAIL at x/H 1.5 rests on a 1.1% margin.** The lip distance is 1.500 H against c_eff·δ99 = 1.483 H, with δ99 taken at x/H -4 rather than at the lip. x/H 2-6 are clear. I missed this in report 1.

8. **Two small text errors.**
   - "Script changes: C_p slope by `np.gradient`" is not a change. `dpdx_at` is identical at 10f7760.
   - §5.3(i) says R crosses 1 at y/H 0.4-0.6 for x/H 6.5-16. At x/H 16 it crosses between 0.6 and 0.8 (R = 1.01 at 0.6).

REMAINING REQUIRED FIXES
1. #48 and its citations: state the C_p spread on the control (d₀ 0.17-0.54 H; within spread by the ±0.5 H criterion). Reword the status so it claims no more than that.
2. §6: record the threshold and exclusion changes, and that they were set with α=0 known. State both stations or either for "consistent". State the log-normaliser bias under an adverse gradient.
3. Pitot: include z/H -2 and correct the two sentences.
4. Give Σ_F and δ_Σ on both normalisations, or scope #47 and §5.3(ii) to U_ref.
5. H-a: make the text and the scored points agree, and resolve the tie explicitly.
6. Mark lip x/H 1.5 as marginal.
7. Correct the two items in finding 8.

WHAT THE RESULT MAY CLAIM
- The list from report 1, unchanged.
- The lip-foot clip result is withdrawn.
- The clip form (C = 0) with the nominal C_p slope under-predicts the attached layer at x/H -1.

WHAT IT MAY NOT CLAIM
- That #48 fails beyond the C_p spread, or that th vanishes at 0.148 H.
- That the α=6 check can return "contrary" for a wall-owned layer in a strong adverse gradient, or that "consistent" bears on #45.
- That the Pitot data are in band near the wall on every span.
- That δ_Σ is 0.15-0.20 H independent of the C_f normalisation.
- That the lip form fails at x/H 1.5.

NOT CHECKED
- D39 check F, beyond confirming the citation exists.
- D42 C3 (Bobke).
- The Mehta reference values and the hump wall-distance construction.
- The literature citations.
- The exact floating-point value behind the H-a tie.
- Whether the α=6 rows of the C_f, C_p or Pitot tables were viewed (not determinable from the repository).

## Parent note (2026-12-11, commit 87cd118)

The session's revision 87cd118 was checked by the parent against the seven remaining fixes of report 2 (diff of the
derivation text against 2195184, and a replay of the log in a fresh worktree with the pinned packages: OK). All seven
are applied and no declared outcome changed. Merged without a third full review.

