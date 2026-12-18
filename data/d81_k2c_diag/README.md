# D81 K2c channel states for the clip diagnosis (scratch branch, not for main)

Final checkpoints (t 300) of K2c jobs channel_D81_R1_a (N 128, nz 96) and channel_D81_R2_a (N 192, nz 144), written by
`tools/d81_k2c_run.py` (this repository's solver `src/turbmom/flow3d_rans.py`; no external data). `diag_sketch.py` is a
first sketch of the diagnosis (load without the 1D base solve, step, record where k is clipped). Screen-grade.

Diagnosis: `REPORT.md` (answer: the hz_imp correction of the k increment, at the first interior node next to the wall;
numerical). Scripts `clip_diag.py`, `hz_width.py`; logs in `logs/`. `diag_sketch.py` is the superseded first sketch.
