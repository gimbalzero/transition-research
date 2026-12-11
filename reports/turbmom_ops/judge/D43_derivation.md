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
