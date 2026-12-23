# k-epsilon on the five free-shear rows: sealed run

Run once at 7d320420 on 2026-12-23, 02:49 to 02:53 UTC, on the coordinator's machine (x86v4-skylakex), after the
[judge's gate](../../judge/b1d_ke_free_gate.md) (frozen with limits). Five parts, one attempt each, all written, no failure. **Unopened.**

To open it, all of these: the `spec`, `compare` and `roundwake` replays of the free-shear solver finish with `b1d_free.py` unchanged and S-A or SST
still passing on jets and wake; the step that joins this column to the reference columns is committed and checked; every record shows zero
non-positive nodes; S-A, k-omega and SST on these rows are published first.

Allowed later: "converged scores of the published model on five calibration-type flows, with jets and wake single-code", if they are converged.
Not allowed: blind, a prediction, accuracy, or a second-code check of k-epsilon on jets or wake.

## Second code compared with the sealed records (05:10 UTC, 2026-12-23)

Once, at 181ddad7 (`claude/b1d-ke-free`), under the judge's [gate](../../judge/b1d_ke_second_gate.md); value-free. Relative difference: plane jet 3.3e-5, round jet
4.3e-5, plane wake 7.8e-5, mixing r = 0.6 6.3e-5: **agrees** on all four (limit 0.1%). r = 0 wasn't compared: the second code doesn't settle there. Verdicts, hashes
and output: [second_code/](second_code/). The records and the second code's values stay sealed until the joined page is published.
