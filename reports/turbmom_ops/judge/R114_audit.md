JUDGE REPORT  mode=AUDIT  item=R114  commit=065cda972b96996b2d5b28a12bc4c1dcec4d580c
VERDICT: UPHELD WITH LIMITS
The frozen recipe was applied unchanged, and the marks and the 0/5 counts recompute from the committed logs under the frozen scoring rule. Three things limit the result: some wording overstates the misses, the bar-wiring paragraph is out of date, and the k-ω step cell (the only cell whose replay could still change its mark) has not been replayed.

FINDINGS (most serious first)
1. Overstated miss sizes. R114.md:6, 9-10 and 301 say "hill and hump miss by 60% and 35%" and "every hill and hump value is outside its band by 35% or more". Measured from the upper band edge, the hump S-A value 0.6066 is +23.8% (it is +36% only against the band midpoint), while the hill is +61.6% from the edge. So the two figures use different reference points, and the "35% or more" sentence is false. Fix: give each miss from the nearest band edge (hill S-A +62%, hill k-ω +57%, hump S-A +24%).
2. The bar paragraph (C2) is stale. Benchmark v5 (d9e1bf3, 2026-12-15 17:19) was committed after GO (9394753, 15:57). Under v5, progress.py shows only the scores in turbmom_r113_rescore.json, and those already have sep = 0 for S-A, k-w 2006 and every other column. An `extra_logs` entry would therefore change no shown number. The "R109 audited reading would not go stale" text describes v4 and must be restated for v5.
3. Unreplayed cells. verification.md has no R114 row.
   - Step k-ω L2 (6.698, 1.5% above the band, † at +6.58%) has no replay. origin/claude/sep-yardstick-a2 has committed iterations up to 600 only (the write-up says 875+). The A2 history matches the primary at iterations 200, 400 and 600.
   - This is the one cell where a different replayed value could flip a mark, so "k-ω 0/5" is PROVISIONAL.
   - S-A L2: A2 produced a byte-identical log after three resumes (I checked with git show). That branch is not merged, and the "different container" claim cannot be checked from the repository.
   - The hill 192 replays (S-A and k-ω) are owed.
4. Scoring of the S-A step. 6.1099 is in the band. However, the level-2 solve limit-cycles to the 4000-iteration cap (dvel 2e-4 to 2e-3), and the three-grid Richardson value 5.880 is outside the band.
   - The yardstick may say: "S-A step: no converged level-2 value under the frozen recipe; counts as failed by the benchmark rule."
   - It may not say "S-A fails the step" or "S-A passes the step".
   - The 0.01% agreement with the fast solver (6.1107) does not lift the *, because no result may rest on the fast solver.
5. Rows with no solver. "Counts as failed" for NACA 4412 and the cylinder is a benchmark convention (progress_benchmark.json note) that records a gap in this code: no C-grid or far-field boundary, steady solves only. It says nothing about either model, and the repository holds TMR S-A NACA 4412 data (f2c3702). The scoreboard should read "not run: this code has no solver for the row (scored 0 by benchmark rule)". "The reference models score 0/5" needs "this code's" in front.
6. Cylinder row name. The table log prints "circular cylinder Re_D 3900 L_r" in place of the benchmark's row name (disclosed). If the fix on main changes the prefix to "cylinder", this log will not match ("circular…" does not start with "cylinder"). Either rename the benchmark row in a new version, or regenerate and re-verify the table log after the fix.
7. Post-GO change to the table script (a830f6b). It adds the LOGNAME and REFS lines, which are printed for information only; the mark logic in `cell()` is unchanged.
8. Freeze checks (all passed). `git diff` of src/ and validation/turbmom_sep_*.py between 9394753 and every launch commit in the 12 `.out.runs` files is empty. Every launch line is in run_resumable.sh's format.
   - The resume check (b7271cc, 15:56) was committed before the first launch (15:58). It covers rans2d S-A and k-ω with Anderson 8 on step level 4, and rans2d_curv on the hill and hump drivers.
   - The `ckpt=None` default path is unchanged.
   - Limitations: the check uses small grids only, and checkpoints are written every 5 min where orchestration.md:107 says "after each iteration". The reservation declares this, and it does not change the arithmetic.
9. Marks recomputed by hand, all as printed:
   - Grid changes: −1.34%, +6.58%, +0.33%, −0.12%, −0.69%.
   - Hill k-ω 192 ran 12 rounds with U_b between 0.99995 and 1.00004, never reaching |U_b−1| < 1e-5, so the 1e-8 solve never ran and the * is correct.
   - Hump k-ω 205 diverged at about iteration 400 (dturb 7.5e16).
   - C5(e) counts sum to 5 per column.
10. CFL3D comparisons:
    - Hump: L_b +0.13%, x_sep +0.09%, x_reat +0.10% (our 409x109 against CFL3D's 817x217). This supports "consistent with CFL3D".
    - Step: +0.72% against 6.066, but from a capped solve on a Cartesian incompressible set-up with observed order 0.44, so it is consistent but not verified to grid convergence.
    - Hill: no code reference.
    - k-ω: −1.72% against 6.815 is information only (same model variant not shown).
11. The GATE report's verdict string "PASS WITH CONDITIONS" is not a GATE-mode verdict. The conditions were adopted before the runs, so this is a process note only.

What I ran: `tools/verify_logs.py --jobs 2` on turbmom_scorecard_sep, sep_hill_sa_96, sep_hump_sa_205, sep_hump_kw_205, sep_hump_kw_409 and sep_resume_check: all OK at 065cda9 with numpy 2.5.3 and scipy 1.18.1 (pinned). I also read the git diffs, run records and A2 branch noted above.

REQUIRED FIXES
1. Correct the miss percentages and the "35% or more" sentence (index line, findings bullet, verdict paragraph).
2. Rewrite C2 for benchmark v5: wiring changes no displayed number.
3. Word the S-A step as "no converged value; counted failed", and the no-solver rows as a gap in this code.
4. Record per-cell replays in verification.md. Keep step k-ω L2, hill S-A 192 and hill k-ω 192 PROVISIONAL until they are replayed, and quote A2's S-A L2 identity with its branch SHA.
5. Fix the cylinder name in a way that keeps this log parsable, then re-verify the table.

WHAT THE RESULT MAY CLAIM: on the step, hill and hump under the frozen recipe, with marks, this code's S-A and k-ω 2006 give no countable pass. Score 0/5 per column under benchmark rules. This code's S-A hump matches CFL3D to about 0.1%.
WHAT IT MAY NOT CLAIM: that S-A fails or passes the step; that the models fail NACA 4412 or the cylinder; published-model scores; k-ω fidelity to CFL3D; any bar movement; verification PASS for the unreplayed cells; anything about a law.
NOT CHECKED:
- verify_logs replays of step sa L3, step kw L3, hill kw 96, hill sa 192, hump sa 409 and the long cells (time; the hill 192 cells needed more than 10 min).
- The C1 1e-4 hand comparison of my replays (verify_logs compares at 1e-2 only).
- Container identity of A2.
- Band spreads in the data READMEs (taken as frozen in v5).
