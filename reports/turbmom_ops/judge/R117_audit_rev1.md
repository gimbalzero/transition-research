# Judge AUDIT: R117 (rev1)

JUDGE REPORT  mode=AUDIT  item=R117  commit=5dd18d2f8a59e95b7d49dc0ffe06b09d4e3997a2
VERDICT: UPHELD WITH CORRECTIONS

All 7 corrections from the first audit are made, and the new supplement replays exactly. Three small text faults remain. None changes a verdict. Two of them understate how the r 0 outcome relates to committed material and to §5's frozen expectation.

**What I ran**
- A scratch clone at 5dd18d2: /tmp/claude-0/s/755704392552/scratchpad/r117_judge2.
- `python3 tools/verify_logs.py --jobs 2` on `turbmom_r117_supplement.py` and `turbmom_r117_mix.py`. Both came back OK. Output: /tmp/claude-0/s/755704392552/scratchpad/r117_verify2.out.
- `tools/constants.py`: exit 0.
- `git diff 9d0b57b 5dd18d2 -- src`: empty. Only `tests/test_progress.py` changed, from the merge of main.
- `git diff 43f8d0c 5dd18d2 -- R117.md`: only the status and index header changed, and §11 onward was added. §1-§10 are untouched since the freeze.
- `git diff a461edd 5dd18d2` on the identity and mix logs: only `_sec` timings and source-hash lines differ.

**Corrections checked**
1. **Run, not just declared.**
   - Supplement A: BL R2y, 6/6 identical, 0 departures.
   - Supplement B: four F8 levels × 5 cases, 20/20 identical, 0 departures.
   - The F8 levels in `turbmom_r117_common.py` (apg_clip on; apg_dx 0.005, 0.0025, 0.00125; bl_n 639) match R116.md:5 and :218.
   - C/C2: 74 cells, 69 identical, 5 differ. Passed T 32/74 and L 33/74. `SC.unconverged` gives 0 lines.
   - All of this matches the log, and the log replays.
2. Done.
3. Done. R115 F8 and A86.3 are cited. "Defect of the state" is withdrawn as an interpretation.
4. Done.
5. Done.
6. Done (principle_lea.json diff checked):
   - the stencil is labelled numerical;
   - the vertex formula is labelled exact;
   - the clip is labelled chosen;
   - the three structural choices are registered as chosen.
7. Done. The status line is fixed. The rival-B windows (1.6226-1.6266 and 1.6244-1.6264) equal §4b's frozen R_ext ranges.

**Against the frozen predictions**
- **S:mix0 does not contradict P86a.** D86's §5 table (derivations.md:15443) lists r 0 under "move", not "identical". D86:15496 froze "S:mix0: no prediction".
- **The bar claim holds.** The bar has T failing S:mix0 (r113_rescore.log:152: F7 0.2038, FLOOR/GRID). So "bar's pass count not lowered" is correct.

FINDINGS
1. **R117 §5 (frozen expectation) is not marked as missed.** §5 reads: "+2 cells … Every other cell is unchanged."
   - In the raw full table, S:mix0 goes from pass (0.0769) to fail (0.3927). The net change is +1 (32→33), not +2.
   - §14 C reports the numbers but never says that §5's expectation failed in that table.
   - On the bar, L's F7 reading of S:mix0 was not run. So "unchanged on the bar" rests on T already failing.
2. **"r 0 (new reading)" (§14 C) is inaccurate.**
   - The ladder log committed at f110117 already showed L's r 0 at 0.3777†x (`turbmom_r117_ladder_step3.log:59`).
   - §11.7 still describes this only as "stays not converged (0.3777†x)". It does not mention the jump from today's value.
   - The textbook baseline's own stagnant-side runaway artefact is in the same log (lines 77-82) and is not mentioned beside it.
3. **The S:mix0 values are not grid-converged.**
   - L reads 0.3927 at FULL and 0.3752 at MIX_CONV (4.5% apart); T reads 0.0769 and 0.0681.
   - "SC.unconverged: 0 lines" checks only the solver stop tests (scorecard.py:1069-1081), not grid convergence. The write-up does not say otherwise, but it should not be read as converged.
4. **The P86a count is inconsistent.** The index line and the §13 table still read "69/70", while §14 says 95/96.
5. **Minor, not R117 text.**
   - The previous audit file opens with "VERDICT: UPHELD WITH LIMITS" and ends with "UPHELD WITH CORRECTIONS". The status line quotes the latter.
   - The D86.P86d evidence range in `claims/D86.json` (0.18-0.19) does not encode the fail.

WHAT THE RESULT MAY CLAIM:
- Everything the first audit allowed.
- P86a identity on 95 of 96 jobs.
- Identity with 0 anchor departures at BL R2y and at every bar F8 APG level, so A86.3 holds wherever the bar reads APG.
- In the fresh full scorecard: 5 of 74 cells change, and the raw pass count goes 32→33.

WHAT IT MAY NOT CLAIM:
- The §5 "+2 cells, every other unchanged" as met.
- Novelty of the r 0 runaway.
- A converged S:mix0 value for item 9′.
- Any bar statement for L's S:mix0 at F7.
- Support for A86.1 over rival M.
- Blindness, a held-out reading, or R11/SU2.

NOT CHECKED:
- `turbmom_r117_identity.py` and `turbmom_r117_m18n_diag.py` were not re-replayed. Only their logs changed, and only in timings and hash.
- The ladder replay (13 min).
- pytest.

UPHELD WITH CORRECTIONS
1. In §14 (or §13), state that §5's frozen expectation "+2 cells, every other cell unchanged" was not met in the raw full table: the net is +1, because S:mix0 goes from pass to fail. Also state that L's F7 reading of S:mix0 was not run.
2. Replace "new reading" for r 0. Say that the value was already in the committed ladder log (0.3777†x) and that §11.7 understated it. Note the textbook baseline's similar stagnant-side runaway artefact.
3. State that the S:mix0 values are not grid-converged (4.5% between FULL and MIX_CONV), and that `SC.unconverged` checks stop tests only.
4. Make the P86a count in the index line and §13 read 95/96 over all identity jobs run.
