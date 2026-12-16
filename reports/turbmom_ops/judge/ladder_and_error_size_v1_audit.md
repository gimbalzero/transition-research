# Judge report (verbatim): test ladder and error-size score v1, AUDIT at 4aff178

Stored as returned by the judge on 2026-12-16.

JUDGE REPORT  mode=AUDIT (two instruments)  item=A test ladder; B error-size score v1  commit=4aff1786d9152a9b5d2746e18111031300e0ce2d

VERDICT A (ladder): NOT UPHELD as a tier-0a/0b instrument. It is UPHELD WITH LIMITS only as a reproducible side-by-side table.
VERDICT B (error-size v1): UPHELD WITH LIMITS. Fixes 5, 7, 8 and 9 are resolved. Fix 6 is resolved but implemented against its own stated rule (finding B1).

Reason: the ladder runs and reproduces its log. But its baselines are strawmen that any rule with any near-wall damping beats. One printed claim about them is contradicted by its own log. Its rows, grids and two-grid checks differ from the bar in ways that are not all disclosed. Its log-law reading and inflow flag test nothing the verdict uses.

What I ran: verify_logs --jobs 2 on turbmom_ladder.py and turbmom_profile_diag.py, both OK. pytest on test_error_size.py and test_ladder_baselines.py: 13 passed. error_size --check: current. A scratch recomputation of the error-size statistics, in the scratchpad only, no repository file touched.

FINDINGS, ITEM A (most serious first)
A1. A printed claim is false. turbmom_ladder.py:30-31 and :350 say the fixed factor equals bare on every step-2 row. In a parallel flow, sigma.parallel passes H(d_w, inf) = d_w as the outer argument (sigma.py:502). So outer_fac 0.8 gives l = 0.8·kappa·y everywhere, which is bare with kappa 0.32. The log itself shows different values: channel186 +230.5% vs +140.2%, and 1/kappa_eff 2.414 vs 3.009.
A2. The baselines are strawmen in steps 2 and 4.
   - Bare has no damping, so it gives B = -0.95, wall drag errors of +80 to +240%, and BL errors of +72%.
   - Under the verdict (ladder.py:122-126: strictly lower median |z| AND strictly more rows passed), a candidate beats both in step 2 with 1/29 rows passed and median |z| below 16.68 (a drag error of about 50%). In step 4 it needs 2/14 and median below 6.59.
   - Tier 0a (goal.md:50) can therefore be reached by any rule with a sublayer correction.
   - The baselines also carry the Principle's fitted kappa 0.401 and c 1.118. This is disclosed at ladder.py:29.
   - In planar free shear, "bare" is the Principle itself, so step 3 compares a candidate against the fitted Principle. The pilot tie (2/8 each) holds by construction.
A3. Rows differ from the bar, and this is not disclosed. Step 2 counts the three KKH moving-wall rows that benchmark v3 removed: they are not independent, and a perfect model fails CP2 and CP3 (progress_benchmark.json note). The bar has 26 rows, the ladder 29, and the Principle's moving-wall rows go CP1 pass, CP2 fail, CP3 fail. No text in the script or log mentions this.
   Disclosed but weakly justified: step 3 has 8 of 11 rows (no marched wake, no wall jet). Step 4 has 14 of 34 rows (one APG case, b2n). The docstring says every case costs about 1 s, which argues for running all five.
A4. Grids differ from the bar and change verdicts. The ladder solves mix r=0 at n 6401/3201 and gets 0.0692, a pass; the bar has it not converged (0.2038, R113 F7). The ladder solves b2n at dx 0.005 and gets x=2300 -4.4%, a pass; the bar has -6.1%† (scorecard_k.log:67). The finer grids are disclosed, but a ladder pass is not a bar pass.
A5. The two-grid checks vary one direction only:
   - step 2: n 600 vs 200 with the first point at y+ 0.05 on both;
   - step 4: dx only, bl.make_grid fixed, although R106 found GRID-y failures on APG rows;
   - mixing layers: n only.
   "Every value converged within 2%" is therefore partial. The tolerance is applied to 1 + error, which is two thirds of a ±3% band half-width.
A6. The log-law reading has no band, takes no part in the verdict, and cannot detect kappa being fed in. The Principle, with kappa 0.401 as input, prints 0.389. The goal "must produce the slope, not take it as input" (lines.md:113) is not enforced by the script.
A7. The inflow flag stays outside the verdict (verdict uses start A only). It also mixes up inaccuracy with inflow dependence: an inaccurate rule restarted from measured data at B differs from its run from A. For closure 'principle', _inflow_kw passes nothing (scorecard.py:305), so only U0 differs. "0/13 flagged" therefore does not show that the measured inflow does not drive the answer.
A8. Freeze order: the operational criterion first appears in 037ffb1, together with the pilot log. The grid choices were informed by a "development run" (ladder.py:73). This is acceptable for a pilot, but the ladder is unjudged and has no row in verification.md.
A9. Checked clean: the ladder makes no vault, held-out or sealed access (grep). Step 4 start A reproduces the scorecard's own jobs exactly (log: yes).

FINDINGS, ITEM B
B1. The penalised statistic contradicts its stated rule. error_size.md says "rows without a printed band are left out for every model". But build() (error_size.py:281-285) gives S-A's KKH rows the reason "no solver" before the band test, so they count as inf for S-A only.
   - Penalised S-A as committed: 0.57/6.87 (71 rows, 13 inf).
   - With the KKH rows left out for every model, as stated: 0.51/4.61 (68 rows, 10 inf).
   - The other two models are unchanged; the ordering does not change.
B2. Fix 5 is resolved ("the Principle 6"; "never dropped" withdrawn). Fix 7 is resolved (band kinds per row and family). Fix 8 is resolved (v1 with its free choices listed), but the version was fixed in the same commit as its numbers and after my recomputation showed which choices favour which model. That should be stated as such. Fix 9 is resolved: verified() matches whole names, and R106 is in NEEDS. The R106 match on the word "verdict" is loose but correct today.
B3. Profile diagnostic finding 9 is resolved: the first point is refined, C_f is tested on itself, 17 cases, and there is a verification.md:124 row. Its docstring line "Not recorded in verification.md" is now stale.

WHAT A MAY CLAIM: a reproducible table of candidate vs two no-damping kappa·y baselines on the listed rows.
WHAT A MAY NOT CLAIM: that "beats both" in steps 2 or 4 is a meaningful bar; tier 0a/0b on its own; that the rule produces the log law; that it is inflow-independent; that its pass counts equal the bar's; that every value is grid-converged in all directions.
WHAT B MAY CLAIM: per-row z and three labelled statistics beside the bar.
WHAT B MAY NOT CLAIM: a ranking; that its penalised figure applies one rule to all models.

REQUIRED FIXES
1. Remove or correct the "fixed factor = bare" text (ladder.py:30-31, :350).
2. Disclose, or drop to match v3, the KKH moving-wall rows. Justify the use of 1 APG case out of 5.
3. State in lines.md/goal.md what beating these baselines does and does not show. A tier defined on them inherits finding A2.
4. Label each two-grid check by the direction it varies.
5. State that the log-law reading and the inflow flag are not part of the verdict, or define their tests.
6. Judge and verify the ladder (verification.md row) before any candidate relies on it.
7. Make error_size's KKH handling match its text (or the text match the code).
8. Update the stale profile_diag docstring.

NOT CHECKED: the constants registry (out of scope); the provenance of the free-shear bands; a run of any candidate other than the Principle; a fresh-container replay (I replayed in this checkout).
