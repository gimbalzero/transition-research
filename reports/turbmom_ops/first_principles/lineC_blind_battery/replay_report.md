# LOOPC1 part A: replay report (subagent, stored verbatim)

Criterion A replay, LOOPC1_FREEZE.md part A. Screen-grade. I did not judge the physics.

Commit: 1a2fe57bf76950ba2b40009040c34ab10a220756, checked out detached ("Line C LOOPC1 part B: particle log and table (criterion B: DISCREPANCY), weight-degeneracy diagnostic").
Clone: /tmp/claude-0/s/868162280455/scratchpad/replay_clone, a fresh clone of /home/user/transition-research. I edited nothing in /home/user/transition-research and committed or pushed nothing.

Commands, run in the clone's reports/turbmom_ops/first_principles with OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 and interpreter /home/user/transition-research/.venv/bin/python:
- Saved the committed table first: git show HEAD:reports/turbmom_ops/first_principles/fp16_sbend_table.json > /tmp/claude-0/s/868162280455/scratchpad/committed_table.json
- python fp16_sbend_predict.py > fp16_replay.log: exit 0, 2174 s wall time (about 36 min, 4 worker processes). It overwrote fp16_sbend_table.json in the clone.
- python fp17_sbend_compare.py > fp17_replay.log: exit 0, under 1 s.
- Files the scripts read: fp17 reads the regenerated fp16_sbend_table.json from its own directory and data/curved_shear_sbend_chebbi1998/HOM28B.DAT, both inside the clone. fp16 writes only fp16_sbend_table.json in its own directory.

(a) Table comparison, regenerated vs committed:
- Both tables have the same keys: G1.2, G2.0, half_step, mirrored, scored.
- Shapes match: scored (368,5), half_step (734,5), G1.2 (277,5), G2.0 (460,5), mirrored (371,5). That is 11050 numeric entries.
- Largest absolute difference is 0.0 in every key and 0.0 overall (criterion: at most 1e-6).
- After the run, git status does not list fp16_sbend_table.json as modified, so the regenerated file is byte-identical to the committed one.

(b) fp16_replay.log vs committed fp16_sbend_predict.log: the diff is empty (identical).

(c) fp17_replay.log vs committed fp17_sbend_compare.log: the diff is empty (identical). As printed in both:
- uu/q2: mean absolute error 3.0% (limit 15%): PASS
- vv/q2: mean absolute error 10.1% (limit 15%): PASS
- ww/q2: mean absolute error 3.0% (limit 15%): PASS
- -uv/q2: mean absolute error 13.7% (limit 15%): PASS
- VERDICT: PASS

Diff lines: none in (b) or (c).

Leftovers: the clone is still at the path above and holds two untracked files, fp16_replay.log and fp17_replay.log. I deleted nothing.

CRITERION A: PASS

---
Parent check after receipt: `diff` of both logs and `cmp` of the table against the committed files: identical.
