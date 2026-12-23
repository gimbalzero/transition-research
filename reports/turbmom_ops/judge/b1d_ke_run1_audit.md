JUDGE REPORT  mode=AUDIT  item=B1D baseline k-epsilon, scored run  commit=a6c1c38b
VERDICT: UPHELD WITH LIMITS

The count of 16 of 110 reproduces from the sealed records, and no pass or near miss comes from grid, start or case input. The single rotation pass is a coincidence. At most 15 of the 16 passes are independent results, and most of them are weak tests or probable error cancellations.

**WHAT I RAN**
- **Seals.** `SHA256SUMS` and `SHA256SUMS.opened` all check. The run list has 74 starts and 74 written events, all attempt 1, output d8ae3b63de5f. Every record hash equals its run-list hash. All records carry one provenance: c75d57e3, with source and tool hashes equal to that commit.
- **Records.** 99 rows, 0 refused solves, 0 failed checks, 0 finer-grid labels. The largest correction is 3.7e-7 (held above 1e-5). The largest scaled residual is 1.6e-5 (limit 1e-4). `blind.json` reproduces: no held row.
- **Counts.**
  - The frozen reader and scorer give the same tables.
  - My own few lines give F1 7/35, F2 4/22, F3 1/27, F5 0/13, F6 3/7, F8 1/6, so 16/110. The first edition gives 12/112. At w/2 and 2w the counts are 11 and 22.
- **Re-solve.** I re-solved the 15 cases behind all 16 passes and both near misses, plus Superpipe 14f, with the committed code. Every value is identical to its record.
- **Order.** Records sealed 18439bbd (22:54:51), fixed text c995ef35 (22:55:59), values a6c1c38b (22:56:39). The last commit only adds lines below "Results". The quoted SPEC section 13 is verbatim. Source, tools, tests, rows and SPEC are unchanged since c75d57e3.

**FINDINGS**

1. (limits) **The F3 pass is a coincidence, not a success with rotation.**
   - The row is the unstable wall of the rotating channel at Re_b 31600, Ro 0.45: model 1446.6, measured 1445, limit 0.5%.
   - The model has no rotation term. It gives 1446.5 to 1446.8 at Ro 0.45, 0.9 and 1.2.
   - The same source's non-rotating channel at this Re_b has 1505 (`data/rotating_channel_dns/brethouwer2017_table1.dat`). The model is therefore 3.9% low without rotation, and rotation happens to lower this wall by 4.0%.
   - A model exact without rotation and blind to it would fail here. The same solve misses the other wall by 56%. The other 26 F3 rows miss by 11 to 360%.
   - `ke_score.md` prints "1 / 27" without saying any of this.

2. (limits) **The two KKH CP1 passes are one test.** The pressure gradient is imposed, so the force balance fixes one wall from the other. The page's caveat names CP2 only.

3. (limits) **Most other passes are weak or probably cancellations.**
   - *Wide limits:* Superpipe 18f (-4.1%, limit 5.5%) and 21f (-2.9%, limit 5.5%); sink Re_θ at K 2.5e-6 (-15.5%, limit 17.9%); annulus outer wall at 0.111 (-4.7%, limit 5.0%); Corenflos Poiseuille-type fixed wall (limit 3.9%, its moving wall misses by 12%).
   - *Contradicted source:* the Corenflos intermediate fixed wall disagrees with KKH by 4.7 limits (SPEC section 13).
   - *Annulus outer wall at 0.0244* passes at +0.4%, while the inner wall of the same solve misses by 30%.
   - *Supersonic CH15B, P15B and P15C* pass within 0.4%. At similar Re_τ the model's incompressible bulk velocity is 6.4%, 4.5% and 2.7% high, which is roughly 12%, 9% and 5% low in C_f. That points to cancelling errors. This is my inference; the cause is not established.
   - *Pipe DNS at Re_τ 3027, 6008 and 12055* are the more ordinary passes (+1.5, +0.8, +0.6%; limits 1.9 to 2.0%).

4. (limits) **The rise from 12 to 16 between editions comes only from wider limits.** The four rows are those three pipe rows and annulus outer 0.111. All four fail the first edition's limits (0.5% and 1%).

5. (minor) **Near the limit** (error divided by limit; no verdict moves):

   | Row | Scored | Finest grid | Tensor form of E |
   |---|---|---|---|
   | annulus outer 0.111, pass | 0.956 | 0.957 | 0.974 |
   | pipe Re_τ 1972, miss | 1.082 | 1.093 | 1.087 |
   | Superpipe 14f, miss, just outside 10% | 1.102 | 1.104 | 1.102 |

   - The two starts agree within 6e-8 of the step-2 limit on every row.
   - The two-code difference is at most 5.7e-5, from my second gate (off-row cases).
   - Recorded inputs equal `rows.json` on all 99 rows.

6. (minor) **The headline 15.4% is not the mean of the ratios printed above it**, which is 16.9%. It averages family scores that are themselves averaged over flows. The page does not say so. F6 (45.8%, seven rows) supplies half of it.

7. (minor) **The w/2 and 2w counts lack their first-edition partners**, 9 and 19 of 112. SPEC section 13 asks for both editions beside every published count of passed rows.

8. (minor) **`answers.json` is not byte-reproducible.** The order of its flow keys changes between runs, so its hash printed in the tables does too. The answers and tables are otherwise the same.

**LAUNCH CONDITIONS**
- Met on the page or launch page:
  - c75d57e3, unedited, in a fresh output directory; no held row; no resume.
  - F4 "not run" with no family score; free shear "not run".
  - The false "pass" marks on checks 1 and 2 are corrected in the text.
  - Order of the residual limit, comparison hash and model-page dependence are all stated.
- I cannot verify the permission file. It was removed, and only `launch_ke.md` attests it.

**CALIBRATION**
- No row can be named as fitted. The 1974 paper was not obtained, and `baseline_ke.md` section 11 argues only from general knowledge.
- F8 and low-Reynolds-number F1 are possible calibration, not confirmed. Free shear is likewise possible but was not run.
- "15 of 104" (without F8) is correct arithmetic. It is not a count of unseen rows.

**WHAT THE RESULT MAY CLAIM** (quotable)
- "Launder-Sharma k-epsilon, with published constants and no correction, passes 16 of 110 wall rows (12 of 112 under the first edition). The 13 rough-wall rows cannot run and count as misses; injection/suction and free shear were not run."
- "On the same rows S-A passes 26, k-omega 2006 25, SST 18 and version 1 29 (18 of those on its own 45 calibration rows). On the 97 smooth-wall rows the counts are 20, 22, 15 and 29, against 16 for k-epsilon. No ranking is claimed on small differences."

The smooth-wall counts are mine, from the committed answers of runs 1 to 3.

**WHAT IT MAY NOT CLAIM**
- Any success with rotation or curvature, or that k-epsilon beats the others there because it has 1 pass and they have 0.
- That it is the best model for supersonic flow on 3 of 7.
- That it is worse than SST: 16 against 18 includes 3 rough rows SST can run, and on smooth rows it is 16 against 15.
- 16 independent successes, a blind or unseen test, or a complete 1-D score.
- Anything about F4, free shear, or k-epsilon models with corrections or wall functions.
- That the two codes' agreement tests the model page.

**NOT CHECKED**
- F4 rows: none opened. I removed F4 and F7 before using any row or answer file. Free shear stayed closed.
- The second code on the scored rows. I did not run it; its agreement is off-row only.
- The 1974 paper, and the source papers behind the targets.
- Re-solving the cases with no pass or near miss.

I removed my temporary worktree by its exact path and changed nothing in the repository.
