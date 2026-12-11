# Judge, DERIVATION mode: D42 (commit 7c95509), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D42  commit=7c95509 (origin/research/turbmom-d42-step-ownership; extracted with git archive to /tmp/claude-0/s/755704392552/scratchpad/wt_d42; main checkout untouched)

VERDICT: SOUND WITH LIMITS

The scoped negative stands on one robust measurement: after reattachment the measured near-floor length is 2.2-4.3 kappa*y, where every form examined gives the floor ownership. Several supporting statements are stronger than the log supports, and the section 6 "blind" expectation is neither blind in its denominator nor well-conditioned.

WHAT I RAN
- `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d42_step_ownership.py`, once, in the extracted tree: `OK`. The verifier's tolerance is relative 1e-2 or absolute 0.1, so numbers such as 0.047 are not constrained by the replay; I checked those by hand.
- My own recomputation from `data/backstep_driver1985_profiles/profiles_alpha0.csv` (alternative slopes, strain including dU/dx, upstream control, far-downstream stations) and from `data/apg_bl_dns/bobke2017_*.npz` (C3 with a smoothed dp/dx).
- `profiles_alpha6.csv` was not opened by me.

FINDINGS (most serious first)

1. Section 6 expectation is not blind as stated and its falsifier does not match its band (`reports/turbmom_derivations.md:2805-2814, 2821-2827`).
   - SEEN lists `validation/turbmom_step_profile_targets.log` and says the README shows "no alpha = 6 l or near-floor stress". That log (lines 56-75) prints alpha = 6 near-floor velocities at exactly the three prediction stations: U(y=0.1H) = 0.176, 0.178, 0.220 at x/H 8.6, 9.1, 10, and at x/H 8.6 U_min = 0.158 at y/H = 0.15.
   - So at x/H 8.6 the prediction height is a local velocity minimum (U falls from y 0.10 to 0.15). There l = sqrt|uv|/|dU/dy| is ill-conditioned or unbounded. That is the dU/dy -> 0 case, at one of three stations.
   - Pass band is [1.5, 6]; fail is "every one of the three below 1". Outcomes in 1-1.5, above 6, or mixed are undefined. A divergent value at 8.6 can never falsify.
   - Ordering (expectation written before opening the file) cannot be shown from a single commit. The script reads only `profiles_alpha0.csv` (script line 76), which is the only committed evidence.
   - The entry does say it is not a law test; it may not be called blind.

2. Claim 2 (after reattachment l/(kappa y) = 2.4-4.3 at y/H 0.15) is robust in sign and size, but its stated uncertainty is understated (`:2687-2690, 2706-2708`; log A4).
   - At x/H 7 the profile is flat below the point: U = 0.251, 0.253, 0.274 at y = 0.10, 0.15, 0.20. One-sided slopes are 0.04 and 0.42, giving l/(kappa y) = 24.6 and 2.34; the central value 4.27 lies between. At x/H 6.5 the slopes are 0.20 and 0.44, giving 4.93 and 2.24.
   - The quoted "E1/E2 up to 18%" does not span this. The upper end 4.3 is estimator-set; the defensible floor is 2.2, not 2.4.
   - Checks the entry does not make, all of which I ran and none of which removes the excess:
     - largest adjacent slope: 2.24, 2.34, 3.35, 2.32 at x/H 6.5, 7, 8, 10;
     - |S| including dU/dx from neighbouring stations: 2.90, 3.82, 3.32, 2.37;
     - principal stress instead of |uv|: raises l;
     - other heights: 1.4-2.7 at y/H 0.2-0.3, so it does not rest on y/H 0.15 alone;
     - control, same estimator on the upstream layer at x/H -4, -2, -1: 0.82-0.83 at d = 0.15H;
     - relaxation: 2.2 at x/H 12, falling to 1.2-1.3 at x/H 20-32.
   - Limits: one experiment, four stations, LDV systematic uncertainty unpublished, no velocity-bias correction. My rough bound on the bias effect on the slope is 15% or less at x/H 6.5.
   - "Every form owns the near-floor fluid at x/H 6.5-10" is shown on the SA field at x_r + 0.5 (log B5) and at centre heights 0.41-0.78 (B3). The point (6.5, 0.15) is not printed, and ownership is classified on SA's sign field, not on data.

3. The "too long in the separated layer" half of "#43 broken on both sides" is not earned (`:2702-2703, 2759-2761, 2789-2791`; ledger rows 40 and 43).
   - kappa*d_o is an upper bound of R61's wall length (l = kappa D d_w min(th^p, omega), D39 section 3). A bound 2-21x above the measurement is not a contradiction.
   - R61's actual wall length there (th, omega, D) was not evaluated for any form. The entry concedes "unless omega supplied a factor 0.05-0.09", then counts it as a failure in 5.2, 5.5 and ledger #43.
   - Ledger #40's status "broken ... unless ..." contradicts itself.
   - The numbers themselves reproduce: 0.047-0.093 and 11-21x (log A3). Under-resolved peak dU/dy at x/H 1 (E2-E1 +18%) would make l smaller, so the direction is safe.
   - Only the recovery side (measured l above the bound) breaks #43. P1 and N8c are not tested on the shear layer at all, because the front is not evaluated.

4. "delta_omega organises l best" is not an independent length test (`:2697, 2700`; ledger #40 status).
   - l_pk = sqrt(-uv)/(dU/dy at the peak) and delta_omega = dU/max(dU/dy) share the denominator.
   - I verified l_pk/delta_omega equals sqrt(-uv_pk)/dU to within 0-8% at all seven stations x/H 1-5 (0.080, 0.076, 0.076, 0.079, 0.090, 0.095, 0.107 against 0.080, 0.076, 0.073, 0.073, 0.084, 0.095, 0.107).
   - The ratio is a stress intensity, and derivative noise cancels in it but not in l/d_lip.
   - With E2 the peak spreads are x1.49 (delta_omega) against x1.82 (lip); x1.37 against x1.66 on seven stations is not a distinguishable ranking.
   - The body says "no winner is claimed"; the ledger says "organises best".

5. Carried-stress test (E4, A5): the identity is exact only as a definition of the residual (`:2674-2681, 2709-2712`).
   - C is everything not in tau_w + y dp_w/dx: convection, d<uu>/dx, the cross-stream variation of dp/dx (hidden in "..."), and the viscous stress (dropped; y+ is about 40-140 at these points by my estimate).
   - The numbers reproduce from the log: share +0.45, +0.65, +0.68, +0.76; +27.2, +11.9, +4.4, +2.1 tau_w; -uv above the tau_c band at all four stations (3.68 vs 2.99, 3.65 vs 1.97, 3.32 vs 1.60, 1.84 vs 0.98, x1e-3).
   - The band covers C_f and C_p only (chord dC_p/dx with uncorrelated +-0.009). It carries no LDV uncertainty.
   - "+27 tau_w" comes from a near-zero tau_w at x/H 6.5, interpolated between table points with 28% and 37% uncertainty. It carries no information beyond the sign.
   - "Mostly imported" (5.5) is supported. "History" in the ledger #43 status is an inference, not a measurement.

6. C3 (APG) is supported by the log, with no uncertainty stated (`:2741-2747`; log lines 104-111).
   - Log matches the entry: m16n +0.02 and m18n +0.24 at x = 2100; b2n +0.15, m16n +0.24, m18n +0.80 at x = 2300. All five x are in `scorecard.APG_X`.
   - With a locally smoothed dU_e/dx (my recomputation) these become -0.03, +0.26, +0.16, +0.21, +1.00.
   - So m16n at x = 2100 is not distinguishable from zero, and the lower end "+0.02" should not be quoted as an active station.
   - m18n at x = 2300 is 0.80-1.00 against the step's low-end margin +1.3. The "threshold between +0.80 and +1.3" window is narrower than stated. That strengthens the conclusion that a threshold would be a calibrated constant.
   - x = 2300 is 200 units from the end of the data (x_max 2499). Any outflow influence was not examined.

7. C1 is partly code, partly paper (`:2643-2650`; script lines 579-631).
   - Code: a 1-D transcription (`own1d`) of P1, N8 and C against `sigma.parallel`'s own j0.
   - Paper only: the equality of the component, face, normal-foot and point readings (docstring argument; I agree with it for exact parallel fields). The 2-D classifier `classify()` was never run on a parallel field.
   - d_o is compared with the script's own reconstruction of d_w, not with an array returned by `sigma.parallel`.
   - The KKH rows use a prescribed tau = a(y0 - y) with the tabulated y0. The scored solve iterates the wall stress, so its zero sits elsewhere. `sigma.py:471` picks the node with the smaller |tau|, so the one-node mismatch can occur on any of CP1-CP3. "CP1: 0 nodes" is an accident of grid and y0, not a property.
   - Ledger #41's "holds: KKH CP1" should carry the same caveat as CP2 and CP3. The effect on drag is not computed; the entry declares this in section 8.

8. Text and log mismatch (`:2658`). "Sign change at y/H 2.2-2.8 at 11 of the 12 stations x/H >= 1.5" is wrong: log A1 shows 10 of 12 (x/H 2 has zeros at 0.14 and 7.54 only; x/H 4 has none), over the range 2.19-2.65. The 2.77 belongs to x/H 1. "Significant at 8" is correct.

9. B3 table simplifications (`:2719-2726`).
   - N8p and Ct are "up" at x/H 1-1.5 on level 4 at the model peak, not "face".
   - Cw is "up 0.92" at x/H 1 on level 4.
   - "Only P1 and N8c leave it unowned" omits N8n in the streamline frame, which the table itself shows as mostly unowned.
   - Two-grid: x_r 6.304 vs 6.193 (1.8%, inside 2%). The S_xy zero at x/H 4 is 3.39 vs 2.93 (14%) and at x/H 5 is 5.50 vs 6.38. The entry reports this as ill-conditioned, which is fair.

10. Scope wording is otherwise honest. The title, 5.2 and section 10 say "of the forms examined". No sentence claims that no algebraic or local rule can work. Nothing is presented as evidence for a law. The constants (kappa 0.41, c_eff 1.118) are inherited and not re-derived. The Bradshaw & Wong support is from a search snippet of the abstract only, as declared.

REQUIRED FIXES BEFORE MERGE (statements, not physics)
a. Section 6 and section 7: remove "blind", or state that the SEEN targets log contains alpha = 6 U at y/H 0.10 and the U_min location at the three stations, including the velocity minimum at (8.6, 0.15). Define the outcome for every value, not only below 1.
b. Sections 5.2 and 5.5, ledger #40 and #43: separate "measured l exceeds the bound" (recovery, broken) from "the bound exceeds measured l" (shear layer, not a failure without the th/omega factor). Fix the #40 status.
c. Section 4 Test A and ledger #40: drop or qualify "delta_omega organises best" (shared denominator).
d. A4 uncertainty: state the one-sided slope range at x/H 6.5 and 7, and the floor of about 2.2.
e. Line 2658: correct the count to 10 of 12. C3: drop +0.02 as an active station or give the dp/dx sensitivity. Ledger #41: extend the one-node caveat to CP1.

WHAT THE RESULT MAY CLAIM
- On D&S alpha = 0, at x/H 6.5-10 and y/H 0.15-0.3, the gradient mixing length is 1.4-4.3 kappa*y (about 2.2 or more at y/H 0.15 under every estimator I tried). The same estimator gives 0.8 upstream.
- Therefore a wall branch bounded by kappa*y cannot reproduce that length on the measured field, for any ownership form examined that gives this fluid to the floor on the SA field.
- The parameter-free carried-stress cut is inactive on parallel rows and active at m18n x = 2100-2300, b2n x = 2300 and m16n x = 2300.
- N8 and connectivity equal R61's split on prescribed parallel stress profiles, up to one node at the zero.
- The readings of "wall" give different owners on the SA step field.

WHAT IT MAY NOT CLAIM
- That #43 is broken in the separated shear layer.
- That a free scale (delta_omega) is shown to organise the length.
- That the alpha = 6 expectation is blind or falsifiable as written.
- That the length is shown to be history-carried (inference only).
- That the N8 or C forms are bit-identical to R61 on the scored KKH solves.
- Anything about forms not examined, about R61's own solution on the step (never solved), or about any law.

NOT CHECKED
- Parts B0-B6 internals beyond the log replay (segment-crossing logic, region labelling).
- Whether (6.5, 0.15) itself is floor-owned on the SA field.
- Unit conventions of `cp_table2.csv` and `cf_table3.csv` against the raw NASA files.
- The Bobke outflow or fringe location.
- `profiles_alpha6.csv` (deliberately not opened).
- The Bradshaw & Wong paper.
- The effect of the one-node tie on R_f and R_m.
- D41's reserved ledger rows 26-39.
- The D39 judge reports beyond their verdict lines.

Parent note: SOUND WITH LIMITS; fixes a-e sent to the session. The robust finding, confirmed by the judge's own recomputation with five estimators and an upstream control: downstream of reattachment (x/H 6.5-10, y/H 0.15-0.3) the measured gradient mixing length is 1.4-4.3 times kappa*y, against 0.8 in the upstream boundary layer, relaxing to 1.2-1.3 by x/H 20-32. One experiment, LDV uncertainty unpublished.

Parent note, 12:40 UTC: the revision (5c54f5e) is limited to fixes a-e; the parent spot-checked them (ranking withdrawn, A4b robustness block in the log, shear-layer side marked not tested, expectation no longer called blind) and merged without a second full review.
