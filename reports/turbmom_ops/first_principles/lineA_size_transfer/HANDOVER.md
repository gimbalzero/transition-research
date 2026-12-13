# HANDOVER (line A, size transfer), 2026-12-13

Branch `claude/fp-a-size-transfer`. Read `REPORT.md` then `NOTES_A.md`.

State:
- LOOPA1 PASS. LOOPA2 FAIL (score log `fpA2_score.log`; convergence (a) done and failed at -3.8%; (b) started and
  stopped unfinished, (c) not run). LOOPA3 FAIL 0 of 7 (convergence script `fpA3b_convergence.py` written, not run).
- LOOPA4 frozen at dbd9bd2. T3 PASS. Fixed point stopped after iteration 2 of 12 (change 0.075, tolerance 0.01)
  when the owner asked to finish. Next test id: LOOPA5.

To resume (pinned venv, 4 cores, about 15 GB RAM; run one heavy job at a time, OPENBLAS_NUM_THREADS=4):
1. `python fpA4_selfconsistent.py base > fpA4_base.log` (restarts from the LOOPA2 spectrum as frozen; about
   15 to 25 min per iteration), then `bins`, then `dirs` (uses CSR storage; several hours), then `score`.
2. `python fpA2_shear_triad.py dirs`, then `chi` (largest), then `score` (overwrites `fpA2_score.log`).
3. `python fpA3b_convergence.py > fpA3b_convergence.log`.
The partial logs `fpA4_base.log` and `fpA2_dirs.log` end with a STOPPED line; replace them when the runs are redone.

Open question: if LOOPA4 lands with `P/eps` in band but `-uv` low, test C2'a (anisotropic catalysts) next; derive
its sign on `-uv` first.
