# k-epsilon on the five free-shear rows: sealed run

Run once at 7d320420 on 2026-12-23, 02:49 to 02:53 UTC, on the coordinator's machine (x86v4-skylakex), after the
[judge's gate](../../judge/b1d_ke_free_gate.md) (frozen with limits). Five parts, one attempt each, all written, no failure. **Opened once, 05:30 UTC, 2026-12-23** (last section).

To open it, all of these: the `spec`, `compare` and `roundwake` replays of the free-shear solver finish with `b1d_free.py` unchanged and S-A or SST
still passing on jets and wake; the step that joins this column to the reference columns is committed and checked; every record shows zero
non-positive nodes; S-A, k-omega and SST on these rows are published first.

Allowed later: "converged scores of the published model on five calibration-type flows, with jets and wake single-code", if they are converged.
Not allowed: blind, a prediction, accuracy, or a second-code check of k-epsilon on jets or wake.

## Second code compared with the sealed records (05:10 UTC, 2026-12-23)

Once, at 181ddad7 (`claude/b1d-ke-free`), under the judge's [gate](../../judge/b1d_ke_second_gate.md); value-free. Relative difference: plane jet 3.3e-5, round jet
4.3e-5, plane wake 7.8e-5, mixing r = 0.6 6.3e-5: **agrees** on all four (limit 0.1%). r = 0 wasn't compared: the second code doesn't settle there. Verdicts, hashes
and output: [second_code/](second_code/). The records and the second code's values stay sealed until the joined page is published.

## Opened and published (05:30 UTC, 2026-12-23)

At 32b5d11, after two value-free checks on the five records: no non-positive node (`tools/b1d_ke_free_nodes.py`, the run's own counts) and no coarse-grid false state
(`tools/b1d_free_holes.py`). The page and answers, made once: [joint/](joint/page.md); the three standard columns' 15 answers are unchanged in it. [Audit](../../judge/b1d_ke_free_audit.md): upheld
with limits, 4 of 5. Quote it only with [joint/README.md](joint/README.md).

The second code holds one rule of its own that matters here: when a re-mesh while placing its first domain fails and the domain has moved by less than 2%, the last converged
state stands. The judge marked the code and solved the four compared rows again: it never acted, no solve failed, and the
numbers are bit-identical, with the rule removed too. The second code's values: [second_code/values/](second_code/values/).

A narrower scope without r = 0.6 (13adeb6) was committed after the judged one; the run used the judged, stricter scope.
