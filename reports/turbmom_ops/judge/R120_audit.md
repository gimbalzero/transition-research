# Judge AUDIT: R120

JUDGE REPORT  mode=AUDIT  item=R120  commit=2bd146a
VERDICT: UPHELD WITH LIMITS

The run is the frozen test and it replays byte for byte. The counts and margins match the log, and the per-row verdicts would not change under the full frozen rule. The limits concern how the result is worded, not its numbers.

**What I ran**
- `git log` and `git diff` across bd9277b → 639fe96 → 2bd146a.
- `tools/verify_logs.py --jobs 2 validation/turbmom_r120_apg.py` in the fresh copy `/tmp/claude-0/s/755704392552/scratchpad/r120replay`. Result: **OK**, and the `.json` is byte-identical.

FINDINGS (most serious first)

1. **The script implements only half of the frozen "not distinguishable" rule.**
   - The frozen rule (R120.md §3, Amendment 639fe96) says: margin smaller than the station's mismatch **or** smaller than its sigma 4/8 difference.
   - The script (`turbmom_r120_apg.py`, `nd = ... abs(marg) < max(abs(mm), 0)`) tests the mismatch only.
   - I checked the other half by hand from the log. The tightest rows are S-A X 243 (margin -0.92, sigma 4/8 difference 0.69), c1 X 179 (2.32 vs 0.23) and k-ω X 91 (1.55 vs 0.25). No flag changes.
   - The one ND flag (S-A X 310: margin 0.39, mismatch 0.51) is correct. This is an implementation gap with no effect on the outcome.

2. **The index line overstates.**
   - R120.md:10 reads "each pass 1/11 ... (R118 raw table: 0/11)". It sets the two counts side by side as a gain. §8.1 adds "The count rises from 0 to 1 per column."
   - §4 froze R118's counts as "context and not a comparison". The gate's MAY NOT list forbids claiming an improvement over R118.
   - The comparison mixes kinds of failure. R118's 0/11 is mostly FAIL(levels differ): 22 of 33 rows in `turbmom_r118_apg.log` versus 7 FAIL(band), at different levels.
   - The index line also leaves out that the S-A pass is ND and that the k-ω pass sits on the start transient.
   - The line is garbled ("Not a never-seen test;  the Rkein APG rows ..." runs into the old text).
   - §10 "Not claimed" is correct. The index line must match it.

3. **"Same verdict 11/11" at sigma 8 hides a change of status.**
   - k-ω at sigma 8 has five rows (X ≥ 464) at FAIL(levels differ), with L2-L3 between 3.03% and 5.69%. At sigma 4 the same rows are FAIL(band).
   - The script compares only pass/fail (`ok`). The write-up does report the five rows (§8.2), so this is disclosed.
   - It also means the k-ω L3 march has an instability that the input can trigger. The sigma 4 resolution (≤ 0.26%) shows only that sigma 4 did not trigger it. It does not show the instability is absent.
   - The WIP recorded this outlier as -3.3%. Here it reaches -5.9%. "Appearing again" understates how much it grew.

4. **The diagnosis goes beyond the run.**
   - §9 names the broken assumption as "a local-equilibrium closure problem for these three closures". k-ω and S-A are transport-equation closures, and no mechanism was tested; §9 itself says so.
   - The run supports only this: all three columns miss by 8% to 35% at most stations with resolved numerics, with a one-signed input offset of ≤ 1.25 points.
   - "8% to 35% over most of the march" holds by count: c1 9/11, k-ω 10/11 and S-A 8/11 stations are beyond 8%.

5. **Checks that passed** (verified against the log):
   - **Gate findings 1-8:** applied in 639fe96 (19:32), before 2bd146a (19:42). The diff shows each one.
   - **Constants, band, levels, stations, target:** unchanged between the amendment and the script.
   - **Target is raw:** `cft` uses the raw U_e (`turbmom_d70_t2p.py:79`).
   - **Smoothing:** the mismatch column uses the same filter as the input, since median dX = 1.0.
   - **Counts:** 1/11 per column, at c1 X 178.875 (-0.68%), k-ω X 91.125 (+1.45%) and S-A X 310 (+2.61%).
   - **Convergence:** L2-L3 ≤ 0.387% for every sigma 4 row.
   - **Mismatch illustrations:** -1.93, +0.87 and +2.10, consistent with the offsets.
   - **sigma 8:** maximum differences 0.55%, 5.90% and 0.72%.
   - **Baseline:** k-ω and S-A are scored on the same rows. The mixing-length baseline is declared missing.

**Margins**
- c1 X 179 (2.32 points) and k-ω X 91 (1.55) exceed their mismatch, their sigma 4/8 difference and their L2-L3 difference.
- The k-ω pass still carries the transient note, which the write-up gives.
- The ±3% band is a convention; no measured spread is stated.

WHAT THE RESULT MAY CLAIM: with input `rkein-ue-s4`, at L2/L3, in-house interim, on 11 SEEN rows, each column passes 1/11 and no column passes the data set. This reproduces counts that were already computable from committed logs. All headline rows are two-level resolved, so the 30 non-passes are band misses of up to about 35%.

WHAT IT MAY NOT CLAIM:
- that it is blind, never-seen or predictive;
- any improvement over R118, including the "0 → 1" wording;
- that the S-A X 310 pass is distinguishable;
- that the k-ω X 91 pass is free of the start transient;
- that the sigma 8 agreement validates sigma 4;
- that k-ω's L3 march is shown free of the instability;
- a named broken mechanism;
- any ranking, SU2, 2-D/3-D, scoreboard or bar change.

NOT CHECKED:
- The sigma 4/8 selection table, which has no committed script.
- The pytest failures and the `check_repo` items listed in §11.
- Whether the paused helper read the target, which is not recorded.
