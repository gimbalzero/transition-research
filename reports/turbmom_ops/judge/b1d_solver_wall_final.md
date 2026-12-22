JUDGE REPORT  mode=AUDIT difference check  item=B1D wall solver, final file  commit=39a2ce0
VERDICT: UPHELD WITH LIMITS
Values and statuses are unchanged from e6c85f5 and the three changes work. One narrow route still drops a sink mark. I found no code change that must be made before the logs count.

RULINGS
1. Bit-identical: yes.
 - 51 flow-model jobs (17 flows, sink included, three models, off-row): records and finer grids are identical. A second start on 7 flows (21 jobs, sink included) is also identical.
 - The only difference was the intended new failed line, for sink k-omega K 1.59e-6.
 - `central=True` is passed only in `linearised`. In the solver file, only `newton_correction` calls that.
2. Finding 1: closed for the reported case. Sink SST, K 2.3e-6, at 0.03%: Re_theta pair 400/800, H pair 200/400, and the 200-interval mark now shows on both.
 - The helper's 0.005% hides nothing. On my K, H at 0.03% has pair 200/400, where the old build also showed the mark. At 0.005% the pair is 400/800: old build 1e-12, new build 0.5.
3. Central differences: right.
 - Converged, bumped, SST-switch and sink states up to 3200 intervals agree with my own calculation to 12% or better. Curved k-omega agrees to the digits shown.
 - For solves stopped early (SST channel 514 and 887, curved, sink), the central value was 0.7 to 3.7 times the true distance to a 1e-10 solution. One-sided gave 5.2e-3 where the truth was 1.6e-5.
 - Bumps of 1e-4 at the switch nodes all read at least 8e-5. I found no unconverged state that central hides and one-sided shows.
4. First ambient failure: works, both natural (K 1.9e-6 and 1.59e-6, k-omega) and forced. The line reads "start 1: ambient step 0 failed to iterate at 200 intervals", with no value.
5. Further code change: none required.

FINDINGS
1. (limits) `b1d.py`, `records`: only the last settled ambient grid is kept.
 - Forced case: H accepted at 400/800 on the 200-interval ambient sequence, then the 1600 check for Re_theta fails and the sequence restarts. H's mark is lost (1e-12 instead of 0.5).
 - It needs a sink k-omega or SST record with H and Re_theta accepted on different grids and a later failed check. The failed_checks line exposes it. I did not see it occur naturally.
 - So "whatever their grid" is not fully true.
2. (limits) The laminar and mms logs in this commit carry e6c85f5's hash (9ff85780), not this file's (1c3d2128). Of the logs I checked, only `central.log` matches. The other two do not count until rerun.
3. (minor) `solver_equations.md` section 10 says the flagged states "were all one off-row case". The commit's own `central.log` also shows channel 514 (2.2e-5) and 887 (2.7e-4) above 1e-5 one-sided.
4. (minor) At 25600 intervals, 2 to 3 wall nodes (k below 1e-10 of the maximum) are probed at negative k.
 - With a 50% error put there, SST central overstated (3.9e-3 against my 1.7e-5). k-omega read 4.3e-7 against 8.0e-7, far below the threshold.
 - At 3200 the smallest interior k is about 1.5e-9, so the step is sound.

The 39 solver tests pass.

MAY CLAIM: same answers as e6c85f5; a sound correction measure at SST switches.
MAY NOT CLAIM: that every ambient solve is always counted; that the logs are on the final file.

NOT CHECKED: injection (closed); scored rows; the running logs; `verify_logs.py`; `central.log` was read, not replayed; S-A at 25600 intervals (time limit); SST spurious coarse-grid roots, which this measure does not see (earlier report).

READINESS, changed lines only
| Flow | Model | Now |
|---|---|---|
| sink | k-omega | ready once logs carry 1c3d2128; read failed_checks for finding 1 |
| sink | SST | same, with the floor table beside it |
| channel | SST | ready; held rows less likely: 514 and 887 are now below 1e-5 at 3200 |
| rough channel | SST | ready; the flagged smooth and rough states are now about 1.5e-7 (`central.log`) |

My worktree is removed and no repository file changed. I used at most 2 processes.

VERDICT: UPHELD WITH LIMITS
