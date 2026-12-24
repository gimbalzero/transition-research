# SSG/LRR-omega free shear, second 1-D code: what agrees, what fails, what was not checked

Code and method: `turbmom_b1d_rsm_free_second.py`; output: the `.log`; values: `..._values_<case>.<processor class>.json`.

## Agrees (within this code)
- Both cold starts end on the same discrete solution in all four cases run.
- Plane jet (altered model): converged on 3200 cells, last change in S 5e-5, observed order about 1.0.
- Round jet (altered model): converged on 3200 cells, last change 2e-5, order 1.9 to 2.8.
- omega and the normal stresses are positive at every node of every accepted and check state.

## Fails
- Mixing layer r = 0.3 (published model): unconverged, change 4.2e-4 on 25600 cells, order erratic (-0.11 to 0.81).
  Whether a 25600 solve converges from its 12800 state is decided by round-off
  (`../reports/turbmom_ops/b1d/rsm_free_second_rounding.md`); see "Retries" below.

## Retries (a grid solve whose first attempt failed; each converged from the state changed by 1e-13, seed 1)
| run | class | made from | retried | beside it |
|---|---|---|---|---|
| the `.log` and its values | x86v4-skylakex | ca7ed0d4 | mixing r = 0.3, start 1, 25600 | mixing: unconverged, change 4.2e-4 |
| AVX2 values | x86v3-haswell (emulated) | 9d24c290 | mixing r = 0.3, starts 1 and 2, 25600 | the same status and S changes |

No other solve of either run was retried and none failed. Start 2 of the `.log` run reaches 25600 unperturbed, with the
same S as the retried start 1. The two starts agree within 1e-8 in all four cases of both runs (largest node difference
1.9e-10), and the two classes agree in S within 7.0e-15 at every grid. The script of ca7ed0d4 differs from that of
9d24c290 in printed lines and values file names only.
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
