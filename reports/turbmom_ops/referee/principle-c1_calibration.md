# Referee report: principle-c1 calibration

REFEREE REPORT  item=principle-c1 calibration declaration  commit=72354284747e55efb893ee864673475b4ff4ef72  judge_report=reports/turbmom_ops/judge/principle-c1_calibration_audit.md (main 9e447d6)
VERDICT: CONCUR WITH ADDITIONS

**Reason.** The judge's split is right: free shear counts as calibration, leaving 3/3 never-seen passes out of 8 rows, and "fitted once" is not met. But two of its supporting statements say more than the record shows, and the standard behind finding 1 has to be stated narrowly, or it also reaches KKH.

**OWN READING** (written before I read the judge's report)
1. **Free-shear exposure.** At ee9d060, R18 committed the edge-to-edge reading, the rejected alternative ("−63 to −85%") and the round jet with and without q against measured bands, all in one commit. "Fixed before solving" therefore cannot be shown from the commit order. R50.md:42 picks the upper of several self-similar branches through xe0 = 3.0. In `sigma.py`, xe0 is read only in `similarity` (line 1180); `march` does not use it. In scorecard_k.log, Principle S:plane_wake is 0.0695 ✓; the lower branch (0.049) would fail the 0.060–0.105 band. S:wake_march (0.0684 ✓) is marched, so xe0 does not reach it. The two free passes I count are plane_wake and wake_march; mix0 is marked †, so it counts as failed.
2. **KKH.** The KKH data arrived at 633fdde (8 Dec, 17:02). The wall-split rule is older: curved channel 0bca321 (06:02) and R32 87fd8e2 (16:35). The R16 scan log does not print KKH. In R40, an imported-stress alternative was tried on KKH and rejected ("not part of the principle"). The principle's own path was not changed. Benchmark v3 (11 Dec) dropped the KKH moving-wall rows after the Principle's misses there (+11%, +55%) were already known.
3. **Fitted once.** κ, A and p were fitted three times: 46e2d60, again in step 1 of 2a1edec (0.4058/25.95/0.6597, as the log shows), and 8ba34779. q and c have their scripts and logs in the same commits (2a1edec, cfd6dbe). cfd6dbe also brought in the APG data and the cap itself. Arithmetic check: 38/42 of 57 and 5/5 of 19 follow from wall 20 (KKH 3), bl 21/25 and free 2. Moving free shear to calibration gives 40/44 of 68 and 3/3 of 8.

**JUDGE FINDINGS CHECKED**
1. **Free shear.** CONFIRMED in outcome, with two corrections. (a) "Adopted after the log printed" cannot be established, because everything is in one commit. What the record supports is "in view", which is the same standard as A2. (b) "xe0 decides the only two never-seen free passes" is NOT SUPPORTED for S:wake_march, because the march does not read xe0. That row is exposed through (a), and because R50 used the march to pick the branch. The 3/3 of 8 result stands.
2. **s picked from a printed grid.** CONFIRMED. The s=0.5 line of local_damping.log equals the frozen κ, A, p. The 0.408/26.4/0.634 values were not adopted.
3. **A2, A1 and A3 are calibration; A4 goes further than stated.** CONFIRMED. The R04 log prints Couette and open channel, and the three κ/A/p fits are as cited.
4. **The split reproduces.** CONFIRMED by arithmetic from family totals and the scorecard marks only. I did not rerun the 76-row rebuild.
5. **No hidden refit.** UNCHECKED: I did not rerun `git log -S` or `verify_logs`.
6. **Constants identified correctly.** CONFIRMED from the fit commits and logs.

**MISSED BY THE JUDGE**
- **Consistency of the finding-1 standard.** Worded as "an alternative was printed beside the row's band", it reaches KKH through R40. Worded as "the choice that governs the row was first fixed in a commit that showed that row's outcome", it reaches all 11 free rows and no KKH row. The second wording is the one that holds up, and the judge should state it explicitly; under it, KKH stays never-seen. The judge listed this as not checked.
- **KKH 3/3 means the three fixed-wall rows only.** The moving-wall rows were excluded at v3 after the Principle's moving-wall misses were known. The committed reason is conditioning (kkh_conditioning.log). The claim should name the exclusion.
- **Scope of the never-seen evidence.** It is one data set, one family, at Re_τ about 150. It is no never-seen evidence for boundary layers or free shear.

**STORAGE:** ok. The first line is "# Judge report: principle-c1 calibration", the report names commit 72354284, and no text from an earlier report is mixed in.

**NOT CHECKED:**
- No `verify_logs` replays. Time was spent on the provenance checks instead.
- The R109/R115/R116 per-row chain was not rebuilt.
- I did not check whether the free-shear `umin_rel` 1e-2 harness value was chosen with free data in view. It would not change the split, because free shear is already calibration.
