# B1D 1-D solver: the off-row sweep (committed before the solver was changed)

Answers `../judge/b1d_solver_wall_gate1.md` findings 1 to 4 (lessons.md, "Finding solver bugs"). Cases:
[`solver_sweep_cases.json`](solver_sweep_cases.json): 19 flow groups, 12 cases each, across and somewhat beyond each
flow's row range, including every failing case the judge lists (channel Re_tau 120, 160, 200; Couette Re_c 3060.0072;
rough pipe r/k 14, 16, 18 at Re_D 1e6; rough channel Re_tau 70 and 110 with k_s/delta 0.2) and the curved case that
does not converge (R = 5, Re_b 30000). **Correction (2026-12-22):** sweep case `rough_pipe` 2 (r/k 15, Re_D 1013911) is the row `rough_pipe.lambda.rk15.logRe6.006`. It was solved with all three models, both starts and both codes; only states and code differences were printed, and nothing was compared with the target. No other sweep case is a row. From 2026-12-22 the rough-pipe sweep leaves case 2 out. The starting friction velocity of a case is a
correlation estimate fixed in the file.

**Solves.** Every case with S-A, k-omega and SST. First code: each of SPEC's two starts, run through section 4 steps 2
and 3 (doubling from 200 to at most 25600 intervals; limit 0.1 % relative; tenfold tighter tolerance). Roughness-function
cases: the smooth solve and the rough solve each, per start, and their difference. Second code
(`src/turbmom/b1d_second.py`, its own refinement): one solve per case, model and (smooth, rough).

**Pass rule, for each solve separately** (a case, a model, a start, and smooth or rough):
1. the second code is settled (converged, its own refinement change below 2e-4);
2. the first code's solve is converged by steps 2 and 3;
3. both say the same state: laminar (largest mu_t/mu below 1) or turbulent;
4. every output of the solve agrees within 0.1 % (for a roughness-function case also Delta U+, within 0.1 %).

A solve where the second code is not settled is listed as "second code not settled" with the first code's state; it is
neither dropped nor counted as a pass. A case where the two starts of the first code differ from each other by more than
the limit is listed. No tolerance is changed after this commit.

**Logs.** One script per flow (the sink flow in three parts), `validation/turbmom_b1d_sweep_<flow>.py` with its `.log`, single-threaded.
