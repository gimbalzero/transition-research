# Files for the audit of box D's words (first written 26 December, before any word was printed)

Paths without a folder are in `reports/turbmom_ops/push/exact-check/`. *Truth library* means branch `claude/push-truth-library`, *coordinator's branch* `claude/upbeat-ptolemy-prz23u`.

| What | Where |
|---|---|
| Frozen plan with C1 to C4, its two dated departures, the lines and checks | `plan.md` |
| Amendment F: F-a to F-e, what may and may not be said, the label (F-c) | `amendment_F.md` |
| Later ruling on releasing D and C (R1 to R6; R4 is entered in F-e) | coordinator's branch: `reports/turbmom_ops/judge/push_truth_library_CD_release.md` |
| The two gate reports | coordinator's branch: `reports/turbmom_ops/judge/push_exact_check_gate.md`, `push_exact_check_amendment_F_gate.md` |
| Terms of use of the simulation data, state of the marks | truth library: `reports/turbmom_ops/push/truth-library/howto.md`, `status.md` |
| Program that sums, evaluates the form and gives the words | `src/turbmom/exact_check.py`, `tools/exact_check.py`, `tools/exact_check_chain.sh`, all at 7500659 |
| Simulation program and its checks | `src/turbmom/chdns.py`, `tools/chdns_run.py`, `validation/turbmom_chdns_checks.py` and `.log` |
| Controls on made-up fields, K1 to K4; K5 | `validation/turbmom_exact_check_controls.py` and `.log`; `validation/turbmom_exact_check_second.py` and `.log`, `second_code.md`, `second_code/` |
| Tests | `tests/test_exact_check.py` |
| Digits the numbers with the cap hold on other processors, and whether the words feel it | end of `second_code.md`; `second_code/cap_line.py`, `logs/cap_line.log` |
| Making box D | `logs/D_made.log` (commit 7694e8d, command in its first line) |
| Sums and form runs | `logs/D_forms.log` (commit 7500659; settings, energy made, uncertified maps, sha256 of each form file) |
| The two starts that ran out of memory | `logs/D_forms_first_start.log` (6ce4e8f), `logs/D_forms_second_start.log` (44f0784) |
| sha256 of the 40 block sums and 10 form files | `logs/D_sums.sha256` |
| The words | `logs/D_word.log` (commit 92a3279, 26 December, 18:26 UTC), from `python tools/exact_check.py word runs/exact/Dsums`, without `--low` |
| A first start of the same command, killed for lack of memory in E4 beside box C's sampling; it printed E1 to E3, three rows of E4 and no word | `logs/D_word_first_start.log` |

**Not in git, too large; on Aurelio's machine only:** `runs/exact/D` (1240 snapshots) and `runs/exact/Dsums` (4.2 GB). A judge on another machine can read the logs and programs, but can repeat the word only after making them again
(about 1 h for D, 1.3 h for the sums and forms, 4 cores, 16 GB) with the commands in the first line of the two logs.

**C3 for D, done.** `cat runs/exact/D/snap_*.npz | sha256sum` gives 3ecfb82512ed71f89becb0198332c7d4deb422efb531cdc0094ea45375f52963, all 64 digits as in the truth library's `files.md`, 1240 snapshots on both machines.

**What an auditor should know**
- The blocks weren't all made by one commit: those finished at 44f0784 (before the second memory stop) were kept. The later change only leaves out a table the sampler doesn't use. One block, number 19, was made with both programs: same bits. The others weren't compared.
- `word --low` exists in the program and isn't used on D or C (judge).
- The program prints an older wording of the label, and only with `--low`. The label of F-c is written by hand beside the numbers.
- E1 may fail on Q3 from the number of modes alone (noted in the second gate report); by the plan that means "no answer" for it.
- Not run: the full test suite, CI on this branch's last commits, `tools/verify_logs.py` on the logs of D (they aren't validation logs). *Later:* the test suite was run, see "Not checked" in `report.md`.
- *Added after the words:* the order was box C's chain first (18:21:37 UTC, commit 92a3279), then `word` on D (18:24:41 and again 18:26:03 UTC). For the second start box C's chain was stopped by hand after 7 finished blocks, and resumed at 18:28:08 UTC. No program or setting changed between the two starts.
- The program at 92a3279 differs from 7500659, which made D's sums and forms, by the option for the pressure table on disk; `word` doesn't use it.
- "The wobble": the program compares the exact exchange *with* the wobble of the plane average against the one *without* it. It isn't a change of the form's r and d computed directly.

## Box C, for its audit (added 26 December, 21:55 UTC)
| What | Where |
|---|---|
| Start of the chain, sums and form runs | `logs/C_start.log`, `logs/C_forms.log` (commit 92a3279; stopped by hand after 7 blocks, resumed 18:28:08 UTC, ended about 21:43 UTC) |
| sha256 of the 40 block sums, 10 form files and `run.txt` | `logs/C_sums.sha256` |
| The words | `logs/C_word.log` (commit e33de77, 21:48 UTC), from `python tools/exact_check.py word runs/exact/Csums`, without `--low`; run once, alone on the machine |

- The program that prints the words was changed after D's words and before C's: at 64 modes on C it would have built a pressure table of about 16 GB that it doesn't use (`pressure=False` in three set-ups, e33de77). Run again on D it gives every line of `logs/D_word.log` unchanged: `logs/D_word_new_program.log`. The first and last line of these logs (commit, exit) are written by the shell.
- C3 holds for C: all 64 digits, `amendment_F.md`. `runs/exact/C` and `runs/exact/Csums` are on Aurelio's machine only.
- D was repeated on another machine by Marguerita, bit for bit: `claude/push-exact-check-repeat`, b941598.
