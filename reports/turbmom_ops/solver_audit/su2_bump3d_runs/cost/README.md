Cost runs of 2026-12-21 (SA, CFL 50, 12 iterations from uniform flow, serial, `tools/su2_tmr_bump3d_run.py --cost 12`).
Logs: `sa_L<level>_lin<n>.log` with LINEAR_SOLVER_ITER = n (screen output every iteration; ITER_TIME is the second column).
`*_lin25` and `*_lin8` at L9 and L17 were run two at a time; `sa_L17_lin8_alone.log` alone. Peak RSS (python resource
accounting, includes setup): L5 0.04 GB, L9 0.21 GB, L17 1.44 GB with lin8; 1.82 GB at L17 with lin25. Mean ITER_TIME
over iterations 8-11: L9 0.28 s, L17 2.05 s (lin8); L17 6.4 s (lin25). The residual columns of lin25 and lin8 agree to
about 3 digits over the first 3 iterations and drift apart later (iteration 11 L17: rms[Rho] -0.16 vs -0.28), so
"same history" holds only for the first iterations; the LINEAR_SOLVER_ITER choice is a numerical one and the frozen
convergence criteria decide. `su2_build_info.txt`: build used (SU2 8.5.0 commit 12eb826, patches 0001 and 0002 by sha256).
