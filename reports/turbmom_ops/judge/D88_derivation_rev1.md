# Judge DERIVATION: D88 (rev 1)

JUDGE REPORT  mode=DERIVATION  item=D88  commit=e08df476 (rev 0 8175d10, rivals frozen 8f89604)
VERDICT: SOUND WITH LIMITS
All nine rev-0 changes are made in §2, the header and the ledger, and no number or log moved. But the withdrawn rev-0 statements are still in §1.4 and §1.5, covered only by a blanket "superseded where they differ" banner. The facility-offset reading is also not labelled post hoc in three places.

WHAT I RAN AND READ
- `git diff 8175d10 e08df476`. It touches 6 files and no script, log, src or data value. Only the README text was added.
- I confirmed that the read-only copy matches e08df476 for the entry, claims, ledger, README, script, log, novelty.md and prior_art.md.
- `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d88_superpipe.py` returned OK.
- I recomputed by hand the 8/9 pairing, the T2 check fractions, the axis drift and the S-A numbers (`turbmom_dedalus_wall1d.log` lines 33-34).

THE NINE CHANGES
1. R1′ and R5b are restated as OPEN, and R1 as "not separated from R1′". The 75% figure is withdrawn in §1.2, §2.3 and ledger #127. Done.
2. The facility offset is labelled post hoc in the header, §1.3, §2.1, §2.4 and ledger #132. Not done everywhere (findings 2 and 3).
3. The pairing is fixed. My ln-Re_τ interpolation of surveys 8 and 9 gives +4.46% against the author's +4.44%, and t = −0.38 for the 9/10 extrapolation is confirmed. Done.
4. The gap uncertainty is stated. The ±1.2 is the quadrature of the ±0.6 pairing term and ±1%, and the missing DNS uncertainty is disclosed. Done. The ±1% is the README's agreement between reprocessings, used as a stand-in for an uncertainty.
5. The README is reconciled and its target values are unchanged. Done.
6. U_CL⁺ is marked unconverged. In the log, the axis moves 0.045-0.164 between grids. Done in §1.2, §2.3 and #130.
7. The T2 non-closure is disclosed. Survey 8 is 0.0502/0.225 = 22%. On the Hd surveys the residual is 1.7-5.6%, against the stated "2-6%". Done.
8. R4 is restricted to partial at 23 and 26. Done.
9. The text states that R118 stands and narrows the scoring claim (§2.4). Done.

FINDINGS
1. §1.4 and §1.5 still state, in the present tense, what rev 1 withdrew:
   - "Ruled out … u_τ scale error, the inner offset, and the outer factor" (§1.4 item 1);
   - "about 75% of the δU_b⁺ growth" (item 3);
   - "the more likely cause of both the level and the growth" (item 6);
   - "Status: CLOSED … cleared" and "a 2% band … cannot be met by any rule" (§1.5).
   The banner leaves it to the reader to find the conflicts. Anyone quoting §1.4 or §1.5 gets the overclaim.
2. The post-hoc label is missing in §1.4 item 2 ("The level … is the disagreement …") and in the §1.5 status bullet ("plus the Superpipe-DNS facility disagreement").
3. In `reports/turbmom_ops/novelty.md:101` and `novelty.json`, the D88 title still reads "facility offset at matched Re_tau plus an overlap-slope difference that grows with Re". It has no post-hoc label and no after-stage entry, and rev 1 no longer attributes the growth.
4. §2.3 still says "the gap (4.4-5.0%) exceeds two ±2% bands by 0.4-1.0 points". The 5.0 is the withdrawn extrapolation. With the bracketing pairs, the gap is 4.35-4.44% and the excess is 0.35-0.44 points. The conclusion ("within the gap's uncertainty") is unchanged.
5. Several corrected numbers are not in any committed log or script: +4.44%, the κ trends +0.0102 and +0.0154 (credited to the judge), and the ±1.2. In D88.O2 the statement quotes +4.44%, but its checked evidence is 5.01. All of these are disclosed as recomputations.
6. The renumbering is incomplete. Ledger #130 says "as #126", which is now D87's slot; it should be #129. Ledger #133 says "see #127", which is now A88.1; it should be #130.
7. The S-A baseline comes from a different solver (Dedalus wall1d) than R118. "About +5% above the DNS" holds: I get +5.4% and +4.9%. The "therefore" comparison with R118's S-A passes crosses solvers and does not say so.

WHAT D88 MAY CLAIM
- Numerics are not the cause.
- c1 is +0.8% to +1.4% from the pipe DNS at Re_τ 6008 and 12055.
- Post hoc: the Superpipe λ is +4.4% ± 1.2% and +4.35% ± 1.0% above that DNS, with the gap at y⁺ ≥ 100.
- The outer δU⁺ is flat from η 0.15 to 0.5.
- The core is a constant −0.25% of λ.

WHAT IT MAY NOT CLAIM
- Any rival other than R6 eliminated.
- B, the outer factor or q cleared.
- Any share of the growth.
- A target error, or incompatibility between the targets.
- Any U_CL⁺ difference.
- Novelty beyond N1.

CAN D88 CLOSE AS A DIAGNOSIS
Yes, but as "diagnosis closed with R1, R1′, R5b and R4 open", and only after the text changes below. No new run is needed.

NOT CHECKED
- The papers themselves.
- Whether the DNS at 6008 and 12055 informed the calibration of c1; the entry discloses this as unchecked.
- Rows #124-#126 on D87's branch.

REQUIRED CHANGES (text only)
1. Strike the withdrawn sentences in §1.4 items 1, 3 and 6 and in §1.5, or mark each one inline as withdrawn. Do not rely on the banner.
2. Label the facility-offset reading post hoc in §1.4 item 2, in the §1.5 status bullet, and in the novelty.md and novelty.json D88 entry. Record that the after-stage novelty check is owed.
3. In §2.3, replace "4.4-5.0%" and "0.4-1.0 points" with the bracketing-pair values.
4. Fix the ledger cross-references: #130 should point to #129, and #133 to #130.
5. Either log +4.44% and the κ trends with a committed script, or mark them in D88.O2 and §1.2 as unlogged hand recomputations.
