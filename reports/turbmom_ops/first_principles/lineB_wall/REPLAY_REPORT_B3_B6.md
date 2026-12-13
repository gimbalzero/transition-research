# Replay of LOOPB3 to LOOPB6 (one opus/medium subagent, turbmom-verifier), stored verbatim

Pinned commit 8b3f83c. Report text follows unchanged.

REPLAY REPORT, LOOPB3 to LOOPB6 (line B, wall). Screen-grade sandbox work. Read-only: nothing edited, committed or pushed.

Overall: all four committed logs reproduce byte for byte. Every freeze was committed before its script and never edited. My independent evaluation of the LOOPB5 birth formula agrees with the script's `births` on an anisotropic population.

Worktree problem: this worktree is not isolated. HEAD moved from 8b3f83c to df9fbc4 during my run. The new commit is at 11:08:27 and adds LOOPB7_FREEZE.md and LOOPB8_FREEZE.md. An untracked fpB7_home_rate.py also appeared. Neither is mine. `git diff 8b3f83c df9fbc4` is empty for the freezes, scripts, logs, fpB1 and data/, so the replays stand for 8b3f83c.

SETUP
- SHA at start: 8b3f83cc470cc8cb48ab56bc7baeeea4310abd78, branch claude/fp-b-wall, clean tree.
- ENV: OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1, 4 cores.
- Command, run from inside lineB_wall: /home/user/transition-research/.venv/bin/python <script> > /tmp/claude-0/s/815875604617/scratchpad/replay/<name>.out, then cmp and diff against the committed .log.
- verify_logs and pytest: the assignment did not specify how to run them, so I did not run them. tools/verify_logs.py has no entries for first_principles/lineB_wall.
- My check scripts: /tmp/claude-0/s/815875604617/scratchpad/replay/aniso/ (check.py, control.py, control2.py).

ITEM 1, FREEZE ORDER: PASS for all four. Each freeze and each script has exactly one commit.
- B3 and B4: freeze 98d5768 at 10:23:50. fpB3_active_ratio.py in 653dc7b at 10:25:31. fpB4_localised_foot.py in e2e16f1 at 10:28:28.
- B5 and B6: freeze d4f4285 at 10:45:22. Both scripts in a08122a at 10:49:08.
- The fpB5 log was committed twice: abefd36 (partial), then 8b3f83c (complete). Both come after the script.

ITEM 3, REPLAY: PASS for all four. No numbers changed.
- fpB3: stdout identical, exit 0.
- fpB4: stdout identical, exit 1 (frozen FAIL).
- fpB5: stdout identical, 33 lines, empty stderr, exit 1 (frozen FAIL).
- fpB6: stdout identical, exit 0. Stderr has only the known RuntimeWarning at line 63 (`r = uv / vv`).

ITEM 2, FREEZE TEXT AGAINST CODE. Thresholds, limits, windows and scored numbers match in all four. The differences:
- B3, Re_tau source: the code takes Re_tau from the data, never from the file header.
  - Pipe uses the largest y+: the 1140 file gives 1117, while its header says 1132.2.
  - Other flows use y+ divided by y/delta at the outermost point. Channel 950 gives 934, the same as its header.
  - This moves the upper window edge (0.15 Re_tau) slightly for the pipe. It does not change which sets are scored.
- B3, other points:
  - The extra |y/delta| < 0.15 cut duplicates the y+ limit for internal flows. For boundary layers it is the frozen 0.15 delta_99 (the column is y/delta_99).
  - Limits are coded as <= where the freeze says "within" and "smaller than".
  - The 16 scored sets are exactly the frozen list. uv columns (signed or r.m.s.) are read correctly per file.
- B4: no difference. I also checked by finite differences that the damping d(y), its derivative and U'' are correct in both halves of the channel.
- B5 (a): the T4 refinement scans the fine grid only at s within 0.1 of the base-grid s*, not the whole range 0.2 to 2.0. So "same s* on both grids" is checked only locally.
- B5 (b): B5-b computes mean(rho_ww)/mean(rho_uu) over 5 geometrically spaced c values in the window. The freeze says "window mean of rho_ww/rho_uu" and gives neither the number of points nor which order to take the mean and the ratio in.
- B5, matching: T1, T2, T3, the 15% and 30% limits, the s grid and the grid sizes match.
- B6: sets, sub-windows, the 3% limit and the half-spread limit match. The "against the LOOPB3 limit of 10%" check on the unused sets is printed, not flagged; the freeze lists it as reported only.
- B6 provenance: data/bl_zpg_sillero2013/README.md says stations 4000 and 6500 "were already committed as raw files in data/wall_budget_dns/zpg_sillero/". The freeze calls this data set unused. 6500 is the only scored Sillero station.

ITEM 4, ANISOTROPIC BIRTH CHECK: PASS.
- Population: Phi(p) = P(p) A P(p), with A = diag(2, 1, 0.5) and 0.3 at A[0,1] = A[1,0].
- My evaluation: written independently from the freeze formula with closure Q2 (p on the 60-degree circle, q = k - p, explicit index loops).
- Directions: 12, namely the three axes, (1,1,0), two fixed vectors and 6 random ones.
- Comparison: both sides normalised by the total trace. The script was called as Shell.births(dens, kh, wt=1), with dens = Phi at the bin centres.
- Same binned population, 4000 circle points on both sides: largest relative difference 3.8e-4 on the 24x48 grid and 2.2e-4 on 72x144. The formula and the index pairing of the second term agree.
- Pairing note: for a symmetric Phi the swapped pairing gives the transpose, and the circle sum is symmetric, so the two pairings cannot be told apart. My unsymmetrised F has asymmetry 1.4e-15.
- Against the exact continuous population (script's 48 circle points), the difference is direction-binning error that shrinks with the grid:
  - 24x48 (scored base grid): largest 7.6%, median 1.8%, per-direction trace error up to 6.5%.
  - 36x72 (refined grid): largest 5.1%, median 1.6%, trace error up to 4.4%.
  - 72x144: largest 2.7%, median 0.8%, trace error up to 2.4%.
- 48 circle points alone are exact for this population (difference from 4000 points: 3e-15).
- Example at k = (1,0,0), trace-normalised (vv, ww): exact 0.5796, 0.4204; code on 24x48 0.5637, 0.4363.

ITEM 5, NOTES_B.md AGAINST THE LOGS: PASS.
- B3: table means and ranges, worst error 9.9%, slope -0.021, Couette 507 at +15% and channel 550 at +12% all match.
- B3, one small inexactness: the boundary-layer ratios at Re_tau about 1000 are quoted as "0.53, 0.185, 0.28, 0.13". The log gives 0.529/0.186/0.285/0.132 at 974 and 0.534/0.185/0.281/0.132 at 1043, so the quote mixes the two sets.
- B4: 1.07, -0.286, -0.306, the errors +130%/-68%/-27%, S2 at 1.8%, S3 at 4e-4, variants 1.00 to 1.04 and -0.14 to -0.65, and rho_uu 0.62/0.12/0.03 all match.
- B6: the flow values, 2.5% and 7.1%, 0.744 (+6.6%), 3 to 6 inner points, and the unused sets at +4 to +6.5% and +0.5 to +1.8% all match.
- B5: the 10:54 paragraph matches (0.782, refined 0.788, 1.009, 0.55, 0.85, T4 at 1.6% with s* 1.1 against 1.2, the B5-a errors). The earlier "RUN NOT FINISHED" paragraph is marked as superseded in the file itself.
- NOTES line 202 says the possible coding error in births is "still unchecked". Item 4 above answers it.

I left verification for the integrating parent to record.
