Limits for rule C, written before any solve (Lena).
L1 code A (quadrature) vs code B (finite-volume field solver): <= 1e-3 relative at n>=800.
L2 Couette/round-off and nearly equal walls: change from version 1 <= 1e-3 relative.
L3 continuity across a sign change of a wall stress: jump in Delta U <= 1e-3 relative at offsets +-1e-9.
L4 one solution: no downward step of Delta U against the wall stress (beyond 1e-9 relative), scan refined to 1e-7 near the special points.
L5 coarse grid: n=100 error reported beside version 1's on the same case; C is "worse" if its error, jump or number of folds exceeds version 1's by more than the limit.
L6 "C worse than version 1" (no flow data): a jump or fold in Delta U where version 1 has none or a smaller one.
