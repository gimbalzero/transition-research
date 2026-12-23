# k-ω, sink flow K = 2.75e-06: solves that do not satisfy the k equation on AVX2

A finding for the judge. Rows `sink_flow.Re_theta.K2.75e-06` and `sink_flow.H.K2.75e-06`, part `kw 81` of run 1, frozen
solver. Facts only. Script: `validation/turbmom_b1d_sink_kw_free_stream.py`; its output on AVX-512 is the `.log`, on
AVX2 the `.x86v3-haswell.log` (AVX2 here is emulated on an Intel Xeon; not run on an AMD machine). It was found by part B's
replay (`turbmom_b1d_residual_b.py`) on AVX2: four more solves above the criterion than on AVX-512 (three counted as
accepted, one as check).

## The four solves

All in start 1, all solves a record rests on. Measures as in part B and D: `rel` (criterion 1e-4), `glob`, and the change
of the row's quantity on adding one full correction, in units of its step-2 limit. Start 2 has none of them.

| intervals | role | rel | glob | equation, node, y+ | nut/nu at the node | effect of the correction |
|---|---|---|---|---|---|---|
| 200 | ambient level 1 (k_inf 2.25e-7) | 1.8 | 1.0 | k, 129, 839 | 5e-23 | 4.5e-9 |
| 200 | ambient level 2 (k_inf 2.25e-8) | 1.8 | 1.0 | k, 129, 839 | 8e-26 | 2.4e-13 |
| 400 | accepted-pair grid (the scored value) | 1.5 | 4e-25 | k, 260, 847 | 2e-24 | 9.3e-10 |
| 400 | tighter-tolerance check | 1.5 | 8e-26 | k, 260, 847 | 4e-25 | 1.3e-12 |

- At the node, k is 4e-24 to 7e-27 of its largest value, and nut/nu is far below its free-stream value (8e-3 and 8e-4):
  the state has a hole in k inside the outer layer. The solver reports these solves converged.
- The reader's `newton_correction` on them is 3e-12 to 2.4e-9 (held above 1e-5).
- On AVX-512 the solves of the same role have `rel` from 1.9e-25 to 1.7e-5 and `glob` at most 1.5e-10.
- Finer grids (800 to 3200) are above the criterion on both classes (the logs list them); they are not the scored value.
  On AVX2 one more, at 1600, is a step of the outer-edge iteration that no record rests on.

## What it changes in the record

| | AVX-512 | AVX2 |
|---|---|---|
| nut_max, start 1 (400 intervals) | 19.1484 at y+ 796 | 20.0371 at y+ 520 |
| nut_max, start 2 | 19.1484 | 19.1484 |
| Re_theta: step 2, start 1 (met at <= 1) | 0.919 | 0.943 |
| Re_theta: domain doubling, start 1 | 0.205 | 0.226 |
| Re_theta: the two starts apart | 0.000 | 0.020 |
| H: step 2, start 1 | 0.050 | 0.068 |
| H: the two starts apart | 0.000 | 0.016 |
| newton_correction, both rows | 1.3e-06 | 1.3e-06 |

Every test behind the status is met on both classes. The scored values of the two classes differ by 2.0% (Re_theta) and
1.6% (H) of the step-2 limit (part B's replay).

## Does nut_max or the free-stream k enter a scored value?

- Re_theta and H are integrals of the velocity alone (`b1d.outputs`). k enters them only through the eddy viscosity in
  the momentum equation.
- The reader uses `nut_max` in one test, laminar if below 1. Its value here is about 20.
- The free-stream k is the ambient value k_inf. The ambient sequence (k_inf divided by 10) must change both quantities by
  no more than the step-2 limit; it changes them by 0.000 of it on both classes.

## Can a 200-interval solve decide a scored value or a held verdict?

Yes, both, by the reader's rules; here it did neither.

- The accepted pair is (200, 400). The 200-interval value is one half of step 2. Had it failed, the doubling would have
  gone on and the scored value would be that of a finer grid, or the start "unconverged". Re_theta's step 2 stands at
  0.92 to 0.94 of the limit.
- The ambient sequence is formed on 200 intervals; if it did not settle the row would be "cannot run".
- `newton_correction` is the largest over the converged solves a record rests on, the 200-interval ones included, so one
  of them above 1e-5 would hold the row. The largest on these two is 7e-11.
