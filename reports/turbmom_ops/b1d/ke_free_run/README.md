# k-epsilon on the five free-shear rows: sealed run

Run once at 7d320420 on 2026-12-23, 02:49 to 02:53 UTC, on the coordinator's machine (x86v4-skylakex), after the
[judge's gate](../../judge/b1d_ke_free_gate.md) (frozen with limits). Five parts, one attempt each, all written, no failure. **Unopened.**

To open it, all of these: the `spec`, `compare` and `roundwake` replays of the free-shear solver finish with `b1d_free.py` unchanged and S-A or SST
still passing on jets and wake; the step that joins this column to the reference columns is committed and checked; every record shows zero
non-positive nodes; S-A, k-omega and SST on these rows are published first.

Allowed later: "converged scores of the published model on five calibration-type flows, with jets and wake single-code", if they are converged.
Not allowed: blind, a prediction, accuracy, or a second-code check of k-epsilon on jets or wake.
