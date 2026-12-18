JUDGE REPORT  mode=DERIVATION  item=D81 §10.6 / §10.6.1 (K2d)  commit=6524e64 (confirmed with `git log -1`)
VERDICT: SOUND WITH LIMITS
All three rev12 fixes are in the code and the text. The band, U, E and the S1b guard are unchanged since fa9fb1a, and the procedure is deterministic and testable. But the "roll state" that S1a tests and the PASS sentence names is the argmax of a broad, time-averaged spectrum. That label is weaker than the wording implies.

FINDINGS (most serious first)
 1. The m-peak label is a weak identifier of a roll state (new; a limit on S1a and the PASS wording). I loaded the K2c Espec arrays. In each D81 Couette job the second-largest mode is a large fraction of the peak: R2_a m6, next 0.68; R2_a_h m6, next 0.62; R2_b m7, next m6 at 0.85; R1_a m7, next m8 at 0.99. The QCR job is clean (0.05). So in either direction:
    - S1a can fire on sampling noise, which only adds NO VERDICT.
    - Equal argmax does not show that the state is the same.
    - "two roll states (m 6 and 7)" in `pass_text` (validation/turbmom_d81_k2d.py:100-103) would rest on argmax alone.
    The window adds to this: seed b's dt0 spectrum covers t 100-500 (n 400), while the new jobs may stop at 300. S1a is conservative, so no wrong PASS or FAIL can come from it. The chance of NO VERDICT is now above the 55-60% estimate that §10.6.1 quotes, and this is not stated.
 2. The fix-3 text is incomplete (derivations §10.6.1 item 3). It names only seed a's dt0 and dt0/2 jobs as mixed-backend. The committed K2c ckpt log shows couette_D81_R2_b resumed at t 265, then extended to 500, and finished last. Most of its averaging window therefore almost certainly ran on C++. The general sentence "the K2c result files do not record the backend" still covers this, and SE-sized coverage is now stated correctly.
 3. The backend record is the last process's backend only. `tools/d81_k2d_run.py:48` writes `J.S.backend` from the environment of the process that finished the job. Segments run before a restart are not recorded. If the process dies between `finish()` writing the npz and the rewrite, the job is skipped on restart and reads "unrecorded". This is minor, and the decision does not depend on it.
 4. The §10.6 body text was not edited. It still says "for both roll states" and "Tested on synthetic cases before commit". Both are superseded in §10.6.1, so a reader of §10.6 alone gets the old wording. This is minor.
 5. The C1 reading job is at R1 while the D81 jobs are at R2, and it is run with NWORK=4 on 4 cores. It has no criterion, and the script prints it only as a reading (lines 137-139). It cannot affect the verdict.
 6. Standing from rev12 (unchanged):
    - The grid is not measured at dt0/4.
    - E is an estimate, not a bound.
    - 2 SE from 4 batches covers about 86%.
    - The test is not blind, because two of seed a's three inputs were seen.

Ran:
 - `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d81_k2d.py`: OK (PENDING, 3 jobs missing; data/d81_k2d does not exist yet).
 - `pytest tests/test_d81_k2d_decision.py`: 8 passed. I re-derived the slow-convergence case by hand (U 1.835 against distance 1.814, so NO VERDICT).
 - `git diff fa9fb1a 6524e64`: no change to the band, U, E or the S1b guard.
 - Read `seed_outcome`, `row_outcome` and `pass_text`, the Job.finish and Espec code (tools/d81_k2c_run.py), and Solver backend selection (src/turbmom/flow3d_rans.py:172-176).

WHAT K2d MAY CLAIM: the same as rev12. Screen-grade, 2D-3C, Couette only, at R2. For each seed, the dt0/4 value lies inside or outside ±3% by more than 2 SE plus the three-point time-error estimate. On PASS it may say that the seeds' time-averaged z-spectrum peaks differ (or agree).
WHAT IT MAY NOT CLAIM:
 - "two roll states" as a physical fact, from argmax alone (finding 1);
 - grid convergence at dt0/4;
 - a bound on the error;
 - that D81 beats QCR (the C1 job is at R1 and is a reading);
 - anything about the channel, 3D, stability, uniqueness or the law;
 - that the test is blind.

NOT CHECKED: no K2d job has been run. I did not run the C++/Python agreement check. I did not test whether `Job` behaves correctly at dtf 0.25 beyond reading the code. I did not check the origin of the ±3% band (fixed by earlier judged freezes).

Verdict: SOUND (with limits; no required fixes). The PASS sentence and S1a may be cited only as statements about spectral peaks (finding 1). The incomplete backend text (finding 2) should be read together with the general unrecorded-backend sentence.
