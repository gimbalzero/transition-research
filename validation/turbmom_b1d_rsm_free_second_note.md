# SSG/LRR-omega free shear, second 1-D code: what agrees, what fails, what was not checked

Code and method: `turbmom_b1d_rsm_free_second.py`; output: the `.log`; values: `..._values_<case>.json`.

## Agrees (within this code)
- Both cold starts end on the same discrete solution in all four cases run.
- Plane jet (altered model): converged on 3200 cells, last change in S 5e-5, observed order about 1.0.
- Round jet (altered model): converged on 3200 cells, last change 2e-5, order 1.9 to 2.8.
- omega and the normal stresses are positive at every node of every accepted and check state.

## Fails
- Mixing layer r = 0.3 (published model): unconverged, change 4.2e-4 on 25600 cells, order erratic (-0.11 to 0.81).
  Whether start 1 converges on 25600 from its 12800 state is decided by round-off: it failed on the machine that
  wrote the first log and converged on GitHub (`../reports/turbmom_ops/b1d/rsm_free_second_rounding.md`).
- Plane wake (altered model): unconverged, change 1.2e-3 on 25600 cells, order about 0.4 to 0.5.
- The slow convergence depends on how max(k' omega', 0)/omega is differenced at the sharp edges of the layer.

## Not checked
- No comparison with the first code (not opened).
- Round wake: not run (first withdrawn by the parent; the later permission for the altered model was read after the
  runs had ended, and the time had ended).
- No manufactured solution or other exact-solution test of this code. Jacobian checked against a column-by-column one only.
- Grids below 400 cells: not run with the final code.
- CI status of the pushed commits.

## Faults found and disclosures
- An earlier round-jet quadrature was twice too large in the first cell, gave a grid-independent velocity jump at the
  axis and still appeared to converge. Fixed; the round-jet figures above are from the fixed code.
- Debugging output in the session transcript (no file here) showed velocity profiles of unaccepted or partly accepted
  mixing r = 0.3 and round-jet states, and a broad search displayed version-1 rule values including free-shear S.
  No scheme choice used either.
