# Judge AUDIT: R117 ladder step 3

JUDGE REPORT  mode=AUDIT (narrow re-audit)  item=R117, ladder step 3  commit=fbf95d5
VERDICT: UPHELD WITH LIMITS. R117's frozen-criterion outcomes stand, but its step-3 verdict cannot be supported in either direction. The index line, §11.7, §12, §13 and the verification row must say "not determined (machine-dependent)".

What I ran: the wall-jet jobs from the ladder's own recipe (`LAD.PRIMARY` and `wj_dx` 0.0025, through `SC._call` and `SC.values`), for both `principle_lea` and `principle`. I ran them natively (AVX-512) and under the AVX2 emulation, in a copy at /tmp/claude-0/s/755704392552/scratchpad/judge_wj with single-threaded BLAS. Outputs are in /tmp/claude-0/s/755704392552/scratchpad/judge_wj/s/{native,avx2}_{lea,p}.txt.

FINDINGS
1. **The mark is not near the threshold; the value itself is not reproducible.**
   - y_m/y_½ for `principle_lea` (primary / `wj_dx` 0.0025):
     - AVX-512: 0.118113 / 0.121563, a 2.84% difference, so †x.
     - AVX2: 0.122244 / 0.121538, a 0.58% difference, so it is converged.
   - The primary value moves by 3.4% between the two machine classes. That is more than the 2% tolerance (`CONV`, turbmom_ladder.py:77).
   - `principle` flips the other way: AVX-512 gives 0.52% (converged), AVX2 gives 3.83% (†x), with primary values 0.11744 vs 0.12122 (3.2%).
   - So neither class's check result is a property of the rule. The recorded native cell (0.118†x) reproduces exactly.
2. **Q1: the step-3 verdict is not supportable.** It must read "not determined".
   - I recomputed the AVX2 case from the emulated cell: z = 0.39 enters (b), giving medians 0.528 vs 0.809 on 10 rows and (a) 4 vs 3, so BEATS. This matches nightly_drift.md:280-285.
   - The unqualified "does not beat" still stands in five places: R117.md:15 (index line), §11.7 (line 400, including "§7 expected a beat and was wrong"), §12 (line 432), the §13 table (line 445) and verification.md:130 ("ladder step 3 not beaten"). Only the §15 addendum (lines 531-536) qualifies it, so the record contradicts itself.
   - Even the AVX2 "BEATS" is a one-row margin. lines.md:153-155 says such a margin "cannot be told apart from the baseline's r = 0 mixing-layer artefact". No beat can be claimed on either class.
3. **Q2: the frozen ladder text does not decide this case.**
   - VERDICT_RULE (turbmom_ladder.py:65-75) only says that a row with a failed two-grid check has no value. The checks are the listed grid pairs (CHECKS, line 111). Neither the rule nor lines.md:121-158 mentions dependence on the machine or the rounding.
   - Importing "not converged" from R105 is not supported:
     - R105's verdict covers the r61 wall-jet rows (R105.md:159-162).
     - R105.md:121 says its rounding test checks S only, "so 'independent of rounding' does not cover y_m".
     - The bar's "counted as failed" (error_size.json, "left out of the numerics audit (Result 105)") is the bar's convention, not the ladder's.
   - Whichever treatment is chosen (no value on every class, or the mark test called ill-posed) adds a scoring rule. It is a versioned ladder change, and it must be applied to every candidate, `principle` included.
4. **Q3: PASS need not be withdrawn, but its row must be amended.**
   - Step 3 is a "reading" (R117.md §13), not a frozen criterion. The may-not-claim list (R117.md:457) already excludes a beat.
   - P86b″, P86a and P86c′ do not use this cell. P86c′'s sign holds on both classes (§15).
   - The PASS row must replace "ladder step 3 not beaten" with "not determined". It must also record that `turbmom_r117_ladder_step3` replays only on the AVX-512 class.
   - The earlier audit (R117_audit.md:33) and the referee (referee/R117.md:22) both affirmed "does not beat" from the committed log without checking the machine class. Their step-3 sentence is superseded.
5. **Q4: no script change can make the verdict line the same on both classes without changing a rule.**
   - Forcing the cell to no value, or dropping it, changes how a row is scored (finding 3).
   - P0 is excluded because the dependence flips a verdict (nightly_drift.md:81-82).
   - Changes that leave the rule alone only change the record:
     - List the script under the owner-approved RECORD mechanism (P1, `validation/records.txt`), with the class dependence stated.
     - Or stop printing the machine-dependent verdict line, as in the unify_length precedent. That precedent also hides the verdict.
   - Both need the coordinator or owner. The CI line stays red until one is chosen.
6. **The brief is inaccurate for `principle`.** In turbmom_ladder.py the step-3 verdict for `principle` does not flip. It is "does NOT beat" on both classes, because (a) is 2 vs 3. Only criterion (b) flips (0.648 vs 0.809 yes, against 0.668 vs 0.628 no; diff of .log and .x86v3-haswell.log, line 130). R117 §7 (line 215) quotes the AVX-512 medians for `principle` without saying so.

WHAT THE RESULT MAY CLAIM:
- That step 3 for `principle_lea` is not determined: the wall-jet y_m/y_½ cell is not reproducible across machine classes.
- That the candidate does not beat the textbook baseline overall, because step 4 is lost (13 vs 22 in turbmom_ladder.log; not re-run here).

WHAT IT MAY NOT CLAIM:
- "Does not beat" on step 3.
- A step-3 beat.
- That §7's expectation was wrong.
- That item 9′ "loses" the cell's convergence.

NOT CHECKED:
- The full 13-minute step-3 replay on either class. I reproduced only the wall-jet cells; the other ten rows on AVX2 are taken from nightly_drift.md.
- The step-4 carry-over via P86a.
- Other runner classes.
