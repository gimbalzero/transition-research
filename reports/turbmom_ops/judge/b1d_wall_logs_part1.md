JUDGE REPORT  mode=AUDIT wall logs, part 1  item=B1D wall solver logs  commit=95419a4
VERDICT: UPHELD WITH LIMITS (preliminary, 22 of 25 logs)
The 22 logs are on the final file with no FAIL. One gap needs stating: the k-omega rough pipe at low r/k was not compared in the sweep.

RULINGS
1. Hashes: all 22 name b1d.py 1c3d2128 and b1d_rows_map.py 12734493; the 20 sweeps also name b1d_second.py 3458d9c8. All match the files at 95419a4. compare, f5t and the curved sweep are still old.
2. Entries:
 - **FAIL, [also …], "THE TWO STARTS DIFFER":** none. Laminar 31/31 and mms 126/126 pass.
 - **@0.1:** couette 11 SST, diff 0.11. It is above the row range.
 - **@10:** rough_pipe 5 S-A (r/k 18), diff 0.15. `rpfine.log` reaches the same agreement (0.153) from its own start.
 - **Not settled:** 14 lines, all rough_pipe: k-omega cases 0, 1, 3, 4, 5 (r/k 12, 14, 15.5, 16, 18) and SST cases 0, 1 (r/k 12, 14).
 - The explanation, slow refinement of the second code, holds. I took it to 640 elements for k-omega at r/k 14.6, 16.3 and 18 (off-row). It settled, with diffs 0.19, 0.15 and 0.14.

Largest difference, units of 0.1%:
| Flow | S-A | k-omega | SST |
|---|---|---|---|
| channel | 0.17 | 0.09 | 0.08 |
| pipe | 0.32 | 0.23 | 0.21 |
| open channel | 0.16 | 0.09 | 0.08 |
| annulus | 0.30 | 0.32 | 0.33 |
| couette | 0.22 | 0.12 | 0.11 |
| Couette-Poiseuille (4 groups) | 0.31 | 0.33 | 0.29 |
| rotating channel | 0.15 | 0.08 | 0.07 |
| rotating pipe | 0.29 | 0.17 | 0.16 |
| injection | 0.33 | 0.33 | 0.33 |
| rough pipe | 0.22 | 0.26 | 0.35 |
| rough channel | 0.26 | 0.16 | 0.16 |
| transitional rough | 0.28 | 0.33 | 0.33 |
| compressible channel | 0.17 | 0.10 | 0.10 |
| compressible pipe | 0.18 | 0.11 | 0.12 |
| sink | 0.15 | 0.33 | 0.32 |

3. Coverage: row conditions lie inside the sweep's range in each parameter, with two exceptions.
 - **Annulus alpha 0.99:** the sweep stops at 0.98. My off-row solves at 0.985 and 0.995 agree within 0.34 (S-A, k-omega).
 - **Rotation:** the sweep has only Ro = 1 and N = 1; rows span 0.45 to 2.7 and 0.25 to 4. This is harmless for the scored frame: at 0.3, 1 and 3 all three models gave identical answers. The inertial side is not covered by these sweeps.
 - rough_pipe case 2 is absent. No other sweep case equals a row (exact comparison).
4. Adapter 3527e1b: `read_logs` as written refuses the set now, at f5t's old hash, which is correct. With the three pending logs bypassed in memory, it accepts all 22 unedited. It needs every log, so no flow can be published before those three arrive.

FINDINGS
1. (limits) `second_code` skips NOREF lines. Rough wall k-omega therefore reads 0.026% with no sign that 5 of its 11 rough-pipe cases, those around the r/k 15 row, were not compared.
2. (limits) `rpfine.log`, the committed evidence for that gap, has no hash line and is not among the 25. My three solves cover k-omega on the final files; SST at r/k 14.4 rests on the old log (0.31).
3. (minor) The alpha 0.99 row is a small extrapolation of the committed sweep.

TABLE. "May be scored" means on this evidence, once the last three logs are in and accepted.
| Flow | S-A | k-omega | SST, later |
|---|---|---|---|
| channel, pipe, open channel, couette, Couette-Poiseuille | may be scored | may be scored | logs clean |
| annulus | may be scored; note 0.99 | same | clean; 0.99 not tried |
| rotating channel, rotating pipe | may be scored | may be scored | clean |
| injection | may be scored | may be scored | clean |
| rough pipe | may be scored | may be scored, stating finding 1 | r/k 12, 14 unsettled |
| rough channel | may be scored | may be scored | clean |
| compressible channel, pipe | may be scored | may be scored | clean |
| sink | may be scored | may be scored; read failed_checks | same, with floor table |
| curved channel | not yet: sweep, compare | not yet: same | not yet; old logs have unsettled cases |
| transitional rough | not yet: f5t | not yet: f5t | not yet: f5t |

NOT CHECKED: the three pending logs; replay of the 22 logs; the runner beyond `read_logs`; free shear; SST at annulus 0.985 and 0.995.

I read the injection sweep log and that row's input conditions, but no measured injection data. No scored row was solved and no target compared. I used one process, my worktree is removed, and no repository file changed.

VERDICT: UPHELD WITH LIMITS
