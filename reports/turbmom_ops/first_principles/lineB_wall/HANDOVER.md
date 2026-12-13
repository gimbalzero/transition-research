# Line B (wall) hand-over, 2026-12-13 10:50 UTC

Branch `claude/fp-b-wall`, directory `reports/turbmom_ops/first_principles/lineB_wall/`. Everything screen-grade.
Read `REPORT.md` (summary to LOOPB4), then `NOTES_B.md` (all outcomes, LOOPB6 included), then this file.

## Frozen and run (verdict as frozen)
- LOOPB1 (5f4d22a) wall-blocked modes, one size per height: FAIL (ww +40%, kappa 0.226).
- LOOPB2 (d5202ae) all sizes superposed: FAIL (slopes 5x and 11x; ratio ww/uu 1.03 vs 0.465).
- LOOPB3 (98d5768) blind, -uv/vv = 0.698 on 16 unopened DNS sets: PASS at the edge (worst 9.9% of 10%).
- LOOPB4 (98d5768) localised eddy, OS/Squire on the measured profile: FAIL (ratio 1.07; uu slope -0.286 vs -0.907).
- LOOPB6 (d4f4285) blind flow-dependence check: PASS (inner spread 2.5% of 3%; outer 7.1%). Common inner value
  0.744, i.e. the wall-free state is about 7% low on -uv/vv in every flow. In NOTES_B.md, NOT YET in REPORT.md.
- Replays by subagent: LOOPB1/B2 (`REPLAY_REPORT.md`) and LOOPB3/B4 (`REPLAY_REPORT_B3_B4.md`): all logs
  byte-identical, freezes in order. LOOPB5/B6 not replayed.

## Frozen and run, verdict FAIL, write-up incomplete: LOOPB5 (d4f4285), births from the quasi-normal covariance of the nonlinear term
- UPDATE 10:54 UTC: the run FINISHED; `fpB5_triad_births.log` is COMPLETE. FAIL as frozen (B5-a: -uv/q2 0.039 vs
  0.139; B5-b: foot ratio 0.782 vs 0.465; T4 fails). Check `births` for a coding error before naming what broke.
- Rerun from this directory: `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ../../../../.venv/bin/python
  fpB5_triad_births.py > fpB5_triad_births.log 2>&1` (exits non-zero unless both scored parts pass). Run time
  unknown: more than 6 minutes on 4 cores; the scan over 19 values of `s` (4 processes, up to 400 fixed-point
  iterations each) is the slow part, then a refined grid (36 x 72 x 2400, about 0.4 GB per process) and the foot.
- The script has never run to the end: the part after the scan (T3, T4, foot, LOOPB4 operator with the new births)
  is untested code. If it crashes, fix the bug only; do not change the model, grids, `s` grid or criteria, and say
  in the notes what was fixed. If the fixed point does not converge, that is reported as frozen (not a retune).

## Left of the task
1. Finish LOOPB5, record verdict and broken assumption in NOTES_B.md.
2. Append LOOPB5 and LOOPB6 to REPORT.md (coordinator's limit was 120 lines; it is at 118, so tighten older text),
   fix the stale sentence "LOOPB3 and LOOPB4 were not replayed", and apply the second replay's remarks (LOOPB2
   `c* = 3` ratio is 0.986; Re_tau in LOOPB3 was computed from the rows, not read from headers; "neither choice
   works" for the foot rate rests on two different eddy models).
3. One opus/medium subagent replay of LOOPB5/B6 if the coordinator asks; then one message to the coordinator.

## Pitfalls
- fp2, fp7 and fpB3 have no main guard: importing them runs them. fpB1, fpB4, fpB5 are safe to import.
- fpB6 prints a harmless divide warning on stderr; its log is stdout only.
- Never edit a FREEZE file. Write only in this directory; one row was added to `papers.md` (LeeHunt1989).
- Messages to the coordinator: only when done, about 120 words.
