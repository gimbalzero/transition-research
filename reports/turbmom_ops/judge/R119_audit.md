# Judge AUDIT: R119

JUDGE REPORT  mode=AUDIT  item=R119  commit=20262a33 (branch claude/r119-baseline-r118-rows; reservation 8df5bbc; files read from the copy /tmp/claude-0/s/755704392552/scratchpad/r119_audit, git run read-only in /home/user/transition-research)

VERDICT: UPHELD WITH LIMITS

Reason: the test that ran is the one frozen at 8df5bbc. I recomputed every row verdict, both counts and both medians independently, and they reproduce. Two smaller problems remain: the findings bullet leaves out caveats the gate asked for, and "byte for byte" is not shown for the ZPG log.

FINDINGS (most serious first)

1. **The findings bullet is stronger than the evidence** (R119.md, findings-bullet paragraph near the top).
   - It says "c1 beats it on the 57 comparison rows by the frozen rule" but leaves out three things:
     - c1's side of the comparison was already seen;
     - this is not a ladder step;
     - the same spec did not beat the textbook on ladder steps 3 and 4 (turbmom_ladder.log:130 gives 2 vs 3; :195 gives 13 vs 22).
   - §12(b), §13 and the index line do carry these. The bullet is the line most likely to be quoted without them.

2. **"Byte for byte" for the ZPG log is not shown** (§13 deviation, §14).
   - `tools/verify_logs.py` prints OK when numbers agree within relative 1e-2 or absolute 0.1. That is not byte identity.
   - I confirmed byte identity myself, under numpy 2.5.3 (`.venv` now holds 2.5.3, scipy 1.18.1), for wake, pipe, cp, apg and summary: direct runs, then `cmp` against the committed logs.
   - The regenerated JSON files are byte-identical to 20262a33 for all four short scripts.
   - The ZPG log was not replayed (skipped, as instructed). Its byte identity under 2.5.3 rests on the author's claim.
   - Disclosed and not material: the numbers reproduce, and the ZPG level differences are at most 0.062%.

3. **Margins are not set against the uncertainty yardsticks** (no section does this).
   - The gaps between the two columns are larger than the bands and the 2.4-point near-wall difference:
     - Sillero, HRTF and Nagib: about 4.3 to 5 points;
     - Cheng: 11 to 13 points;
     - Superpipe: about 5.5 points, in the baseline's favour.
   - The textbook's individual misses on the ZPG sets are narrow: 0.7 to 2.6 points beyond the band edge (HRTF +3.68 to +4.68 against ±3). That is comparable to the 2.4-point near-wall difference.
   - HRTF supplies 14 of the 16-row lead: one facility, two probes, u_τ probably inferred from the log law.
   - The per-data-set reading in §11.3 is the fairer one: c1 wins Sillero, HRTF, Nagib and Cheng; the baseline wins Superpipe; Eitel-Amor, Rkein and the round wake are ties. It is given only as a reading.

4. **The summary script was written after the outcomes were visible** (summary.py first appears at c8b50e6, after the 05c2da4 logs).
   - It implements §5 exactly, so this left no lever. My independent recomputation of z = max(0, (|err| − b)/b), with no value counted as z = ∞, gives the same results.

5. **Process deviations, all disclosed in §13-14:**
   - The ZPG run was launched from the working tree before cfb3362. The launch was at 16:45:52Z and the commit at 16:46:18Z.
   - Two intermediate commits had check_repo red.
   - The `.venv` held the wrong numpy pin.
   - The `.runs` file records one fresh launch, and the run record shows "DONE exit 0".

Checked and correct:
- **Diff of the frozen text** (`git diff 8df5bbc 20262a33`):
  - §1-10 are unchanged except the status header and the gate-required §7 correction, which is struck through and marked in place.
  - `src/`, `tools/` and `constants/` are unchanged.
- **Scripts against the frozen calls:** the five scripts are R118's c1 calls with MP replaced by TB. The spec matches turbmom_ladder.log:15.
- **Rows and classes:** all 60 headline and 11 Int rows are present. No CAL row appears in the textbook column, and all c1 comparison rows are marked calib "ns".
- **Row verdicts against the bands:** every PASS/FAIL(band) row agrees with its band. Statuses:
  - Sillero 0/5, Eitel-Amor 7/7, HRTF 0/14, Nagib 0/3, Superpipe 10/12, Rkein 0/11, Cheng 0/4, CPQS 0/3, round wake 0/1. Total 17/60; Int 5/11.
  - Rkein: 5 FAIL(band) and 6 FAIL(levels differ).
- **Comparison:** c1 33/57 against 17/57. On the shared rows there are 47 (57 minus the 10 Rkein rows with no value in one column). Medians are c1 0 and textbook 0.29634. Both conditions of the frozen rule hold: c1 BEATS.
- **ZPG JSON against its log:** all 34 rows agree on err (2 dp), class and status.
- **Write-up numbers:** every quoted number in §11-12 matches the logs (Superpipe from Re_τ 25279 on, the Cheng −11.90 to −14.59 range, CPQS, wake S 0.0289, Rkein level differences 5.6 to 14.5%).
- **Gate limits a-e and finding 7 (labelled f):** all carried (§7, §12, §13, `.runs`).
- **Forbidden claims:** none made. No ladder step, bar change, S-A or k-ω ranking, or claim of blindness on c1's side. S-A and k-ω counts are marked scale only.

WHAT THE RESULT MAY CLAIM:
- The textbook column: 17/60 headline (Eitel-Amor 7/7, Superpipe 10/12, none elsewhere).
- c1 beats the baseline by the frozen lines.md rule on the 57 rows (33 vs 17; median |z| 0 vs 0.296).
- Cheng and CPQS run 12 to 20% low on the frictionless branch.
- All of this is an in-house interim reading.

WHAT IT MAY NOT CLAIM:
- A ladder step, a bar change, or a win over S-A or k-ω.
- Blindness on c1's side.
- That the lead is independent of HRTF's 14 correlated rows, or that the ZPG misses are robust beyond the near-wall-treatment spread.
- Any physics on Rkein, validity of λ_axi for the wake, or anything in SU2, 2-D or 3-D.

REQUIRED CORRECTIONS (wording only, not blocking):
- (i) Add "c1 side seen; not a ladder step; c1 did not beat the textbook on ladder steps 3-4" to the findings bullet.
- (ii) Replace "byte for byte" with "within verify_logs tolerance" for ZPG, or show a byte comparison.

NOT CHECKED:
- The ZPG replay (long run; skipped as instructed).
- pytest and check_repo.
- The R118 c1 values themselves (taken from R118's verified JSON).

How I ran the replays: `tools/verify_logs.py` with the default `--jobs 1` instead of `--jobs 2`, because `--jobs >1` creates git worktrees and the copy is not a git repository. All five short scripts gave OK. Their regenerated JSON files overwrote the copy's files with identical bytes; nothing in the repository was written.

UPHELD WITH LIMITS. Required corrections: (i) and (ii) above.
