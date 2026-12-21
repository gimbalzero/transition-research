# Judge AUDIT: R118

JUDGE REPORT  mode=AUDIT  item=R118  commit=6eec55ef
VERDICT: UPHELD WITH LIMITS
Every row verdict follows the frozen §3/§4 rule, and my recount matches the logs. Three sentences in the write-up go beyond what the logs show, and they must be corrected.

WHAT I CHECKED AND FOUND CORRECT
- **Same test.** `git diff 959aded6..6eec55ef` on R118.md touches only the status block, the index and findings lines, and the new §11-14. §1-§10 are byte-identical to the frozen text. `git diff e78a855 6eec55ef` shows no change to `src/`, `data/`, `tools/`, `turbmom_d70_t2p.py` or `turbmom_couette_poiseuille.py`.
- **Scripts match §3.** ZPG kwargs match `scorecard._job_ext` zpghi, with k-ω getting `closure="komega"` only. The pipe call matches the scorer's sigma path. The APG run imports D70's `rkein` and uses DXP/DXS. The CP P0 values match R32's `dns` dict, and the Cheng targets match `cheng2023_table1.dat`. The wake run uses `_SIM_CARRIED` with no `sim_stop`. `two_level` implements §4 exactly. The Int/Hd classes match the frozen station lists.
- **Recount from the logs.**
  - c1: 33/57 (band 14, levels differ 10).
  - k-ω: 25/44 (band 11, levels 8).
  - S-A: 19/53 (band 6, levels 23, not converged 5).
  - Blind rows: c1 5/5 (Sillero only), k-ω 4/9 (Sillero 0/5, Cheng 4/4), S-A 2/5 (Sillero only). These are exactly the gate's allowed sets.
- **Rows whose two levels differ by more than 2%** are never counted as passes. This covers Rkein in all columns, and S-A on Eitel-Amor (2 rows), HRTF (14) and Nagib (3).
- **Replay.** `tools/verify_logs.py` on pipe, cp, apg, wake and summary: all OK (4m42s, run serially in the copy because it has no git). The ZPG script (about 41 min) was not replayed. Instead I checked that all 102 rows of `turbmom_r118_zpg.json` match the log's status and fine error.
- **Gate limits and forbidden claims.** Gate limits 1-4 are carried in §13. There is no bar, README, SU2, goal.md forward-test or separated-flow claim, and no file outside R118 changed.

FINDINGS (most serious first)
1. **§12's Rkein diagnosis is contradicted by a committed log.** §12 says "The same march construction gave two-level agreement over 6δ in D70". `validation/turbmom_d70_t2p.log:70,72` shows the Rkein r91 segment with C3 FAIL for c1 (u_num 3.11) and k-ω (u_num 3.59). The non-convergence was already visible in a log cited in §7, before the freeze.
2. **"Four independent data sets" (§12) is overstated.**
   - The Nagib target is a Coles-Fernholz fit with κ 0.384 (`data/bl_zpg_oilfilm_nagib2007/README.md:8`).
   - The HRTF u_τ is probably log-law inferred (README caveat, frozen §9.8). §11-13 do not repeat that caveat.
3. **Rkein "fails every station" (index and findings lines).** Under the frozen rule these rows are "not passed", and most of them fail on level disagreement, not on band. In c1, 10 of 11 are "levels differ". The magnitudes (up to +61%) are numerically unresolved. At X=124 the base level is inside the band for c1 (+2.74%) and for S-A (+1.20%). The text must say that the errors are not resolved.
4. **Passes with thin margins (frozen-rule passes, but not distinguishable from the band edge).**
   - k-ω HRTF passes by 0.05-0.33 points (+2.95% at NSTAP 8402), while the HRTF u_τ caveat applies.
   - k-ω Cheng Re 4000: −2.70% against ±3%.
   - S-A Sillero 5000: fine +2.72%, but the base level is +3.92% (outside the band) and the levels differ by 1.15%.
   So S-A's blind 2/5 depends on the resolution used.
5. **"S-A is the only column within 2% on the Superpipe" (findings bullet)** compares columns on rows that are Cal-u for k-ω. The gate forbids a head-to-head ranking. The sentence must say k-ω's rows there are Cal-u, or be dropped.
6. **Procedure.**
   - Frozen §4 named the six APG marches for `run_resumable.sh`. They ran in the foreground (§13). This does not change any outcome, because the jobs are deterministic and nothing was restarted.
   - The ZPG "one launch, DONE exit 0" rests only on the commit message and §13. No `.runs` file is committed.
7. **Index line wording.**
   - "c1 holds C_f in every ZPG set" passes over the Int row Eitel-Amor 1375.8, which fails at −7.4%.
   - "The zero-friction Couette-Poiseuille" could be read as including CPQS, which is a calibration row for c1.
8. **Baselines.** k-ω and S-A are shown on the same rows. The mixing-length baseline is absent.

REQUIRED CORRECTIONS
- Correct finding 1's sentence in §12, citing d70 log lines 70 and 72.
- Drop "independent", and carry the HRTF and Nagib caveats in §12/13.
- Replace "fails" for Rkein with "not passed; errors not two-level resolved".
- Note the margins in finding 4 next to the blind counts.
- Qualify or drop the S-A Superpipe comparison.
- Fix the two phrases in the index line.

WHAT THE RESULT MAY CLAIM
- Per-column counts c1 33/57, k-ω 25/44, S-A 19/53.
- Blind counts c1 5/5, k-ω 4/9, S-A 2/5, restricted to Sillero (and Cheng for k-ω).
- All of it as an in-house interim reading on these rows.
- c1 is within 1.21% on all 29 headline ZPG C_f rows, with two-level differences ≤ 0.063%.

WHAT IT MAY NOT CLAIM
- A ranking of the columns.
- Any physical conclusion on Rkein.
- That the HRTF or Nagib passes are independent of the log law.
- Anything about the bar, SU2, 2-D/3-D, goal.md's forward test, or separated flows.

NOT CHECKED
- ZPG replay, for time; only the JSON-to-log consistency was checked.
- Iteration counts against the caps: the logs print only Y/N, and the replay reproduced them.
- Whether the HRTF in-facility probe spread exceeds the k-ω margin.
- The provenance of U_e(x) beyond `evolution.csv`.

Files: /home/user/transition-research/reports/turbmom_results/R118.md, /home/user/transition-research/validation/turbmom_r118_*.{py,log,json}, /home/user/transition-research/validation/turbmom_d70_t2p.log

UPHELD WITH LIMITS
